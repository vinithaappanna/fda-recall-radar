#!/usr/bin/env python3
"""Daily update: pull the last 30 days of FDA enforcement reports, archive new
recalls, and regenerate the report. Safe to re-run: archiving dedupes on
recall_number."""
from __future__ import annotations

import csv
import datetime as dt
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from recallradar import analyze, api, cli, report

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
REPORTS = ROOT / "reports"
WINDOW_DAYS = 30

FIELDNAMES = ["recall_number", "report_date", "recall_initiation_date",
              "classification", "product_type", "recalling_firm",
              "reason_for_recall", "status", "source_endpoint"]


def load_history(path: Path) -> dict:
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh, strict=True)
        if reader.fieldnames != FIELDNAMES:
            raise ValueError("Recall archive header does not match the expected columns")
        rows = {}
        for row in reader:
            key = row["recall_number"]
            if None in row or None in row.values() or not key.strip() or key != key.strip():
                raise ValueError(f"Invalid recall archive row ending at line {reader.line_num}")
            if key in rows:
                raise ValueError(f"Duplicate recall number in archive at line {reader.line_num}")
            rows[key] = row
        return rows


def write_history(path: Path, history: dict) -> None:
    temp = None
    try:
        with NamedTemporaryFile(mode="w", newline="", encoding="utf-8", delete=False,
                                dir=path.parent, prefix=f".{path.name}-") as fh:
            temp = Path(fh.name)
            writer = csv.DictWriter(fh, fieldnames=FIELDNAMES)
            writer.writeheader()
            writer.writerows(history.values())
        temp.replace(path)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def write_follow_up(path: Path, rows: list[dict]) -> None:
    """Rewrite the Class I follow-up list; with no rows, keep just the header."""
    fields = ["recall_number", "report_date", "recall_initiation_date", "status", "product_type",
              "recalling_firm", "match", "reason_for_recall"]
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def parse_metadata_date(raw) -> dt.date:
    """Require an exact ISO calendar date before using it as a cutoff."""
    if not isinstance(raw, str):
        raise ValueError("openFDA metadata date must be text")
    day = dt.date.fromisoformat(raw)
    if day.isoformat() != raw:
        raise ValueError("openFDA metadata date must be YYYY-MM-DD")
    return day


def recheck_older(history: dict, window_start: dt.date, seen_on: dt.date) -> tuple[dict, list[dict]]:
    """Refetch archived recalls reported before the window that are still marked
    Ongoing, so their status does not freeze once they age out. Returns counts
    and the logged field changes. A failed endpoint is counted and skipped; it
    never erases or blanks an archived value."""
    cutoff = api.fda_date(window_start)
    older: dict[str, list[str]] = {}
    for key, row in history.items():
        if row["status"] == "Ongoing" and row["report_date"] < cutoff and row["source_endpoint"] in api.ENDPOINTS:
            older.setdefault(row["source_endpoint"], []).append(key)
    counts = {"asked": sum(map(len, older.values())), "returned": 0, "changed": 0, "failed": 0}
    changes: list[dict] = []
    for product, numbers in sorted(older.items()):
        try:
            fresh = api.fetch_by_numbers(product, sorted(numbers))
        except api.OpenFDAError as exc:
            print(f"warning: could not recheck older {product} recalls: {exc}")
            counts["failed"] += len(numbers)
            continue
        by_number = {rec["recall_number"]: rec for rec in fresh}
        counts["returned"] += len(by_number)
        for key, rec in by_number.items():
            found = analyze.refresh_fields(history[key], rec, ["status", "classification"])
            counts["changed"] += bool(found)
            changes += [{"seen_on": seen_on.isoformat(), "recall_number": key, **ch} for ch in found]
    return counts, changes


def main() -> None:
    end = dt.date.today()
    start = end - dt.timedelta(days=WINDOW_DAYS)

    history_path = DATA / "recalls_history.csv"
    history = load_history(history_path)

    # Freshness is per endpoint: drug, food and device publish on their own
    # schedules, so track each one's last_updated instead of implying one
    # universal date. Shade only when every metadata date is usable.
    endpoint_updated: dict[str, dt.date] = {}
    for product in api.ENDPOINTS:
        try:
            meta = api.fetch_meta(product)
            raw_updated = meta.get("last_updated")
            if raw_updated:
                endpoint_updated[product] = parse_metadata_date(raw_updated)
        except (api.OpenFDAError, ValueError, TypeError) as exc:
            print(f"warning: could not read openFDA meta for {product}: {exc}")
    data_through = (min(endpoint_updated.values())
                    if len(endpoint_updated) == len(api.ENDPOINTS) and max(endpoint_updated.values()) <= end
                    else None)

    records: list[dict] = []
    for product in api.ENDPOINTS:
        for rec in api.fetch_enforcement(product, start, end):
            rec = dict(rec)
            rec["source_endpoint"] = product
            if analyze.unnumbered(rec.get("recall_number")):
                rec["recall_number"] = ""      # counted in the window, never archived under a shared key
            records.append(rec)
    records = analyze.dedupe_by_recall_number(records)
    print(f"fetched {len(records)} recall records after ID deduplication for {start}..{end}")

    DATA.mkdir(exist_ok=True)
    REPORTS.mkdir(exist_ok=True)

    new = 0
    enriched = 0
    status_changes: list[dict] = []
    for rec in records:
        key = rec.get("recall_number")
        if not key:
            continue
        if key not in history:
            history[key] = {name: rec.get(name, "") for name in FIELDNAMES}
            new += 1
        else:
            if analyze.backfill_initiation_date(history[key], rec):
                enriched += 1
            for ch in analyze.refresh_fields(history[key], rec, ["status", "classification"]):
                status_changes.append({"seen_on": end.isoformat(), "recall_number": key, **ch})
    # Records older than the window are never in `records`; ask for them by number.
    rechecked, older_changes = recheck_older(history, start, end)
    status_changes += older_changes
    print(f"rechecked {rechecked['asked']} older Ongoing records: {rechecked['returned']} returned, "
          f"{rechecked['changed']} changed, {rechecked['failed']} not checked after an error")
    if enriched:
        print(f"backfilled recall_initiation_date on {enriched} archived recall records")
    if new or enriched or status_changes or not history_path.exists():
        write_history(history_path, history)
    if status_changes:
        log_path = DATA / "field_changes.csv"
        fresh_log = not log_path.exists()
        with log_path.open("a", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=["seen_on", "recall_number", "field", "old", "new"])
            if fresh_log:
                w.writeheader()
            w.writerows(status_changes)
        print(f"updated {len(status_changes)} archived fields that FDA changed (status or classification); logged in data/field_changes.csv")
    unkeyed = sum(1 for rec in records if not rec.get("recall_number"))
    if unkeyed:
        print(f"note: {unkeyed} recall records have no recall_number: reported, not archived")
    print(f"archived {new} new recall records; history now holds {len(history)}")

    # Firm groupings use one spelling per firm; the archive keeps FDA's text.
    reference = list(history.values()) + [r for r in records if not r.get("recall_number")]
    records, renamed = analyze.canonicalize_firm_names(records, reference)
    archived_view, _ = analyze.canonicalize_firm_names(list(history.values()), reference)

    change_log = cli.load_archive(DATA / "field_changes.csv")
    changes = cli.summarize_changes(change_log, list(history.values())) if change_log else None

    summary = analyze.summarize(records)
    spotlight = analyze.most_severe(records)
    lag = analyze.lag_summary(records)
    (REPORTS / "daily_report.md").write_text(
        report.render_markdown(summary, spotlight, start, end, data_through,
                               endpoint_updated=endpoint_updated, expected_endpoints=api.ENDPOINTS, lag=lag,
                               lag_by_class=analyze.lag_by_classification(records),
                               repeaters=analyze.repeat_recallers(records),
                               severity_by_product=analyze.severity_by_product(records),
                               statuses=analyze.status_breakdown(records),
                               unarchived=unkeyed,
                               unnumbered_records=[r for r in records if not r.get("recall_number")],
                               weekly=analyze.weekly_counts(records),
                               themes=analyze.reason_theme_counts(records),
                               themes_product=analyze.themes_by_product(records),
                               firms_by_product=analyze.top_firms_by_product(records),
                               open_ages=analyze.open_recall_age(records, end),
                               class_one_months=analyze.class_one_share_by_month(records),
                               month_themes=analyze.themes_by_month(records),
                               quality_notes=analyze.data_quality_notes(records),
                               archive_size=len(history),
                               concentration=analyze.firm_concentration(records),
                               oldest_open=analyze.oldest_open_recalls(records, end),
                               lag_by_product=analyze.lag_by_product_type(records),
                               slowest=analyze.slowest_reported(records),
                               lag_dist=analyze.lag_distribution(records),
                               firm_class_mix=analyze.class_mix_by_firm(records),
                               date_gaps=analyze.report_date_gaps(records),
                               lag_months=analyze.lag_by_report_month(records),
                               weekday_counts=analyze.report_weekday_counts(records),
                               slow_share=analyze.slow_reported_share_by_class(records),
                               theme_lag=analyze.lag_by_reason_theme(records),
                               events=analyze.multi_record_events(records),
                               archive_months=analyze.archive_by_report_month(list(history.values())),
                               ongoing_intervals=analyze.ongoing_share_with_interval(records),
                               theme_ongoing=analyze.ongoing_share_by_theme(list(history.values())),
                               overlap=analyze.theme_overlap(list(history.values())),
                               product_intervals=analyze.product_class_i_intervals(records),
                               class_i_conc=analyze.class_i_firm_concentration(records),
                               init_vs_rep=analyze.initiated_vs_reported_by_month(records),
                               open_by_type=analyze.open_age_by_product_type(records, end),
                               theme_intervals=analyze.theme_class_i_intervals(records),
                               recurrence=analyze.firm_month_recurrence(archived_view),
                               status_classes=analyze.status_by_classification(records),
                               firm_names_unified=renamed,
                               changes=changes,
                               rechecked=rechecked,
                               older_closure=analyze.older_closure_by_class(list(history.values()), start),
                               distribution=analyze.distribution_wording(records),
                               state=analyze.state_mentions(records),
                               date_change=analyze.latest_date_change(records),
                               class_one_open=analyze.class_one_open_notices(records, end)),
        encoding="utf-8",
    )
    write_follow_up(REPORTS / "class_i_reaching_nj.csv", analyze.state_reach_class_one(records))
    if report.plot_daily_counts(records, REPORTS / "recalls_last_30d.png",
                                start, end, data_through):
        print("wrote chart")
    if report.plot_classification_share(records, REPORTS / "recalls_by_class.png"):
        print("wrote class chart")
    if report.plot_lag_by_bucket(records, REPORTS / "lag_distribution.png"):
        print("wrote lag chart")
    if report.plot_open_age(analyze.open_age_buckets(records, end), REPORTS / "open_age.png"):
        print("wrote open age chart")
    if report.plot_top_firms(analyze.top_firms(records, n=10), REPORTS / "top_firms.png"):
        print("wrote firms chart")
    if report.plot_theme_counts(analyze.reason_theme_counts(records), REPORTS / "recall_themes.png"):
        print("wrote theme chart")
    print("wrote reports/daily_report.md")


if __name__ == "__main__":
    main()
