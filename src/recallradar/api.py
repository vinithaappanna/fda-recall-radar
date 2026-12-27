"""Minimal openFDA enforcement-report client.

No API key required. Without a key openFDA allows 240 requests/minute,
far more than this project needs, but we still sleep briefly between pages.
"""
from __future__ import annotations

import datetime as dt
import time

import requests

BASE_URL = "https://api.fda.gov"
ENDPOINTS = ("drug", "food", "device")
PAGE_SIZE = 100
MAX_PAGES = 10


class OpenFDAError(RuntimeError):
    """Raised when openFDA answers with an unexpected error."""


def fda_date(d: dt.date) -> str:
    """openFDA date fields use YYYYMMDD."""
    return d.strftime("%Y%m%d")


def date_range_query(field: str, start: dt.date, end: dt.date) -> str:
    if end < start:
        raise ValueError("end must be on or after start")
    return f"{field}:[{fda_date(start)} TO {fda_date(end)}]"


def _response_object(resp, product: str) -> dict:
    try:
        payload = resp.json()
    except ValueError as exc:
        raise OpenFDAError(f"{product} response was not valid JSON") from exc
    if not isinstance(payload, dict):
        raise OpenFDAError(f"{product} response was not a JSON object")
    return payload


RETRY_STATUSES = (429, 500, 502, 503, 504)
ATTEMPTS = 3


def _get(http, product, params):
    """GET with a short backoff for connection errors, rate limits and server
    errors. Other statuses are returned at once; after the last attempt a bad
    status is returned for the caller to report, and a connection error raises."""
    for attempt in range(1, ATTEMPTS + 1):
        try:
            resp = http.get(f"{BASE_URL}/{product}/enforcement.json", params=params, timeout=30)
        except requests.RequestException as exc:
            if attempt == ATTEMPTS:
                raise OpenFDAError(f"openFDA request failed for {product} ({type(exc).__name__})") from exc
        else:
            if resp.status_code not in RETRY_STATUSES or attempt == ATTEMPTS:
                return resp
        time.sleep(attempt)


def fetch_meta(product: str, session=None) -> dict:
    """Return the openFDA meta block (includes last_updated) for an endpoint."""
    if product not in ENDPOINTS:
        raise ValueError(f"unknown product area {product!r}; expected one of {ENDPOINTS}")
    http = session or requests.Session()
    resp = _get(http, product, {"limit": 1})
    if resp.status_code != 200:
        raise OpenFDAError(f"openFDA returned {resp.status_code} for {product} meta")
    meta = _response_object(resp, product).get("meta", {})
    if not isinstance(meta, dict):
        raise OpenFDAError(f"{product} response had invalid metadata")
    return meta


def fetch_enforcement(product: str, start: dt.date, end: dt.date,
                      session=None, max_pages: int = MAX_PAGES) -> list[dict]:
    """Fetch enforcement reports for one product area over an inclusive date range.

    Returns [] for an explicit openFDA no-matches response, not other 404s.
    `session` is injectable so tests can run without the network.
    """
    if product not in ENDPOINTS:
        raise ValueError(f"unknown product area {product!r}; expected one of {ENDPOINTS}")
    http = session or requests.Session()
    query = date_range_query("report_date", start, end)
    if max_pages < 1:
        raise ValueError("max_pages must be positive")
    results: list[dict] = []
    total = None
    for page in range(max_pages):
        resp = _get(http, product, {"search": query, "limit": PAGE_SIZE, "skip": page * PAGE_SIZE})
        if resp.status_code == 404:
            if results:
                raise OpenFDAError(f"{product} pagination ended unexpectedly after {len(results)} records")
            error = _response_object(resp, product).get("error")
            if (not isinstance(error, dict) or error.get("code") != "NOT_FOUND"
                    or error.get("message") != "No matches found!"):
                raise OpenFDAError(f"openFDA returned an unexpected 404 for {product}")
            break
        if resp.status_code != 200:
            raise OpenFDAError(
                f"openFDA returned {resp.status_code} for {product}: {resp.text[:200]}"
            )
        payload = _response_object(resp, product)
        batch = payload.get("results")
        if not isinstance(batch, list) or any(not isinstance(row, dict) for row in batch):
            raise OpenFDAError(f"{product} response did not contain a list of records")
        for row in batch:
            number = row.get("recall_number")
            if number is not None and (not isinstance(number, str) or number != number.strip()):
                raise OpenFDAError(f"{product} response had a malformed recall number")
            # These optional fields feed the archive or public report. Lists and
            # objects would otherwise reach text parsing or grouping later.
            for key in ("report_date", "recall_initiation_date", "classification", "product_type",
                        "recalling_firm", "reason_for_recall", "status"):
                if row.get(key) is not None and not isinstance(row[key], str):
                    raise OpenFDAError(f"{product} response had a non-text {key}")
        meta = payload.get("meta", {})
        paging = meta.get("results", {}) if isinstance(meta, dict) else None
        if not isinstance(paging, dict):
            raise OpenFDAError(f"{product} response had invalid pagination metadata")
        results.extend(batch)
        if "total" in paging:
            advertised = paging["total"]
            if type(advertised) is not int or advertised < 0:
                raise OpenFDAError(f"{product} response had an invalid result total")
            if total is not None and advertised != total:
                raise OpenFDAError(f"{product} advertised result total changed during pagination")
            total = advertised
        if total is not None and len(results) > total:
            raise OpenFDAError(f"{product} returned more records than its advertised total")
        if total == len(results):
            break
        if page + 1 == max_pages and (len(batch) == PAGE_SIZE or type(total) is int and total > len(results)):
            raise OpenFDAError(f"{product} result exceeds the {max_pages}-page fetch limit; narrow the report-date range")
        if len(batch) < PAGE_SIZE:
            if type(total) is int and total > len(results):
                raise OpenFDAError(f"{product} pagination ended before its advertised total")
            break
        time.sleep(0.25)
    return results


BATCH_NUMBERS = 50


def fetch_by_numbers(product: str, numbers: list[str], session=None) -> list[dict]:
    """Current enforcement records for the given recall numbers, fetched in
    batches. Only rows whose recall_number was asked for are returned, so a
    loose search match cannot update an unrelated record. Numbers openFDA does
    not return are simply absent. Raises OpenFDAError on any other failure."""
    if product not in ENDPOINTS:
        raise ValueError(f"unknown product area {product!r}; expected one of {ENDPOINTS}")
    http = session or requests.Session()
    wanted = [n for n in numbers if n and '"' not in n and "\\" not in n]
    out: list[dict] = []
    for start in range(0, len(wanted), BATCH_NUMBERS):
        batch = wanted[start:start + BATCH_NUMBERS]
        query = "recall_number:(" + " ".join(f'"{n}"' for n in batch) + ")"
        resp = _get(http, product, {"search": query, "limit": PAGE_SIZE})
        if resp.status_code == 404:
            error = _response_object(resp, product).get("error")
            if isinstance(error, dict) and error.get("code") == "NOT_FOUND":
                continue
        if resp.status_code != 200:
            raise OpenFDAError(f"openFDA returned {resp.status_code} for {product} recall numbers")
        rows = _response_object(resp, product).get("results")
        if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
            raise OpenFDAError(f"{product} response did not contain a list of records")
        asked = set(batch)
        out.extend(row for row in rows if row.get("recall_number") in asked
                   and all(row.get(k) is None or isinstance(row[k], str) for k in ("status", "classification")))
        time.sleep(0.25)
    return out
