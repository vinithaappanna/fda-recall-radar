import importlib.util
from pathlib import Path

import pytest

path = Path(__file__).resolve().parents[1] / 'scripts' / 'daily_update.py'
spec = importlib.util.spec_from_file_location('recall_update', path)
update = importlib.util.module_from_spec(spec)
spec.loader.exec_module(update)


def test_archive_rejects_duplicate_records_and_preserves_bytes(tmp_path):
    archive = tmp_path / 'archive.csv'
    update.write_history(archive, {'R1': {'recall_number': 'R1'}, 'R2': {'recall_number': 'R1'}})
    before = archive.read_bytes()
    with pytest.raises(ValueError, match='Duplicate recall number'):
        update.load_history(archive)
    assert before == archive.read_bytes()


def test_failed_archive_write_leaves_original_intact(tmp_path):
    archive = tmp_path / 'archive.csv'
    update.write_history(archive, {'R1': {'recall_number': 'R1'}})
    before = archive.read_bytes()
    with pytest.raises(ValueError):
        update.write_history(archive, {'R2': {'recall_number': 'R2', 'unknown': 'bad'}})
    assert before == archive.read_bytes() and list(tmp_path.iterdir()) == [archive]


@pytest.mark.parametrize('invalid_id', [' R1', 'R1 ', '   ', ''])
def test_bad_archived_id_stops_before_fetch_or_publication(tmp_path, monkeypatch, invalid_id):
    from unittest.mock import Mock

    archive = tmp_path / 'recalls_history.csv'
    update.write_history(archive, {'fixture': {'recall_number': invalid_id}})
    before = archive.read_bytes()
    reports = tmp_path / 'reports'
    reports.mkdir()
    report = reports / 'daily_report.md'
    report.write_text('prior report')
    fetch = Mock()
    monkeypatch.setattr(update, 'DATA', tmp_path)
    monkeypatch.setattr(update, 'REPORTS', reports)
    monkeypatch.setattr(update.api, 'fetch_meta', fetch)
    with pytest.raises(ValueError, match='Invalid recall archive row'):
        update.main()
    fetch.assert_not_called()
    assert archive.read_bytes() == before and report.read_text() == 'prior report'


@pytest.mark.parametrize('invalid', ['2026-12-9', '20261209', '2026-343', '2026-02-30', None, 20261209])
def test_metadata_date_must_be_an_exact_calendar_date(invalid):
    assert update.parse_metadata_date('2026-12-09').isoformat() == '2026-12-09'
    with pytest.raises(ValueError):
        update.parse_metadata_date(invalid)


def _row(number, report_date, status, endpoint="drug"):
    return {"recall_number": number, "report_date": report_date, "status": status, "classification": "Class II",
            "source_endpoint": endpoint}


def test_recheck_older_updates_only_old_ongoing_records_and_logs_changes(monkeypatch):
    import datetime as dt

    history = {r["recall_number"]: r for r in [
        _row("D-1", "20261001", "Ongoing"), _row("D-2", "20261001", "Ongoing"), _row("D-3", "20261001", "Terminated"),
        _row("D-4", "20261201", "Ongoing"), _row("F-1", "20261001", "Ongoing", "food")]}
    asked = {}

    def fake(product, numbers):
        asked[product] = numbers
        if product == "food":
            raise update.api.OpenFDAError("boom")
        return [{"recall_number": "D-1", "status": "Terminated", "classification": ""}]

    monkeypatch.setattr(update.api, "fetch_by_numbers", fake)
    counts, changes = update.recheck_older(history, dt.date(2026, 11, 27), dt.date(2026, 12, 27))
    assert asked == {"drug": ["D-1", "D-2"], "food": ["F-1"]}
    assert counts == {"asked": 3, "returned": 1, "changed": 1, "failed": 1}
    assert changes == [{"seen_on": "2026-12-27", "recall_number": "D-1", "field": "status",
                        "old": "Ongoing", "new": "Terminated"}]
    assert history["D-1"]["classification"] == "Class II"       # a blank never erases
    assert history["D-2"]["status"] == history["F-1"]["status"] == "Ongoing"
