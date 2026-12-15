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
