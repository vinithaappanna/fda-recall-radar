import datetime as dt
import json

import pytest

from recallradar import api


class FakeResponse:
    def __init__(self, status_code, payload=None):
        self.status_code = status_code
        self._payload = payload or {}
        self.text = json.dumps(self._payload)

    def json(self):
        return self._payload


class FakeSession:
    """Hands out a scripted list of responses, one per call."""

    def __init__(self, pages):
        self.pages = pages
        self.calls = []

    def get(self, url, params=None, timeout=None):
        self.calls.append((url, params))
        return self.pages[len(self.calls) - 1]


def test_fda_date():
    assert api.fda_date(dt.date(2026, 11, 15)) == "20261115"


def test_date_range_query():
    got = api.date_range_query("report_date", dt.date(2026, 11, 1), dt.date(2026, 11, 15))
    assert got == "report_date:[20261101 TO 20261115]"


def test_date_range_query_rejects_reversed_range():
    with pytest.raises(ValueError):
        api.date_range_query("report_date", dt.date(2026, 11, 15), dt.date(2026, 11, 1))


def test_fetch_returns_empty_only_on_explicit_no_matches_404():
    session = FakeSession([FakeResponse(404, {"error": {"code": "NOT_FOUND", "message": "No matches found!"}})])
    out = api.fetch_enforcement("drug", dt.date(2026, 11, 1), dt.date(2026, 11, 15), session=session)
    assert out == []


def test_fetch_paginates_until_short_page():
    full_page = [{"recall_number": f"R-{i:03d}"} for i in range(api.PAGE_SIZE)]
    last_page = [{"recall_number": "R-LAST"}]
    session = FakeSession([
        FakeResponse(200, {"results": full_page}),
        FakeResponse(200, {"results": last_page}),
    ])
    out = api.fetch_enforcement("food", dt.date(2026, 11, 1), dt.date(2026, 11, 15), session=session)
    assert len(out) == api.PAGE_SIZE + 1
    assert len(session.calls) == 2
    assert session.calls[1][1]["skip"] == api.PAGE_SIZE


def test_fetch_raises_on_server_error(monkeypatch):
    monkeypatch.setattr(api.time, "sleep", lambda s: None)   # persistent 500: all attempts fail
    session = FakeSession([FakeResponse(500, {"error": "boom"})] * api.ATTEMPTS)
    with pytest.raises(api.OpenFDAError):
        api.fetch_enforcement("device", dt.date(2026, 11, 1), dt.date(2026, 11, 15), session=session)


def test_fetch_rejects_unknown_product_area():
    with pytest.raises(ValueError):
        api.fetch_enforcement("cosmetics", dt.date(2026, 11, 1), dt.date(2026, 11, 15))


def test_fetch_meta_returns_meta_block():
    session = FakeSession([FakeResponse(200, {"meta": {"last_updated": "2026-11-04"}})])
    assert api.fetch_meta("drug", session=session)["last_updated"] == "2026-11-04"


def test_fetch_meta_raises_on_error(monkeypatch):
    monkeypatch.setattr(api.time, "sleep", lambda s: None)
    session = FakeSession([FakeResponse(500, {})] * api.ATTEMPTS)
    with pytest.raises(api.OpenFDAError):
        api.fetch_meta("food", session=session)


def test_fetch_does_not_silently_return_a_full_page_at_limit():
    start, end = dt.date(2026, 11, 1), dt.date(2026, 11, 15)
    batch = [{"recall_number": str(i)} for i in range(api.PAGE_SIZE)]
    for meta in ({}, {"results": {"total": api.PAGE_SIZE + 1}}):
        session = FakeSession([FakeResponse(200, {"results": batch, "meta": meta})])
        with pytest.raises(api.OpenFDAError, match="fetch limit"):
            api.fetch_enforcement("food", start, end, session=session, max_pages=1)
    session = FakeSession([FakeResponse(200, {"results": batch, "meta": {"results": {"total": len(batch)}}})])
    assert api.fetch_enforcement("food", start, end, session=session, max_pages=1) == batch


def test_fetch_rejects_premature_end_on_short_page_or_later_404(monkeypatch):
    monkeypatch.setattr(api.time, "sleep", lambda seconds: None)
    start, end = dt.date(2026, 11, 1), dt.date(2026, 11, 15)
    full = [{"recall_number": str(i)} for i in range(api.PAGE_SIZE)]
    for pages in (
        [FakeResponse(200, {"results": full[:1], "meta": {"results": {"total": 2}}})],
        [FakeResponse(200, {"results": full}), FakeResponse(404)],
    ):
        with pytest.raises(api.OpenFDAError, match="pagination ended"):
            api.fetch_enforcement("drug", start, end, session=FakeSession(pages))


@pytest.mark.parametrize("payload", [{}, {"results": {}}, {"results": [1]}, {"results": [], "meta": None}])
def test_fetch_rejects_invalid_success_response(payload):
    day = dt.date(2026, 11, 1)
    with pytest.raises(api.OpenFDAError):
        api.fetch_enforcement("food", day, day, session=FakeSession([FakeResponse(200, payload)]))


def test_fetch_keeps_advertised_total_across_pages(monkeypatch):
    monkeypatch.setattr(api.time, "sleep", lambda _: None)
    day = dt.date(2026, 12, 1)
    rows = [{"recall_number": str(i)} for i in range(api.PAGE_SIZE)]
    first = FakeResponse(200, {"results": rows, "meta": {"results": {"total": len(rows) + 2}}})
    for second in ({"results": rows[:1]}, {"results": rows[:1], "meta": {"results": {"total": len(rows) + 1}}}):
        with pytest.raises(api.OpenFDAError):
            api.fetch_enforcement("food", day, day, session=FakeSession([first, FakeResponse(200, second)]))


def test_transport_timeout_is_reported_as_openfda_error():
    import requests

    class TimeoutSession:
        def get(self, *args, **kwargs):
            raise requests.Timeout()

    day = dt.date(2026, 12, 1)
    with pytest.raises(api.OpenFDAError, match=r"food \(Timeout\)"):
        api.fetch_meta("food", session=TimeoutSession())
    with pytest.raises(api.OpenFDAError, match=r"drug \(Timeout\)"):
        api.fetch_enforcement("drug", day, day, session=TimeoutSession())


def test_fetch_rejects_malformed_recall_ids_but_keeps_unnumbered_records():
    day = dt.date(2026, 12, 15)
    for number in (123, [], " R1 "):
        with pytest.raises(api.OpenFDAError, match="malformed recall number"):
            api.fetch_enforcement("food", day, day, session=FakeSession([
                FakeResponse(200, {"results": [{"recall_number": number}]})]))
    records = [{"recall_number": None}, {"recall_number": ""}, {}]
    assert api.fetch_enforcement("food", day, day, session=FakeSession([
        FakeResponse(200, {"results": records})])) == records


@pytest.mark.parametrize('field', ['report_date', 'recall_initiation_date', 'classification',
                                  'product_type', 'recalling_firm', 'reason_for_recall', 'status'])
def test_enforcement_checks_shape_of_optional_fields_used_in_reports(field):
    day = dt.date(2026, 12, 16)
    bad = FakeResponse(200, {'results': [{'recall_number': 'R1', field: {'not': 'text'}}]})
    with pytest.raises(api.OpenFDAError, match=f'non-text {field}'):
        api.fetch_enforcement('food', day, day, session=FakeSession([bad]))
    good = {'recall_number': 'R1', field: None}
    assert api.fetch_enforcement('food', day, day, session=FakeSession([
        FakeResponse(200, {'results': [good]})])) == [good]


@pytest.mark.parametrize('payload', [{}, {'error': 'Not Found'}, {'error': {'code': 'NOT_FOUND', 'message': 'Unknown route'}}])
def test_fetch_does_not_treat_other_404_responses_as_no_recall_records(payload):
    day = dt.date(2026, 11, 19)
    with pytest.raises(api.OpenFDAError, match='unexpected 404'):
        api.fetch_enforcement('device', day, day, session=FakeSession([FakeResponse(404, payload)]))


class _Resp:
    def __init__(self, status):
        self.status_code = status
        self.text = "busy"

    def json(self):
        return {"meta": {"last_updated": "2026-12-16"}}


class _Flaky:
    def __init__(self, outcomes):
        self.outcomes, self.calls = list(outcomes), 0

    def get(self, *a, **k):
        self.calls += 1
        out = self.outcomes.pop(0)
        if isinstance(out, Exception):
            raise out
        return _Resp(out)


def test_transient_failures_are_retried_then_succeed(monkeypatch):
    import requests
    from recallradar import api

    waits = []
    monkeypatch.setattr(api.time, "sleep", waits.append)
    http = _Flaky([requests.ConnectionError(), 503, 200])
    assert api.fetch_meta("food", session=http) == {"last_updated": "2026-12-16"}
    assert http.calls == 3 and waits == [1, 2]


def test_retries_stop_after_three_and_client_errors_are_not_retried(monkeypatch):
    import pytest
    import requests
    from recallradar import api

    monkeypatch.setattr(api.time, "sleep", lambda s: None)
    for outcomes, calls in (([429, 429, 429], 3), ([requests.Timeout()] * 3, 3), ([400], 1)):
        http = _Flaky(outcomes)
        with pytest.raises(api.OpenFDAError):
            api.fetch_meta("food", session=http)
        assert http.calls == calls


def test_fetch_by_numbers_batches_and_drops_unrequested_rows(monkeypatch):
    from recallradar import api

    queries = []

    class Resp:
        def __init__(self, status, payload):
            self.status_code, self._payload = status, payload

        def json(self):
            return self._payload

    class Session:
        def get(self, url, params, timeout):
            queries.append(params["search"])
            if len(queries) == 2:
                return Resp(404, {"error": {"code": "NOT_FOUND"}})
            return Resp(200, {"results": [{"recall_number": "D-0", "status": "Terminated"},
                                          {"recall_number": "D-999", "status": "Ongoing"},
                                          {"recall_number": "D-1", "status": 5}]})

    monkeypatch.setattr(api.time, "sleep", lambda s: None)
    out = api.fetch_by_numbers("drug", [f"D-{i}" for i in range(60)] + ['bad"id'], session=Session())
    assert [r["recall_number"] for r in out] == ["D-0"]
    assert len(queries) == 2 and queries[0].count('"D-') == 50 and queries[1].count('"D-') == 10
