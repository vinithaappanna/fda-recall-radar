"""Read-only query CLI over the committed recall archive (data/recalls_history.csv).

  python scripts/query.py recall D-0082-2027
  python scripts/query.py firm "par health"      # substring match, case-insensitive
  python scripts/query.py since 2026-12-09 [--csv]   # records reported on or after a date, Class I first
  python scripts/query.py integrity           # duplicate ids, bad dates, unknown classes (exit 2 if any)
  python scripts/query.py years               # records per report year held, with first and last report dates
  python scripts/query.py month 2026-11          # one report month at a glance
  python scripts/query.py ptype Drugs            # class, status and top themes for one product type
  python scripts/query.py classi --days 30       # latest Class I recalls (relative to the archive's newest date)
  python scripts/query.py compare 2026-10 2026-11 # change in counts, Class I and top theme shifts
  python scripts/query.py topfirms --n 5          # firms with the most recalls in the archive
  python scripts/query.py themefocus --min 5      # firms recalling repeatedly for the same kind of reason
  python scripts/query.py newfirms --days 30     # firms first seen in the archive recently
  python scripts/query.py unusualweeks            # weeks outside a rough median band (screening only)
  python scripts/query.py firmvariants           # firm names that differ only by case, punctuation or legal suffix
  python scripts/query.py coverage                # report-date span, gaps and age of the newest date (limited sample)
  python scripts/query.py batches --top 5         # how recalls cluster on report dates
  python scripts/query.py idcheck                 # recall-number format vs report year and product type
  python scripts/query.py reasonsearch listeria   # keyword search over recall reasons (records, not events)
  python scripts/query.py classiqueue [--csv] [--n N]   # ongoing Class I groups from the archive, longest open first (statuses can be out of date)
  python scripts/query.py changes                  # status/classification changes FDA made after first report (data/field_changes.csv)
  python scripts/query.py themekeywords             # which keyword put each record in its reason theme, with an example
  python scripts/query.py thememonth                # recall records per keyword reason theme per report month
  python scripts/query.py firmmonth                 # distinct firms and records per firm per report month
  python scripts/query.py statusmonth               # status mix and ongoing share per report month
  python scripts/query.py typemonth                 # recall records per product type per report month
  python scripts/query.py classmonth                # Class I records and share per report month
  python scripts/query.py initlag                   # days between the recorded initiation and report dates on each record
  python scripts/query.py themelag --min 10        # median and 90th-percentile reporting lag per keyword reason theme
  python scripts/query.py typelag --min 10        # median and 90th-percentile reporting lag per product type
  python scripts/query.py classiintervals --min 10  # Class I share per product type with a 95% Wilson interval
  python scripts/query.py ongoingintervals --min 10  # ongoing share per product type with a 95% Wilson interval
  python scripts/query.py slowshare --days 60      # share of records per classification whose report date is more than N days after initiation
  python scripts/query.py firmstatus                # status mix for the firms with the most recalls in the archive
  python scripts/query.py typeclass                 # classification mix side by side for every product type
  python scripts/query.py classifirms --n 5          # firms with the most Class I recall records
  python scripts/query.py watchlist "sterility" "par health" [--csv]   # match your own terms against firm names and reason text
  python scripts/query.py theme Sterility        # illustrative keyword theme

Public openFDA data only. Themes are a keyword heuristic, not an FDA taxonomy.
"""
from __future__ import annotations

import argparse
import io
import csv
import json
import re
from pathlib import Path

import datetime as dt

from .analyze import class_one_open_notices, ongoing_share_with_interval, product_class_i_intervals, lag_by_type_ranked, slow_record_clusters, slow_reported_share_by_class, lag_by_reason_theme, parse_report_date, firm_theme_focus, new_firms, reason_theme, theme_keyword_audit, unusual_weeks, unnumbered

DEFAULT_ARCHIVE = Path(__file__).resolve().parents[2] / "data" / "recalls_history.csv"


def watchlist(rows: list[dict], terms: list[str]) -> list[dict]:
    """Per term: archived records whose firm name or recall reason contains it
    as whole words, ignoring case. For checking your own supplier, device or
    ingredient list. Terms keep their given order; blanks and repeats are
    dropped. The archive has no product description, so a product name that
    appears only there cannot match."""
    out, seen = [], set()
    for term in terms:
        term = " ".join(term.split())
        if not term or term.lower() in seen:
            continue
        seen.add(term.lower())
        pattern = re.compile(r"(?<!\w)" + r"\s+".join(map(re.escape, term.split())) + r"(?!\w)", re.IGNORECASE)
        hits = [r for r in rows if pattern.search(r.get("recalling_firm") or "")
                or pattern.search(r.get("reason_for_recall") or "")]
        hits.sort(key=lambda r: (r.get("report_date") or "", r.get("recall_number") or ""), reverse=True)
        out.append({"term": term, "records": len(hits),
                    "class_i": sum(r.get("classification") == "Class I" for r in hits),
                    "ongoing": sum(r.get("status") == "Ongoing" for r in hits),
                    "latest_report_date": hits[0].get("report_date") if hits else None,
                    "recall_numbers": [r.get("recall_number") for r in hits]})
    return out


def load_archive(path) -> list[dict]:
    path = Path(path)
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def _csv_safe(value) -> str:
    """Text from the source can start with a character a spreadsheet would run as a formula."""
    text = "" if value is None else str(value)
    return "'" + text if text.startswith(("=", "+", "-", "@", "\t", "\r")) else text


def class_one_queue_csv(queue_rows: list[dict]) -> str:
    buf = io.StringIO()
    fields = ["firm", "product_type", "report_date", "records", "age_days", "reason"]
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(fields[:-1] + ["reason_excerpt"])   # grouped reasons are cut to 90 characters
    for r in queue_rows:
        w.writerow([_csv_safe(r.get(f)) for f in fields])
    return buf.getvalue()


def summarize_changes(changes: list[dict], rows: list[dict]) -> dict:
    """Group the change log by field and old -> new value, and attach product type and firm from the
    archive for each logged recall. The log only records changes the daily update saw, and only for
    recalls still inside the fetch window, so it is a lower bound on what FDA changed."""
    by_recall = {r.get("recall_number"): r for r in rows}
    transitions: dict[tuple[str, str, str], int] = {}
    detail = []
    for c in changes:
        key = (c.get("field", ""), c.get("old", ""), c.get("new", ""))
        transitions[key] = transitions.get(key, 0) + 1
        rec = by_recall.get(c.get("recall_number"), {})
        detail.append({"seen_on": c.get("seen_on"), "recall_number": c.get("recall_number"), "field": key[0],
                       "old": key[1], "new": key[2], "product_type": rec.get("product_type") or "not in archive",
                       "firm": rec.get("recalling_firm") or "not in archive"})
    ordered = sorted(transitions.items(), key=lambda kv: (-kv[1], kv[0]))
    closed = sorted({c.get("recall_number") for c in changes
                     if c.get("field") == "status" and c.get("old") == "Ongoing"
                     and c.get("new") in ("Completed", "Terminated")})
    by_firm: dict[str, int] = {}
    for number in closed:
        firm = by_recall.get(number, {}).get("recalling_firm") or "not in archive"
        by_firm[firm] = by_firm.get(firm, 0) + 1
    closures = {"records": len(closed), "firms": len([f for f in by_firm if f != "not in archive"]),
                "top": [{"firm": f, "records": k} for f, k in sorted(by_firm.items(), key=lambda kv: (-kv[1], kv[0]))[:5]]}
    return {"closures": closures, "changes_logged": len(changes), "recalls_changed": len({c.get("recall_number") for c in changes}),
            "transitions": [{"field": f, "old": o, "new": n, "count": k} for (f, o, n), k in ordered],
            "detail": sorted(detail, key=lambda d: (d["seen_on"] or "", d["recall_number"] or ""), reverse=True)[:20],
            "note": "lower bound: only changes the daily update observed, only for recalls inside the 30-day fetch window; "
                    "a status change is FDA's record update, not a judgment about the firm"}


_SUFFIXES = {"inc", "incorporated", "llc", "ltd", "limited", "co", "corp", "corporation", "company", "pvt", "private", "plc", "lp", "llp", "gmbh", "sa", "the"}


def _firm_key(name: str) -> str:
    import re
    words = [w for w in re.sub(r"[^a-z0-9 ]", " ", name.lower()).split() if w not in _SUFFIXES]
    return " ".join(words)


def firm_name_variants(rows: list[dict]) -> dict:
    """Firm names that differ only by case, punctuation or a legal suffix (Inc, LLC, Ltd...)
    and would be counted as separate firms by topfirms. Exact normalization only: no fuzzy
    matching, so related names that are spelled differently stay separate."""
    groups: dict[str, dict[str, int]] = {}
    for r in rows:
        name = (r.get("recalling_firm") or "").strip()
        k = _firm_key(name)
        if k:
            groups.setdefault(k, {})
            groups[k][name] = groups[k].get(name, 0) + 1
    multi = [{"normalized": k, "spellings": dict(sorted(v.items())), "recalls": sum(v.values())}
             for k, v in groups.items() if len(v) > 1]
    multi.sort(key=lambda g: (-g["recalls"], g["normalized"]))
    return {"distinct_names": sum(len(v) for v in groups.values()), "distinct_after_normalizing": len(groups),
            "groups_with_variants": len(multi), "groups": multi[:10]}


def find_recall(rows: list[dict], number: str) -> dict | None:
    return next((r for r in rows if r.get("recall_number", "").lower() == number.lower()), None)


def firm_summary(rows: list[dict], name: str) -> dict | None:
    """Recalls whose firm name contains `name` (case-insensitive). Several firm
    spellings can match, so the matched names are listed."""
    name = name.strip()
    if not name:        # a blank name is a substring of every firm and used to list the whole archive
        return None
    hits = [r for r in rows if name.lower() in (r.get("recalling_firm") or "").lower()]
    if not hits:
        return None
    by_class: dict[str, int] = {}
    for r in hits:
        by_class[r.get("classification") or "Unknown"] = by_class.get(r.get("classification") or "Unknown", 0) + 1
    return {"matched_firms": sorted({r["recalling_firm"] for r in hits}), "recalls": len(hits),
            "by_class": dict(sorted(by_class.items())),
            "latest_report_date": max(r.get("report_date") or "" for r in hits),
            "recall_numbers": sorted(r["recall_number"] for r in hits)}


def theme_summary(rows: list[dict], theme: str) -> dict | None:
    hits = [r for r in rows if reason_theme(r.get("reason_for_recall", "")).lower() == theme.lower()]
    if not hits:
        return None
    return {"theme": reason_theme(hits[0].get("reason_for_recall", "")), "recalls": len(hits),
            "class_i": sum(r.get("classification") == "Class I" for r in hits),
            "recall_numbers": sorted(r["recall_number"] for r in hits)[:20]}


def month_summary(rows: list[dict], month: str) -> dict | None:
    """Archive rows whose report_date falls in `month` (YYYY-MM): counts by class
    and product type, plus the firms with the most recalls that month."""
    key = month.replace("-", "")
    if len(key) != 6 or not key.isdigit():
        return None
    hits = [r for r in rows if (r.get("report_date") or "").replace("-", "").startswith(key)]
    if not hits:
        return None
    def tally(field):
        out: dict[str, int] = {}
        for r in hits:
            out[r.get(field) or "Unknown"] = out.get(r.get(field) or "Unknown", 0) + 1
        return dict(sorted(out.items()))
    firms: dict[str, int] = {}
    for r in hits:
        f = (r.get("recalling_firm") or "Unknown").strip()
        firms[f] = firms.get(f, 0) + 1
    top = sorted(firms.items(), key=lambda kv: (-kv[1], kv[0]))[:3]
    return {"month": f"{key[:4]}-{key[4:]}", "recalls": len(hits), "by_class": tally("classification"),
            "by_product_type": tally("product_type"), "top_firms": [{"firm": f, "recalls": n} for f, n in top]}


def product_type_summary(rows: list[dict], product_type: str) -> dict | None:
    """Archive rows for one product type (case-insensitive exact match): counts
    by class and status, plus the three most common keyword reason themes.
    Themes are a heuristic, not an FDA taxonomy."""
    hits = [r for r in rows if (r.get("product_type") or "").lower() == product_type.lower()]
    if not hits:
        return None
    def tally(field, fn=lambda v: v):
        out: dict[str, int] = {}
        for r in hits:
            k = fn(r.get(field) or "") or "Unknown"
            out[k] = out.get(k, 0) + 1
        return out
    themes = sorted(tally("reason_for_recall", reason_theme).items(), key=lambda kv: (-kv[1], kv[0]))[:3]
    return {"product_type": hits[0].get("product_type"), "recalls": len(hits),
            "by_class": dict(sorted(tally("classification").items())),
            "by_status": dict(sorted(tally("status").items())),
            "top_themes": [{"theme": t, "recalls": n} for t, n in themes]}


def class_i_recent(rows: list[dict], days: int = 30) -> dict | None:
    """Class I recalls reported within `days` of the archive's latest report date
    (not today's date, so the result is stable between runs), newest first, with
    the keyword reason theme. Class I is FDA's most serious class, but the
    archive says nothing about harm that actually occurred. Rows with an
    unparseable report date are skipped. Returns None when the archive has no
    parseable dates."""
    dated = []
    for r in rows:
        try:
            dated.append((parse_report_date(r.get("report_date") or ""), r))
        except ValueError:
            continue
    if not dated:
        return None
    latest = max(d for d, _ in dated)
    cutoff = latest - dt.timedelta(days=days)
    hits = sorted(((d, r) for d, r in dated if d > cutoff and r.get("classification") == "Class I"),
                  key=lambda x: (x[0], x[1].get("recall_number", "")), reverse=True)
    return {"through": latest.isoformat(), "days": days, "class_i": len(hits),
            "recalls": [{"recall_number": r.get("recall_number"), "report_date": d.isoformat(),
                         "firm": r.get("recalling_firm"), "product_type": r.get("product_type"),
                         "theme": reason_theme(r.get("reason_for_recall", ""))} for d, r in hits[:10]]}


def compare_months(rows: list[dict], a: str, b: str, top: int = 5) -> dict | None:
    """Change in recall counts from month `a` to month `b` (YYYY-MM): totals,
    Class I counts and the keyword reason themes that changed most (by absolute
    change, ties by theme). Returns None if either month is malformed or has no
    rows, so a partial or missing month is never compared silently. Report dates
    reflect when openFDA published a record; a partial latest month will look
    like a drop. Themes are a heuristic, not an FDA taxonomy."""
    ma, mb = month_summary(rows, a), month_summary(rows, b)
    if ma is None or mb is None:
        return None
    def themes(month):
        key = month.replace("-", "")
        out: dict[str, int] = {}
        for r in rows:
            if (r.get("report_date") or "").replace("-", "").startswith(key):
                t = reason_theme(r.get("reason_for_recall", ""))
                out[t] = out.get(t, 0) + 1
        return out
    ta, tb = themes(a), themes(b)
    changes = sorted(((t, tb.get(t, 0) - ta.get(t, 0), ta.get(t, 0), tb.get(t, 0)) for t in set(ta) | set(tb)),
                     key=lambda x: (-abs(x[1]), x[0]))[:top]
    return {"from": ma["month"], "to": mb["month"], "recalls": [ma["recalls"], mb["recalls"]],
            "change": mb["recalls"] - ma["recalls"],
            "class_i": [ma["by_class"].get("Class I", 0), mb["by_class"].get("Class I", 0)],
            "theme_changes": [{"theme": t, "from": x, "to": y, "change": d} for t, d, x, y in changes]}


def top_firms(rows: list[dict], n: int = 5, min_recalls: int = 1) -> dict:
    """Firms with the most recalls in the archive: recalls, Class I recalls,
    distinct report months and the share of all archive recalls. Names are
    matched after trimming and upper-casing only, so spelling variants stay
    separate (a lower bound on any one firm). Blank names are skipped. A firm
    with many recalls is not necessarily a worse actor: large firms sell more
    products. Ties break on name."""
    firms: dict[str, dict] = {}
    for r in rows:
        name = (r.get("recalling_firm") or "").strip().upper()
        if not name:
            continue
        f = firms.setdefault(name, {"recalls": 0, "class_i": 0, "months": set()})
        f["recalls"] += 1
        f["class_i"] += r.get("classification") == "Class I"
        f["months"].add((r.get("report_date") or "")[:6])
    total = sum(f["recalls"] for f in firms.values())
    ranked = sorted(((k, v) for k, v in firms.items() if v["recalls"] >= min_recalls),
                    key=lambda kv: (-kv[1]["recalls"], kv[0]))[:max(n, 0)]
    return {"firms": len(firms), "recalls": total,
            "top": [{"firm": k, "recalls": v["recalls"], "class_i": v["class_i"],
                     "months": len(v["months"] - {""}), "share": round(v["recalls"] / total, 4)}
                    for k, v in ranked]}


def _coverage_dates(rows: list[dict]) -> tuple[list[str], int]:
    dates = set()
    excluded = 0
    for row in rows:
        value = row.get("report_date")
        value = value.strip() if isinstance(value, str) else value
        try:
            parse_report_date(value)
        except ValueError:
            excluded += 1
        else:
            dates.add(value)
    return sorted(dates), excluded


def archive_coverage(rows: list[dict]) -> dict:
    """Show coverage over valid report dates and count excluded rows."""
    return _archive_coverage(rows, *_coverage_dates(rows))


def _archive_coverage(rows: list[dict], dates: list[str], excluded: int) -> dict:
    """What period the local archive covers: first and last report date, number
    of distinct report dates and rows. Every query here describes this sample
    only, which began when tracking started and is not the full FDA database.
    Counts of rows per date, week or month can reflect how and when records
    were collected as much as real recall activity."""
    return {"first_report_date": dates[0] if dates else None, "last_report_date": dates[-1] if dates else None,
            "report_dates": len(dates), "rows": len(rows), "rows_without_valid_report_date": excluded,
            "limitation": "limited sample: this archive covers only the period shown, not the full FDA record; "
                          "with few report dates, patterns may reflect collection and posting timing, "
                          "so none of these outputs establish real surges, trends or FDA posting practice"}


def coverage_detail(rows: list[dict], today: dt.date | None = None) -> dict:
    """archive_coverage plus what a reader needs to judge freshness: the weekday
    of each report date, the gaps in days between consecutive report dates, and
    how many days old the newest report date is (against `today`, default the
    current date). Gaps and weekdays are descriptive of this archive's collection
    and say nothing certain about how FDA publishes."""
    ds, excluded = _coverage_dates(rows)
    base = _archive_coverage(rows, ds, excluded)
    if not ds:
        return base
    parsed = [parse_report_date(d) for d in ds]
    return {**base,
            "weekdays": sorted({d.strftime("%A") for d in parsed}),
            "gaps_days": [(b - a).days for a, b in zip(parsed, parsed[1:])],
            "newest_report_date_age_days": ((today or dt.date.today()) - parsed[-1]).days}


def reason_search(rows: list[dict], keyword: str, top: int = 3) -> dict | None:
    """Case-insensitive keyword search over reason_for_recall: matches, share of
    the archive, counts by classification and product type, the firms with the
    most matches and example recall numbers. A plain substring match, so
    "listeria" also finds longer words and misses misspellings and synonyms.
    Matching records are not a count of events (one event can have many
    records). Returns None for a blank keyword."""
    kw = (keyword or "").strip().lower()
    if not kw:
        return None
    hits = [r for r in rows if kw in (r.get("reason_for_recall") or "").lower()]
    def tally(field):
        out: dict[str, int] = {}
        for r in hits:
            k = (r.get(field) or "").strip() or "(blank)"
            out[k] = out.get(k, 0) + 1
        return dict(sorted(out.items(), key=lambda kv: (-kv[1], kv[0])))
    firms = list(tally("recalling_firm").items())[:max(top, 0)]
    return {"keyword": kw, "matches": len(hits), "archive_rows": len(rows),
            "share": round(len(hits) / len(rows), 4) if rows else 0.0,
            "by_classification": tally("classification"), "by_product_type": tally("product_type"),
            "top_firms": [{"firm": f, "matches": n} for f, n in firms],
            "examples": sorted(r.get("recall_number") or "" for r in hits)[:top]}


def recall_id_check(rows: list[dict], examples: int = 3) -> dict:
    """Empirical consistency of recall numbers (letter-digits-year) with other
    fields, as a data-quality screen: how many match the pattern, how many have a
    year suffix equal to the year of the report date with October rolled forward
    (a guess at a fiscal-year convention, checked here against the data and not
    taken from FDA documentation), and whether each prefix letter maps to one
    product type in this archive. Mismatches are listed as examples; a mismatch
    is a prompt to look at the record, not proof it is wrong."""
    import re
    pat = re.compile(r"^([A-Z])-(\d+)-(\d{4})$")
    bad_format, year_ok, year_bad, letters = [], 0, [], {}
    for r in rows:
        num = (r.get("recall_number") or "").strip()
        m = pat.match(num)
        if not m:
            bad_format.append(num or "(blank)")
            continue
        letters.setdefault(m.group(1), {}).setdefault((r.get("product_type") or "").strip() or "(blank)", 0)
        letters[m.group(1)][(r.get("product_type") or "").strip() or "(blank)"] += 1
        d = (r.get("report_date") or "").strip()
        if len(d) == 8 and d.isdigit():
            fy = int(d[:4]) + (1 if int(d[4:6]) >= 10 else 0)
            if int(m.group(3)) == fy:
                year_ok += 1
            else:
                year_bad.append(num)
    return {"rows": len(rows), "bad_format": len(bad_format), "bad_format_examples": bad_format[:examples],
            "year_suffix_matches_report_year_oct_rolled": year_ok, "year_suffix_mismatch": len(year_bad),
            "year_mismatch_examples": year_bad[:examples],
            "prefix_to_product_type": {k: dict(sorted(v.items())) for k, v in sorted(letters.items())},
            "letters_with_mixed_product_types": sorted(k for k, v in letters.items() if len(v) > 1),
            "note": "empirical screen on a limited sample; the year rule is a hypothesis checked against these rows, not an FDA definition"}


def posting_batches(rows: list[dict], top: int = 5) -> dict | None:
    """How recalls arrive by report_date: number of report dates, median and
    largest batch, the share of all recalls in the largest `top` dates, and the
    batch dates themselves. The archive's few report dates show concentration
    in this sample; on their own they do not establish FDA posting behavior, so
    per-day or per-week counts may reflect posting or collection timing as much
    as recall events. Rows
    without a parseable report_date are skipped and counted."""
    import statistics
    from collections import Counter
    counts: Counter = Counter()
    skipped = 0
    for r in rows:
        d = (r.get("report_date") or "").strip()
        if len(d) == 8 and d.isdigit():
            counts[d] += 1
        else:
            skipped += 1
    if not counts:
        return None
    total = sum(counts.values())
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:max(top, 0)]
    return {"report_dates": len(counts), "recalls": total, "skipped_no_date": skipped,
            "median_batch": statistics.median(counts.values()), "largest_batch": ranked[0][1] if ranked else 0,
            "top_share": round(sum(n for _, n in ranked) / total, 4),
            "top": [{"report_date": d, "recalls": n} for d, n in ranked]}


def initiation_lag(rows: list[dict]) -> dict | None:
    """Days between recall_initiation_date and report_date on each record.

    Both are fields on the record: initiation is the date the firm began the
    recall, report_date is the date on the report row in this archive. A
    positive number means the report row is dated after the recorded
    initiation; what drives any gap is not in this data. Negative lags
    (report date before initiation) and missing or unparseable dates are
    counted, not hidden.
    """
    import statistics
    lags: list[int] = []
    by_class: dict[str, list[int]] = {}
    missing = invalid = negative = 0
    for r in rows:
        rd = (r.get("report_date") or "").strip()
        ini = (r.get("recall_initiation_date") or "").strip()
        if not rd or not ini:
            missing += 1
            continue
        try:
            lag = (parse_report_date(rd) - parse_report_date(ini)).days
        except ValueError:
            invalid += 1
            continue
        lags.append(lag)
        by_class.setdefault(r.get("classification") or "Unknown", []).append(lag)
        if lag < 0:
            negative += 1
    if not lags:
        return None
    return {"records_with_both_dates": len(lags), "missing_a_date": missing, "unparseable_dates": invalid,
            "median_lag_days": statistics.median(lags), "min_lag_days": min(lags), "max_lag_days": max(lags),
            "negative_lags": negative,
            "median_lag_by_class": {k: statistics.median(v) for k, v in sorted(by_class.items())}}


def firm_status_mix(rows: list[dict], n: int = 5) -> dict | None:
    """For the firms with the most recalls in the archive: how their recalls
    split across status values, with the ongoing share. Status is the
    archive's last known value: the daily update refreshes status only for
    recalls seen again inside the fetch window, so the mix can lag FDA's
    current record. Counts are recalls, not events, and no judgment about
    the firm."""
    counts: dict[str, dict[str, int]] = {}
    for r in rows:
        firm = r.get("recalling_firm") or "Unknown"
        counts.setdefault(firm, {})[r.get("status") or "Unknown"] = counts.get(firm, {}).get(r.get("status") or "Unknown", 0) + 1
    if not counts:
        return None
    ranked = sorted(counts.items(), key=lambda kv: (-sum(kv[1].values()), kv[0]))[:max(n, 0)]
    firms = []
    for firm, mix in ranked:
        total = sum(mix.values())
        ongoing = mix.get("Ongoing", 0)
        firms.append({"firm": firm, "recalls": total, "by_status": dict(sorted(mix.items())),
                      "ongoing_share": round(ongoing / total, 4) if total else 0.0})
    return {"firms": firms}


def type_class_mix(rows: list[dict]) -> dict | None:
    """Classification mix for every product type side by side: recalls, count
    per class and the Class I share. Counts are records in a limited sample,
    not events, and a type with few records has a noisy share, so the record
    count sits next to every share. No judgment about a product type."""
    mix: dict[str, dict[str, int]] = {}
    for r in rows:
        t = r.get("product_type") or "Unknown"
        c = r.get("classification") or "Unknown"
        mix.setdefault(t, {})[c] = mix.get(t, {}).get(c, 0) + 1
    if not mix:
        return None
    out = []
    for t, by in sorted(mix.items(), key=lambda kv: (-sum(kv[1].values()), kv[0])):
        n = sum(by.values())
        out.append({"product_type": t, "recalls": n, "by_class": dict(sorted(by.items())),
                    "class_i_share": round(by.get("Class I", 0) / n, 4)})
    return {"types": out}


def theme_by_month(rows: list[dict]) -> dict | None:
    """Per report month: recall records per keyword reason theme (the same
    heuristic as the theme view, not an FDA taxonomy), with the month's total.
    Records are a limited sample, not events, and one event can produce many
    records, so a theme that jumps in one month may be a single multi-product
    event. Records with a missing or unparseable report date are counted
    separately and left out. None when no record has a usable report date."""
    cells: dict[str, dict[str, int]] = {}
    skipped = 0
    for r in rows:
        try:
            d = parse_report_date(r.get("report_date") or "")
        except (ValueError, TypeError):
            skipped += 1
            continue
        m = f"{d.year:04d}-{d.month:02d}"
        t = reason_theme(r.get("reason_for_recall") or "")
        cells.setdefault(m, {})[t] = cells.get(m, {}).get(t, 0) + 1
    if not cells:
        return None
    return {"months": [{"month": m, "recalls": sum(by.values()),
                        "by_theme": dict(sorted(by.items(), key=lambda kv: (-kv[1], kv[0])))}
                       for m, by in sorted(cells.items())],
            "undated_records": skipped}


def firms_by_month(rows: list[dict]) -> dict | None:
    """Per report month: recall records, distinct recalling firms (names
    compared after trimming and lower-casing) and records per firm, oldest
    month first. Records are a limited sample and one event can produce many
    records, so a high records-per-firm figure can be one firm's multi-product
    event; the firm name is as recorded, so spelling variants count as
    separate firms (see firmvariants). Records with a missing or unparseable
    report date are counted separately and left out. None when no record has
    a usable report date."""
    months: dict[str, list] = {}
    skipped = 0
    for r in rows:
        try:
            d = parse_report_date(r.get("report_date") or "")
        except (ValueError, TypeError):
            skipped += 1
            continue
        m = months.setdefault(f"{d.year:04d}-{d.month:02d}", [0, set()])
        m[0] += 1
        m[1].add((r.get("recalling_firm") or "").strip().lower())
    if not months:
        return None
    return {"months": [{"month": k, "recalls": n, "firms": len(f), "records_per_firm": round(n / len(f), 2)}
                       for k, (n, f) in sorted(months.items())],
            "undated_records": skipped}


def status_by_month(rows: list[dict]) -> dict | None:
    """Recall records per status per report month, with each month's total and
    ongoing share. Status is the archive's last known value, so months
    differ in how long records have had to
    be closed, and the status can lag FDA's current record; read it as
    descriptive. Records are a limited sample, not events. Records with a missing or unparseable report date are counted
    separately and left out. None when no record has a usable report date."""
    cells: dict[str, dict[str, int]] = {}
    skipped = 0
    for r in rows:
        try:
            d = parse_report_date(r.get("report_date") or "")
        except (ValueError, TypeError):
            skipped += 1
            continue
        m = f"{d.year:04d}-{d.month:02d}"
        st = r.get("status") or "Unknown"
        cells.setdefault(m, {})[st] = cells.get(m, {}).get(st, 0) + 1
    if not cells:
        return None
    return {"months": [{"month": m, "recalls": sum(by.values()), "by_status": dict(sorted(by.items())),
                        "ongoing_share": round(by.get("Ongoing", 0) / sum(by.values()), 4)}
                       for m, by in sorted(cells.items())],
            "undated_records": skipped}


def type_by_month(rows: list[dict]) -> dict | None:
    """Recall records per product type per report month, with each month's
    total. Records are a limited sample, not events, and one event can produce
    many records. Records with a missing or unparseable report date are
    counted separately and left out. None when no record has a usable report
    date."""
    cells: dict[str, dict[str, int]] = {}
    skipped = 0
    for r in rows:
        try:
            d = parse_report_date(r.get("report_date") or "")
        except (ValueError, TypeError):
            skipped += 1
            continue
        m = f"{d.year:04d}-{d.month:02d}"
        t = r.get("product_type") or "Unknown"
        cells.setdefault(m, {})[t] = cells.get(m, {}).get(t, 0) + 1
    if not cells:
        return None
    return {"months": [{"month": m, "recalls": sum(by.values()), "by_type": dict(sorted(by.items()))}
                       for m, by in sorted(cells.items())],
            "undated_records": skipped}


def class_i_by_month(rows: list[dict]) -> dict | None:
    """Per report month: recall records, Class I records and the Class I share,
    oldest month first. Records are a limited sample, not events, and one
    event can produce many records, so a month with few records has a noisy
    share; the record count sits next to every share. Records with a missing
    or unparseable report date are counted separately and left out. None when
    no record has a usable report date."""
    months: dict[str, list[int]] = {}
    skipped = 0
    for r in rows:
        try:
            d = parse_report_date(r.get("report_date") or "")
        except (ValueError, TypeError):
            skipped += 1
            continue
        m = months.setdefault(f"{d.year:04d}-{d.month:02d}", [0, 0])
        m[0] += 1
        m[1] += (r.get("classification") or "") == "Class I"
    if not months:
        return None
    return {"months": [{"month": k, "recalls": n, "class_i": c, "class_i_share": round(c / n, 4)}
                       for k, (n, c) in sorted(months.items())],
            "undated_records": skipped}


def class_i_firms(rows: list[dict], n: int = 5) -> dict | None:
    """Firms with the most Class I recall records, each with its total records
    and Class I share. Class I is FDA's most serious classification, but
    counts here are records in a limited sample (one event can produce many
    records), so a high count shows archive volume, not worse behavior by the
    firm. Firms with no Class I records are left out; None when the archive is
    empty."""
    if not rows:
        return None
    tot: dict[str, int] = {}
    one: dict[str, int] = {}
    for r in rows:
        f = r.get("recalling_firm") or "Unknown"
        tot[f] = tot.get(f, 0) + 1
        if r.get("classification") == "Class I":
            one[f] = one.get(f, 0) + 1
    ranked = sorted(one.items(), key=lambda kv: (-kv[1], kv[0]))[:max(n, 0)]
    return {"class_i_records": sum(one.values()), "firms_with_class_i": len(one),
            "firms": [{"firm": f, "class_i": c, "records": tot[f], "class_i_share": round(c / tot[f], 4)} for f, c in ranked]}


def _positive_int(text: str) -> int:
    """argparse type: a whole number >= 1. A zero or negative --n/--top/--min/--days used to return an
    empty or meaningless result without saying why."""
    try:
        value = int(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"{text!r} is not a whole number") from None
    if value < 1:
        raise argparse.ArgumentTypeError(f"must be 1 or more, got {value}")
    return value


def reported_since(rows: list[dict], since: dt.date) -> list[dict]:
    """Archive records with a report date on or after `since`, Class I first and
    newest first within a class. Rows without a valid report date are left out."""
    found = []
    for r in rows:
        try:
            day = dt.datetime.strptime((r.get("report_date") or "").strip(), "%Y%m%d").date()
        except ValueError:
            continue
        if day >= since:
            found.append((day, r))
    rank = {"Class I": 0, "Class II": 1, "Class III": 2}
    found.sort(key=lambda p: (rank.get(p[1].get("classification"), 3), -p[0].toordinal(), p[1].get("recall_number") or ""))
    return [{"recall_number": r.get("recall_number"), "report_date": day.isoformat(),
             "classification": r.get("classification"), "product_type": r.get("product_type"),
             "firm": r.get("recalling_firm"), "status": r.get("status"), "reason": r.get("reason_for_recall")}
            for day, r in found]


def archive_integrity(rows: list[dict]) -> dict:
    """Checks a reviewer would run before trusting counts from the archive: repeated
    recall numbers, unreadable report or initiation dates, an initiation date after
    the report date, and classifications other than Class I, II, III or Not Yet Classified. Each check
    lists up to 10 recall numbers."""
    def day(value):
        try:
            return dt.datetime.strptime((value or "").strip(), "%Y%m%d").date()
        except ValueError:
            return None
    found: dict[str, list[str]] = {"missing_recall_number": [], "duplicate_recall_number": [], "bad_report_date": [],
                                   "bad_initiation_date": [], "initiated_after_report": [], "unknown_classification": []}
    seen: set[str] = set()
    for r in rows:
        number = (r.get("recall_number") or "").strip()
        if unnumbered(number):
            found["missing_recall_number"].append("(blank)")
        elif number in seen:
            found["duplicate_recall_number"].append(number)
        seen.add(number)
        reported, initiated = day(r.get("report_date")), day(r.get("recall_initiation_date"))
        if reported is None:
            found["bad_report_date"].append(number)
        if initiated is None:
            found["bad_initiation_date"].append(number)
        if reported and initiated and initiated > reported:
            found["initiated_after_report"].append(number)
        if r.get("classification") not in ("Class I", "Class II", "Class III", "Not Yet Classified"):
            found["unknown_classification"].append(number)
    return {"rows": len(rows), "passed": bool(rows) and not any(found.values()),
            "checks": {name: {"count": len(numbers), "examples": numbers[:10]} for name, numbers in found.items()}}


def year_summary(rows: list[dict]) -> list[dict]:
    """Per report-date calendar year in the archive: records, Class I records,
    last known Ongoing records, distinct firm names, and the first and last
    report dates held, so a partly covered year is visible."""
    years: dict[str, list[dict]] = {}
    for row in rows:
        raw = (row.get("report_date") or "").strip()
        try:
            day = dt.datetime.strptime(raw, "%Y%m%d").date()
        except ValueError:
            continue
        years.setdefault(str(day.year), []).append({**row, "_day": day})
    return [{"year": year, "records": len(group),
             "class_i": sum(r.get("classification") == "Class I" for r in group),
             "ongoing": sum((r.get("status") or "").strip() == "Ongoing" for r in group),
             "firm_names": len({(r.get("recalling_firm") or "").strip().casefold() for r in group} - {""}),
             "first_report_date": min(r["_day"] for r in group).isoformat(),
             "last_report_date": max(r["_day"] for r in group).isoformat()}
            for year, group in sorted(years.items())]


def main(argv: list[str] | None = None, archive: Path | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("recall", "firm", "theme", "month", "ptype"):
        sub.add_parser(name).add_argument("key")
    cmp_ = sub.add_parser("compare"); cmp_.add_argument("month_a"); cmp_.add_argument("month_b")
    tf = sub.add_parser("topfirms"); tf.add_argument("--n", type=_positive_int, default=5)
    sub.add_parser("unusualweeks")
    sub.add_parser("coverage")
    sub.add_parser("years", help="records per report-date calendar year held in the archive")
    sn = sub.add_parser("since", help="records reported on or after a date, Class I first")
    sn.add_argument("date", type=dt.date.fromisoformat); sn.add_argument("--csv", action="store_true")
    sub.add_parser("integrity", help="data checks on the archive; exit 2 if any fails")
    sub.add_parser("changes")
    cq = sub.add_parser("classiqueue"); cq.add_argument("--n", type=_positive_int, default=25); cq.add_argument("--csv", action="store_true")
    sub.add_parser("initlag")
    sub.add_parser("classmonth")
    sub.add_parser("typemonth")
    sub.add_parser("statusmonth")
    sub.add_parser("firmmonth")
    sub.add_parser("thememonth")
    sub.add_parser("themekeywords")
    sub.add_parser("typeclass")
    ss = sub.add_parser("slowshare"); ss.add_argument("--days", type=_positive_int, default=60)
    oi = sub.add_parser("ongoingintervals"); oi.add_argument("--min", type=_positive_int, default=10)
    cii = sub.add_parser("classiintervals"); cii.add_argument("--min", type=_positive_int, default=10)
    tyl = sub.add_parser("typelag"); tyl.add_argument("--min", type=_positive_int, default=10)
    tl = sub.add_parser("themelag"); tl.add_argument("--min", type=_positive_int, default=10)
    ci_ = sub.add_parser("classifirms"); ci_.add_argument("--n", type=_positive_int, default=5)
    fs = sub.add_parser("firmstatus"); fs.add_argument("--n", type=_positive_int, default=5)
    sub.add_parser("idcheck")
    sub.add_parser("firmvariants")
    sub.add_parser("reasonsearch").add_argument("keyword")
    wl = sub.add_parser("watchlist"); wl.add_argument("terms", nargs="+"); wl.add_argument("--csv", action="store_true")
    pb = sub.add_parser("batches"); pb.add_argument("--top", type=_positive_int, default=5)
    tfo = sub.add_parser("themefocus"); tfo.add_argument("--min", type=_positive_int, default=5)
    sub.add_parser("newfirms").add_argument("--days", type=_positive_int, default=30)
    sub.add_parser("classi").add_argument("--days", type=_positive_int, default=30)
    args = ap.parse_args(argv)
    rows = load_archive(archive or DEFAULT_ARCHIVE)
    if args.cmd == "themefocus":
        print(json.dumps({"firms": firm_theme_focus(rows, args.min), "note": "themes are a keyword heuristic, not an FDA "
                          "taxonomy; a high share is a triage prompt and no judgment about the firm; many records can come from one recall event, so counts can overstate repeat behavior",
                          "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "reasonsearch":
        result = reason_search(rows, args.keyword)
        if result is None:
            print("need a non-blank keyword")
            return 1
        print(json.dumps({**result, "note": "substring match on the recall reason text; records are not events, and the "
                          "archive is a limited sample", "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "watchlist":
        result = watchlist(rows, args.terms)
        if not result:
            print("need at least one non-blank term")
            return 1
        if args.csv:
            buffer = io.StringIO()
            writer = csv.writer(buffer, lineterminator="\n")
            writer.writerow(["term", "records", "class_i", "ongoing", "latest_report_date", "recall_numbers"])
            for r in result:
                # a term starting with =, +, - or @ would run as a formula in a spreadsheet
                term = "'" + r["term"] if r["term"][0] in "=+-@" else r["term"]
                writer.writerow([term, r["records"], r["class_i"], r["ongoing"], r["latest_report_date"] or "",
                                 " ".join(r["recall_numbers"])])
            print(buffer.getvalue(), end="")
            return 0
        print(json.dumps({"watchlist": result, "note": "whole-word match on firm name and reason text only; the archive has no "
                          "product description and is a limited sample, so no match does not mean no recall. Statuses can be "
                          "out of date and records are not events", "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "firmvariants":
        print(json.dumps({**firm_name_variants(rows), "note": "exact normalization only (case, punctuation, legal suffixes such as Inc or LLC); "
                          "it cannot tell whether differently spelled names are the same company, so topfirms counts may still split or merge firms",
                          "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "idcheck":
        out = recall_id_check(rows)
        print(json.dumps({**out, "coverage": archive_coverage(rows)}, indent=2))
        return 0 if not (out["bad_format"] or out["letters_with_mixed_product_types"]) else 1
    if args.cmd == "changes":
        log = (archive or DEFAULT_ARCHIVE).parent / "field_changes.csv"
        changes = load_archive(log)
        if not changes:
            print("no status or classification changes logged yet")
            return 1
        print(json.dumps(summarize_changes(changes, rows), indent=2))
        return 0
    if args.cmd == "slowshare":
        out = slow_reported_share_by_class(rows, args.days)
        if not out:
            print("no records carry a usable initiation-to-report lag")
            return 1
        print(json.dumps({"classes": out, "slow_days": args.days, "slow_clusters": slow_record_clusters(rows, args.days),
                          "note": f"slow means the report date is more than {args.days} days after the recorded initiation date, an illustrative "
                                  "cut-off and not an FDA standard; both dates are record fields, records with a negative or missing lag are left out; "
                                  "records in a limited sample, not events, so one event can produce many slow records; slow_clusters groups the slow records by firm "
                                  "and initiation date (a heuristic, not an FDA event id) so a few large groups show up as a few events",
                          "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "ongoingintervals":
        out = ongoing_share_with_interval(rows, args.min)
        if not out:
            print(f"no product type has {args.min} or more records")
            return 1
        print(json.dumps({"product_types": out, "min_records": args.min,
                          "note": "ongoing means FDA has not terminated the recall; recent records are more likely to be ongoing simply because they are "
                                  "newer, so a high share can reflect when the records were reported. 95% Wilson intervals on records in a limited "
                                  "sample, not events; one event can produce many records, so the intervals are narrower than they should be. "
                                  "Overlap means this sample cannot separate the types; non-overlap is a prompt to look, not a finding",
                          "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "classiintervals":
        out = product_class_i_intervals(rows, args.min)
        if not out:
            print(f"no product type has {args.min} or more records")
            return 1
        print(json.dumps({"product_types": out, "min_records": args.min,
                          "note": "95% Wilson intervals on records in a limited sample, not events; one event can produce many records, so the "
                                  "intervals are narrower than they should be. Overlapping intervals mean this sample cannot separate the types; "
                                  "non-overlap is a prompt to look, not a finding. Class I is FDA's most serious classification, not a measure of harm "
                                  "that occurred",
                          "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "typelag":
        out = lag_by_type_ranked(rows, args.min)
        if not out:
            print(f"no product type has {args.min} or more records with a usable initiation-to-report lag")
            return 1
        print(json.dumps({"product_types": out, "min_records": args.min,
                          "note": "lag is days from the recorded initiation date to the report date, both record fields; records in a limited "
                                  "sample, not events, and one event can produce many records, so a type with a long median may be a few "
                                  "events (check slowshare clusters before reading a process into it). Records with a negative or missing lag are left out",
                          "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "themelag":
        out = lag_by_reason_theme(rows, args.min)
        if not out:
            print(f"no reason theme has {args.min} or more records with a usable initiation-to-report lag")
            return 1
        print(json.dumps({"themes": out, "min_records": args.min,
                          "note": "lag is days from the recorded initiation date to the report date, both record fields; themes are a keyword "
                                  "heuristic, not an FDA taxonomy; records in a limited sample, not events, and one event can produce many "
                                  "records, so a theme with a long median may be a few events. Records with a negative or missing lag are left out",
                          "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "themekeywords":
        print(json.dumps({"matches": theme_keyword_audit(rows),
                          "note": "the first matching keyword per record; themes are a heuristic, not an FDA taxonomy",
                          "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "thememonth":
        result = theme_by_month(rows)
        if result is None:
            print("no dated recalls in the archive")
            return 1
        print(json.dumps({**result, "note": "themes are a keyword heuristic, not an FDA taxonomy; records in a limited sample, "
                          "not events, and one event can produce many records", "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "firmmonth":
        result = firms_by_month(rows)
        if result is None:
            print("no dated recalls in the archive")
            return 1
        print(json.dumps({**result, "note": "records in a limited sample, not events; one event can produce many records, "
                          "and firm names are as recorded, so spelling variants count as separate firms",
                          "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "statusmonth":
        result = status_by_month(rows)
        if result is None:
            print("no dated recalls in the archive")
            return 1
        print(json.dumps({**result, "note": "status is the archive's last known value and can lag FDA's current record, "
                          "and months differ in how long records have had to change status. Records in a limited sample, "
                          "not events; descriptive only", "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "typemonth":
        result = type_by_month(rows)
        if result is None:
            print("no dated recalls in the archive")
            return 1
        print(json.dumps({**result, "note": "records in a limited sample, not events; one recall event can produce many "
                          "records", "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "classmonth":
        result = class_i_by_month(rows)
        if result is None:
            print("no dated recalls in the archive")
            return 1
        print(json.dumps({**result, "note": "records in a limited sample, not events; shares for months with few "
                          "records are noisy, so read them with the record count", "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "initlag":
        result = initiation_lag(rows)
        if result is None:
            print("no records carry both an initiation and a report date")
            return 1
        print(json.dumps({**result, "note": "both dates are record fields; this data does not say what drives a gap "
                          "between them, and the archive is a limited sample",
                          "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "firmstatus":
        result = firm_status_mix(rows, args.n)
        if result is None:
            print("no recalls in the archive")
            return 1
        print(json.dumps({**result, "note": "status is the archive's last known value and can lag FDA's current "
                          "record for recalls outside the refresh window; counts are recalls, not events",
                          "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "typeclass":
        result = type_class_mix(rows)
        if result is None:
            print("no recalls in the archive")
            return 1
        print(json.dumps({**result, "note": "records in a limited sample, not events; shares for types with few "
                          "records are noisy, so read them with the record count", "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "classifirms":
        result = class_i_firms(rows, args.n)
        if result is None:
            print("no recalls in the archive")
            return 1
        print(json.dumps({**result, "note": "records in a limited sample; one recall event can produce many records, so a "
                          "high count shows archive volume and no judgment about the firm", "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "since":
        result = reported_since(rows, args.date)
        if args.csv:
            buffer = io.StringIO()
            writer = csv.writer(buffer, lineterminator="\n")
            fields = ["recall_number", "report_date", "classification", "product_type", "firm", "status", "reason"]
            writer.writerow(fields)
            writer.writerows([_csv_safe(r[f]) for f in fields] for r in result)
            print(buffer.getvalue(), end="")
            return 0
        print(json.dumps({"since": args.date.isoformat(), "records": len(result), "recalls": result,
                          "note": "filtered on report date among records this project retrieved, so an empty or short list "
                          "does not mean no recall. Status is the last one seen", "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "integrity":
        result = archive_integrity(rows)
        print(json.dumps({**result, "note": "shape checks on the retrieved records; passing does not show the values match FDA's"}, indent=2))
        return 0 if result["passed"] else 2
    if args.cmd == "years":
        result = year_summary(rows)
        if not result:
            print("no dated recalls in the archive")
            return 1
        print(json.dumps({"years": result, "note": "only records this project retrieved, so a year is not a full FDA year and "
                          "years must not be compared without looking at their first and last report dates. Records are not "
                          "recall events; status is the last one seen", "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "coverage":
        print(json.dumps(coverage_detail(rows), indent=2))
        return 0
    if args.cmd == "batches":
        result = posting_batches(rows, args.top)
        if result is None:
            print("no dated recalls in the archive")
            return 1
        print(json.dumps({**result, "note": "descriptive; recalls in this archive are concentrated on few report dates, which may reflect "
                          "posting or collection timing (not confirmed here), so a large batch is not evidence of a surge in recalls",
                          "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "newfirms":
        print(json.dumps({**new_firms(rows, args.days), "note": "new to this archive, which only covers the period tracked; "
                          "not new to FDA, and no judgment about the firm"}, indent=2))
        return 0
    if args.cmd == "unusualweeks":
        print(json.dumps({**unusual_weeks(rows), "note": "heuristic band (median +/- 2*sqrt(median)); "
                          "report-date counts may reflect posting or collection timing, so flags are prompts to look, not findings",
                          "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "topfirms":
        print(json.dumps(top_firms(rows, args.n), indent=2))
        return 0
    if args.cmd == "compare":
        result = compare_months(rows, args.month_a, args.month_b)
        if result is None:
            print("need two months (YYYY-MM) that both have recalls in the archive")
            return 1
        print(json.dumps({**result, "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "classiqueue":
        out = class_one_open_notices(rows, dt.date.today(), args.n)
        if not out["rows"]:
            print("no ongoing Class I records in the archive")
            return 1
        if args.csv:
            print(class_one_queue_csv(out["rows"]), end="")
            return 0
        print(json.dumps({**out, "note": "records are grouped by matching firm, reason text, report date and product type, not an FDA event id; "
                          "status is the last one openFDA returned to this project and can lag, so confirm on FDA's site before acting",
                          "coverage": archive_coverage(rows)}, indent=2))
        return 0
    if args.cmd == "classi":
        result = class_i_recent(rows, args.days)
        if result is None:
            print("no dated recalls in the archive")
            return 1
        print(json.dumps(result, indent=2))
        return 0
    handler = {"recall": find_recall, "firm": firm_summary, "theme": theme_summary, "month": month_summary, "ptype": product_type_summary}[args.cmd]
    result = handler(rows, args.key.strip())     # stray spaces are not part of an id, month or name
    if result is None:
        print(f"no {args.cmd} found for {args.key!r}")
        return 1
    print(json.dumps(result, indent=2))
    return 0
