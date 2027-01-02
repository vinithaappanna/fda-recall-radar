"""Render a markdown report and a chart from analyzed recall records."""
from __future__ import annotations

import datetime as dt
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from .analyze import classification_counts, daily_series, lag_distribution, weekly_coverage

CLASS_ORDER = ["Class I", "Class II", "Class III"]


def _severity_buckets(counts: dict) -> dict[str, int]:
    buckets = {name: counts.get(name, 0) for name in CLASS_ORDER}
    other = sum(counts.values()) - sum(buckets.values())
    if other:
        buckets["Other or unclassified"] = other
    return buckets


def stale_banner(endpoint_updated: dict | None, today: dt.date, max_days: int = 7) -> str | None:
    """Warning line when any openFDA endpoint's metadata date is older than
    `max_days` days, so a quiet report is not mistaken for a quiet month.
    Returns None when every endpoint is fresh or nothing is known."""
    if not endpoint_updated:
        return None
    late = {ep: (today - d).days for ep, d in endpoint_updated.items() if (today - d).days > max_days}
    if not late:
        return None
    parts = ", ".join(f"{ep} {n} days" for ep, n in sorted(late.items()))
    return (f"> **Stale upstream data:** openFDA metadata dates are over {max_days} days old "
            f"({parts}). Recent report dates may be underrepresented.")


def render_markdown(summary: dict, spotlight: list[dict],
                    window_start: dt.date, window_end: dt.date,
                    data_through: dt.date | None = None,
                    generated_at: dt.datetime | None = None,
                    endpoint_updated: dict[str, dt.date] | None = None,
                    lag: dict | None = None,
                    lag_by_class: dict | None = None,
                    repeaters: list[dict] | None = None,
                    severity_by_product: dict | None = None,
                    statuses: list[tuple] | None = None,
                    unarchived: int = 0,
                    unnumbered_records: list[dict] | None = None,
                    weekly: list[dict] | None = None,
                    themes: list[dict] | None = None,
                    themes_product: dict | None = None,
                    firms_by_product: dict | None = None,
                    open_ages: list[dict] | None = None,
                    class_one_months: list[dict] | None = None,
                    month_themes: dict | None = None,
                    quality_notes: dict | None = None,
                    archive_size: int | None = None,
                    concentration: dict | None = None,
                    oldest_open: list[dict] | None = None,
                    class_one_open: dict | None = None,
                    changes: dict | None = None,
                    distribution: list[dict] | None = None,
                    state: dict | None = None,
                    date_change: dict | None = None,
                    lag_by_product: dict | None = None,
                    slowest: list[dict] | None = None,
                    lag_dist: list[dict] | None = None,
                    firm_class_mix: list[dict] | None = None,
                    date_gaps: dict | None = None,
                    lag_months: list[dict] | None = None,
                    archive_months: list[dict] | None = None,
                    weekday_counts: list[dict] | None = None,
                    events: dict | None = None,
                    slow_share: list[dict] | None = None,
                    theme_lag: list[dict] | None = None,
                    status_classes: list[dict] | None = None,
                    recurrence: dict | None = None,
                    theme_intervals: list[dict] | None = None,
                    open_by_type: list[dict] | None = None,
                    firm_names_unified: int = 0,
                    init_vs_rep: list[dict] | None = None,
                    class_i_conc: dict | None = None,
                    product_intervals: list[dict] | None = None,
                    ongoing_intervals: list[dict] | None = None,
                    rechecked: dict | None = None,
                    older_closure: list[dict] | None = None,
                    expected_endpoints: tuple[str, ...] = (),
                    theme_ongoing: list[dict] | None = None,
                    overlap: dict | None = None) -> str:
    generated_at = generated_at or dt.datetime.now(dt.timezone.utc)
    if endpoint_updated:
        parts = ", ".join(f"{ep} {d}" for ep, d in sorted(endpoint_updated.items()))
        freshness = f"openFDA last_updated by endpoint: {parts}. "
    elif data_through:
        freshness = f"Earliest openFDA endpoint metadata date: {data_through}. "
    else:
        freshness = ""
    lines = [
        "# FDA Recall Radar - daily report",
        "",
        f"Window: {window_start} to {window_end} (by report date). {freshness}"
        f"Generated {generated_at:%Y-%m-%d %H:%M} UTC.",
        "",
        f"**{summary['total']} recall records** across {summary['days_with_recalls']} report dates with records. "
        "Multiple records can belong to the same recall event.",
        "",
    ]
    if summary.get("last_day"):
        lines += [f"Latest report date with a retrieved record: {summary['last_day']}. "
                  "That date describes this sample, not the completeness of the source.", ""]
    if summary.get("undated_records"):
        lines += [f"{summary['undated_records']} record(s) have no usable report date and are excluded from counts by date.", ""]
    banner = stale_banner(endpoint_updated, generated_at.date())
    if banner:
        lines += [banner, ""]
    future = sorted(ep for ep, day in (endpoint_updated or {}).items() if day > generated_at.date())
    if future:
        lines += [f"> **Upstream freshness unknown:** metadata dates in the future for {', '.join(future)}.", ""]
    missing = sorted(set(expected_endpoints) - set(endpoint_updated or {}))
    if missing:
        lines += [f"> **Upstream freshness unknown:** no usable openFDA `last_updated` for "
                  f"{', '.join(missing)}. Do not interpret a quiet endpoint as no recalls.", ""]
    if expected_endpoints:
        endpoint_counts = summary.get("by_source_endpoint", {})
        latest = summary.get("latest_report_date_by_source_endpoint", {})
        date_counts = summary.get("report_date_count_by_source_endpoint", {})
        lines += ["## Retrieved records by source endpoint", "",
                  "Counts after record deduplication. A zero means no records in this sample for that endpoint, not proof of no recall events. "
                  "Latest retrieved dates describe the sample, not endpoint freshness.", "",
                  "| Source endpoint | Recall records | Distinct valid report dates | Latest retrieved report date |", "| --- | ---: | ---: | --- |"]
        for endpoint in sorted(set(expected_endpoints) | set(endpoint_counts)):
            lines.append(f"| {endpoint} | {endpoint_counts.get(endpoint, 0):,} | {date_counts.get(endpoint, 0):,} | {latest.get(endpoint, 'n/a')} |")
        lines.append("")
    lines += [
        "## By severity",
        "",
        "| Classification | Recall records |",
        "| --- | ---: |",
    ]
    for cls, count in _severity_buckets(summary["by_classification"]).items():
        lines.append(f"| {cls} | {count} |")
    lines += ["", "## By product area", "", "| Product type | Recall records |", "| --- | ---: |"]
    for ptype, count in sorted(summary["by_product_type"].items(), key=lambda kv: -kv[1]):
        lines.append(f"| {ptype} | {count} |")
    if lag and lag.get("count"):
        lines += [
            "", "## Reporting lag", "",
            f"Days from recall initiation to the enforcement report, over the "
            f"{lag['count']} recall records in the window with both dates: "
            f"median **{lag['median']}**, p90 {lag['p90']}, longest {lag['max']}.",
        ]
    if lag_by_class:
        lines += ["", "| Classification | Recall records | Median lag | p90 |",
                  "| --- | ---: | ---: | ---: |"]
        for cls in CLASS_ORDER:
            if cls in lag_by_class:
                row = lag_by_class[cls]
                lines.append(f"| {cls} | {row['count']} | {row['median']} | {row['p90']} |")
    if lag_dist and any(b["recalls"] for b in lag_dist):
        lines += ["", "Lag distribution (records with both dates):", "",
                  "![Lag by classification](lag_distribution.png)", "",
                  "| Lag | Recall records | Share |", "| --- | ---: | ---: |"]
        for b in lag_dist:
            lines.append(f"| {b['bucket']} | {b['recalls']} | {b['share']:.1%} |")
    if firm_class_mix:
        lines += ["", "Firms with the highest Class I share (3+ recall records in the window; small counts are noisy):", "",
                  "| Firm | Recall records | Class I | Class I share |", "| --- | ---: | ---: | ---: |"]
        for f in firm_class_mix:
            lines.append(f"| {f['firm']} | {f['recalls']} | {f['class_i']} | {f['class_i_share']:.1%} |")
    if date_gaps and date_gaps.get("report_dates", 0):
        total = date_gaps["dated_records"]
        peak = date_gaps["peak_records"]
        lines += ["", f"Report-date concentration: {total} dated records in the sample across "
                  f"{date_gaps['report_dates']} report dates. The busiest date, {date_gaps['peak_date']}, "
                  f"accounts for {peak}/{total} ({peak / total:.1%}). Records are not distinct recall events, "
                  "and this does not establish openFDA's publication schedule."]
    if date_gaps and date_gaps.get("longest"):
        if "days_without_retrieved_records_within_span" in date_gaps:
            lines += ["", f"{date_gaps['days_without_retrieved_records_within_span']} calendar days between the "
                      "first and last report dates have no retrieved records. This does not establish days without events."]
        lines += ["", f"Median gap between report dates: {date_gaps['median_gap_days']:g} days. Longest gaps:", "",
                  "| From | To | Days |", "| --- | --- | ---: |"]
        for g in date_gaps["longest"]:
            lines.append(f"| {g['from']} | {g['to']} | {g['days']} |")
    if lag_months:
        lines += ["", "Median lag by report month (months with 10+ usable lags; timing can reflect collection and posting):", "",
                  "| Report month | Records with usable lag | All dated records | Median lag (days) |", "| --- | ---: | ---: | ---: |"]
        for m in lag_months:
            lines.append(f"| {m['month']} | {m['recalls']} | {m['all_dated_records']} | {m['median_lag']:g} |")
    if status_classes:
        lines += ["", "Recall status by classification (current window; Ongoing means FDA has not yet "
                  "terminated the recall, not that products remain on shelves). Ongoing share uses all records, "
                  "including records with unknown status:", "",
                  "| Classification | Recall records | Ongoing | Unknown status | Ongoing share |", "| --- | ---: | ---: | ---: | ---: |"]
        for c in status_classes:
            lines.append(f"| {c['classification']} | {c['recalls']} | {c['ongoing']} | {c['unknown_status']} | {c['ongoing_share']:.1%} |")
    if ongoing_intervals:
        lines += ["", "Ongoing share by product type with 95% Wilson intervals (types under 10 recall records skipped; Ongoing means FDA has not "
                  "terminated the recall; recent records are more likely to be open, so this mixes status with recall age). The share includes unknown statuses in the denominator. "
                  "Intervals treat records as independent, but one event can contribute multiple records:", "",
                  "| Product type | Recall records | Ongoing | Unknown status | Share | 95% interval |", "| --- | ---: | ---: | ---: | ---: | --- |"]
        for r in ongoing_intervals:
            lines.append(f"| {r['product_type']} | {r['recalls']} | {r['ongoing']} | {r['unknown_status']} | {r['share']:.1%} | {r['low']:.1%} to {r['high']:.1%} |")
    if product_intervals:
        lines += ["", "Class I share by product type with 95% Wilson intervals (types under 10 recall records skipped). "
                  "The denominator includes all records, even if their class is unknown. The intervals assume independent "
                  "records; a single event can contribute more than one record. This is not a test of differences between product types:", "",
                  "| Product type | Recall records | Class I | Share | 95% interval |", "| --- | ---: | ---: | ---: | --- |"]
        for r in product_intervals:
            lines.append(f"| {r['product_type']} | {r['recalls']} | {r['class_i']} | {r['share']:.1%} | {r['low']:.1%} to {r['high']:.1%} |")
    if class_i_conc and class_i_conc["class_i"]:
        c = class_i_conc
        lines += ["", f"Class I concentration: {c['class_i']} Class I records from {c['firms']} firms; the top {len(c['top'])} firms "
                  f"hold {c['top_share']:.1%} (window only, exact firm names):", "",
                  "| Firm | Class I records |", "| --- | ---: |"]
        for f in c["top"]:
            lines.append(f"| {f['firm']} | {f['class_i']} |")
    if init_vs_rep:
        lines += ["", "Recall records by initiation month vs report month (window records with both dates; the latest initiation "
                  "months are incomplete because reports arrive late, and old initiations appear only once reported):", "",
                  "| Month | Initiated | Reported |", "| --- | ---: | ---: |"]
        for m in init_vs_rep[-8:]:
            lines.append(f"| {m['month']} | {m['initiated']} | {m['reported']} |")
    if open_by_type:
        lines += ["", "![Age of ongoing recall records](open_age.png)", "",
                  "Ongoing recall records by product type (age since initiation). Ongoing does not mean product is still on shelves. "
                  "Missing, invalid or future initiation dates do not enter the age figures.", "",
                  "| Product type | All ongoing records | Records with usable age | Median age (days) | Oldest (days) | Records over 90 days |",
                  "| --- | ---: | ---: | ---: | ---: | ---: |"]
        for r in open_by_type:
            values = ["n/a" if r[k] is None else f"{r[k]:g}" for k in ("median_age_days", "oldest_days", "long_open")]
            lines.append(f"| {r['product_type']} | {r['all_open_records']} | {r['open']} | " + " | ".join(values) + " |")
    if theme_intervals:
        lines += ["", "Class I share by reason theme with 95% Wilson intervals (themes under 10 recall records skipped; "
                  "themes come from a keyword heuristic, not an FDA taxonomy; heavily overlapping intervals are weak evidence of a real difference):", "",
                  "| Theme | Recall records | Class I | Share | 95% interval |", "| --- | ---: | ---: | ---: | --- |"]
        for r in theme_intervals:
            lines.append(f"| {r['theme']} | {r['recalls']} | {r['class_i']} | {r['share']:.1%} | {r['low']:.1%} to {r['high']:.1%} |")
    if recurrence and recurrence["top"]:
        lines += ["", f"Firms recurring across report months in the archive: {recurrence['repeat_firms']} of {recurrence['firms']} firms "
                  "appear in two or more report months (exact name match after trimming, archive period only, so a lower bound):", "",
                  "| Firm | Report months | Recall records |", "| --- | ---: | ---: |"]
        for r in recurrence["top"]:
            lines.append(f"| {r['firm']} | {r['months']} | {r['recalls']} |")
    if weekday_counts and any(w["recalls"] for w in weekday_counts):
        lines += ["", "## Report date by weekday", "",
                  "records in this limited sample appear to arrive in batches (not confirmed as openFDA practice), so a concentration on one weekday may describe publication or collection timing, "
                  "not when recalls happen. Current window only.", "",
                  "| Weekday | Recall records | Distinct report dates | Share of dated records |", "| --- | ---: | ---: | ---: |"]
        for w in weekday_counts:
            lines.append(f"| {w['weekday']} | {w['recalls']} | {w['distinct_dates']} | {w['share']:.1%} |")
    if events and events.get("events"):
        lines += ["", "## Recalls that look like one event", "",
                  f"Grouping on exact firm, reason text, report date and class (a heuristic, not an FDA event id): "
                  f"{events['multi_events']} of {events['events']} groups hold two or more recall numbers, "
                  f"covering {events['share_in_multi']:.1%} of recall records.", ""]
        if events.get("by_class"):
            all_records = sum(r["records"] for r in events["by_class"]) or 1
            all_groups = sum(r["groups"] for r in events["by_class"]) or 1
            lines += ["Records and groups by class (records without a firm or reason text are left out). The two "
                      "shares differ when one class comes in larger batches:", "",
                      "| Class | Recall records | Share of records | Groups | Share of groups |",
                      "| --- | ---: | ---: | ---: | ---: |"]
            lines += [f"| {r['classification']} | {r['records']} | {r['records'] / all_records:.1%} | {r['groups']} | "
                      f"{r['groups'] / all_groups:.1%} |" for r in events["by_class"]]
            lines.append("")
        if events["top"]:
            lines += ["| Firm | Class | Recall numbers | Reason (start) |", "| --- | --- | ---: | --- |"]
            for e in events["top"]:
                lines.append(f"| {e['firm']} | {e['classification']} | {e['recalls']} | {e['reason']} |")
    if archive_months:
        lines += ["", "Archive coverage by report month (whole archive; early months are partial because "
                  "the archive only holds records fetched since this project started):", "",
                  "| Report month | Archived | Class I | Class I share |", "| --- | ---: | ---: | ---: |"]
        for m in archive_months:
            lines.append(f"| {m['month']} | {m['recalls']} | {m['class_i']} | {m['class_i_share']:.1%} |")
    if lag_by_product:
        lines += ["", "Lag by product type (days, slowest first):", "",
                  "| Product type | Recall records | Median lag | p90 |",
                  "| --- | ---: | ---: | ---: |"]
        for ptype, row in sorted(lag_by_product.items(), key=lambda kv: (-kv[1]["median"], kv[0])):
            lines.append(f"| {ptype} | {row['count']} | {row['median']:g} | {row['p90']} |")
    if theme_lag:
        lines += ["", "Reporting lag by reason theme (days, slowest median first; themes come from a keyword heuristic, "
                  "not an FDA taxonomy, and long lags can reflect date errors):", "",
                  "| Theme | Recalls with lag | Median lag | p90 |", "| --- | ---: | ---: | ---: |"]
        for r in theme_lag:
            lines.append(f"| {r['theme']} | {r['recalls']} | {r['median']:g} | {r['p90']} |")
    if slow_share:
        lines += ["", f"Recalls reported more than {slow_share[0]['slow_days']} days after initiation, by class "
                  "(the cut-off is illustrative, not an FDA standard; long lags can also reflect date errors):", "",
                  "| Class | Recalls with lag | Slow | Share |", "| --- | ---: | ---: | ---: |"]
        for r in slow_share:
            lines.append(f"| {r['classification']} | {r['recalls']} | {r['slow']} | {r['share']:.1%} |")
    if slowest:
        lines += ["", "Slowest to reach the enforcement report (dates as published by openFDA; very long lags may be old recalls newly classified or source date errors):", "",
                  "| Recall number | Firm | Class | Lag (days) |", "| --- | --- | --- | ---: |"]
        for o in slowest:
            lines.append(f"| {o['recall_number']} | {o['firm']} | {o['classification']} | {o['lag_days']} |")
    lines += ["", "## Top recalling firms", ""]
    for firm, count in summary["top_firms"]:
        lines.append(f"- {firm} ({count})")
    if severity_by_product:
        lines += ["", "## Severity by product area", "",
                  "Class I share uses all retrieved records in that product type, including other or unclassified records.", "",
                  "| Product type | Class I | Class II | Class III | Other or unclassified | All records | Class I share |",
                  "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
        for ptype, c in sorted(severity_by_product.items()):
            total = sum(c.values())
            share = f"{c['Class I'] / total:.0%}" if total else "-"
            lines.append(f"| {ptype} | {c['Class I']} | {c['Class II']} | {c['Class III']} | "
                         f"{c.get('Other or unclassified', 0)} | {total} | {share} |")
    if weekly:
        lines += ["", "## Recall records by week", "",
                  "A week with a note is not comparable with a full week. No note does not prove a week is complete.", "",
                  "| Week of | Recall records | Class I | Coverage note |",
                  "| --- | ---: | ---: | --- |"]
        for w in weekly_coverage(weekly, window_start, window_end, data_through):
            lines.append(f"| {w['week_start']} | {w['recalls']} | {w['class_i']} | {w['coverage_note']} |")
    if themes:
        lines += ["", "## Recall reason themes", "",
                  "Keyword grouping of the free-text reason (illustrative heuristic, not an FDA taxonomy).", "",
                  "![Recalls by reason theme](recall_themes.png)", "",
                  "| Theme | Recall records | Class I |", "| --- | ---: | ---: |"]
        for t in themes:
            lines.append(f"| {t['theme']} | {t['recalls']} | {t['class_i']} |")
        total = sum(t["recalls"] for t in themes)
        other = next((t for t in themes if t["theme"] == "Other"), None)
        if other and total:
            lines += ["", f"No keyword matched {other['recalls']} of {total} records ({other['recalls'] / total:.0%}), "
                      f"including {other['class_i']} Class I. They are counted as Other, so a named theme's count "
                      "can be too low."]
    if themes_product:
        lines += ["", "## Top reason theme by product area", "",
                  "| Product area | Recall records | Top theme | Share of area |", "| --- | ---: | --- | ---: |"]
        for ptype in sorted(themes_product):
            counts = themes_product[ptype]
            total = sum(counts.values())
            top, n = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[0]
            lines.append(f"| {ptype} | {total} | {top} | {n / total:.0%} |")
    if firms_by_product:
        lines += ["", "## Top recalling firms by product area", "",
                  "| Product area | Firm | Recall records | Class I |", "| --- | --- | ---: | ---: |"]
        for area in sorted(firms_by_product):
            for firm, n, c1 in firms_by_product[area]:
                lines.append(f"| {area} | {firm} | {n} | {c1} |")
    if statuses:
        lines += ["", "## Recall status", "", "| Status | Recall records | Share |", "| --- | ---: | ---: |"]
        for st, n, share in statuses:
            lines.append(f"| {st} | {n} | {share:.0%} |")
    if open_ages:
        lines += ["", "## Age of ongoing recall records", "",
                  "Days since initiation for records marked Ongoing. Missing, invalid or future initiation dates "
                  "do not enter the age figures.", "",
                  "| Class | All ongoing records | Records with usable age | Median age (days) | Oldest (days) | Records over 90 days |",
                  "| --- | ---: | ---: | ---: | ---: | ---: |"]
        for o in open_ages:
            values = ["n/a" if o[k] is None else f"{o[k]:g}" for k in ("median_age_days", "oldest_days", "long_open")]
            lines.append(f"| {o['classification']} | {o['all_open_records']} | {o['open']} | " + " | ".join(values) + " |")
    if month_themes and month_themes.get("months"):
        cols = month_themes["themes"]
        lines += ["", "## Reason themes by month", "",
                  "Top reason themes overall (keyword heuristic, not an FDA taxonomy), by report month.", "",
                  "| Month | " + " | ".join(cols) + " |", "| --- | " + " | ".join("---:" for _ in cols) + " |"]
        for m in month_themes["months"]:
            lines.append(f"| {m['month']} | " + " | ".join(str(m['counts'][c]) for c in cols) + " |")
    if class_one_months:
        lines += ["", "## Class I share by month", "",
                  "Share of recall records classed as Class I (most serious) by report month. "
                  "Recent months can be partial because records in this limited sample appear to arrive in batches (not confirmed as openFDA practice).", "",
                  "| Month | Recall records | Class I | Share |", "| --- | ---: | ---: | ---: |"]
        for m in class_one_months:
            lines.append(f"| {m['month']} | {m['recalls']} | {m['class_i']} | {m['share']:.0%} |")
    if concentration and concentration.get("recalls"):
        lines += ["", "![Top recalling firms](top_firms.png)"]
        c = concentration
        lines += ["", "## Firm concentration", "",
                  f"{c['firms']} distinct firms have {c['recalls']} recall records in the window. "
                  f"The top {c['top']} firms account for {c['top_share']:.0%} of recall records and "
                  f"{c['top_class_i_share']:.0%} of Class I records.", ""]
        lines += [f"- {f}: {n}" for f, n in c["top_firms"]]
    if oldest_open:
        lines += ["", "## Oldest ongoing recall records", "",
                  "Longest-open records marked Ongoing, by days since initiation.", "",
                  "| Recall number | Firm | Class | Initiated | Age (days) |", "| --- | --- | --- | --- | ---: |"]
        for o in oldest_open:
            lines.append(f"| {o['recall_number']} | {o['firm']} | {o['classification']} | "
                         f"{o['initiation_date']} | {o['age_days']} |")
    if class_one_open and class_one_open["rows"]:
        c = class_one_open
        lines += ["", "## Ongoing Class I notices, longest open first", "",
                  f"{c['records']} ongoing Class I records in {c['groups']} groups (same firm, reason text, report date and "
                  f"product type; not an FDA event id). Showing {len(c['rows'])}. Window records only. Ongoing does not mean "
                  "product is still on shelves. Not medical advice.", "",
                  "| Firm | Product type | Records | Days since initiation | Reason (start) |",
                  "| --- | --- | ---: | ---: | --- |"]
        for r in c["rows"]:
            age = "n/a" if r["age_days"] is None else r["age_days"]
            clean = lambda v: str(v).replace("|", "/")
            lines.append(f"| {clean(r['firm'])} | {r['product_type']} | {r['records']} | {age} | {clean(r['reason'])} |")
    if firm_names_unified:
        lines += ["", f"_Firm names: {firm_names_unified} recall records in this window used a spelling that differs only in "
                  "case, commas, periods or spacing from the most common one, and are grouped under that one. "
                  "Different legal suffixes or subsidiaries are not merged; the archive keeps FDA's original text._"]
    if quality_notes and quality_notes.get("records"):
        q = quality_notes
        lines += ["", "## Source data notes", "",
                  f"Scope: the {q['records']} recall records with a report date in the rolling window "
                  f"{window_start} to {window_end}, not the whole archive"
                  + (f" ({archive_size} records keyed by recall_number; the archive keeps records after they leave the window)"
                     if archive_size is not None else "")
                  + (f"; {unarchived} of the window records have no recall_number and are not in the archive"
                     if unarchived else "")
                  + f". Of the {q['records']}: {q['missing_initiation']} lack an initiation date, "
                  f"{q['bad_dates']} have an unparseable date, {q['report_before_initiation']} are reported "
                  f"before their initiation date, {q['missing_classification']} lack a classification. "
                  "Reporting lag requires both dates and a report date on or after initiation. "
                  "Open-record age requires Ongoing status and an initiation date no later than the window end. "
                  "Missing classification alone does not exclude a record from either calculation."]
    if unarchived:
        lines += ["", f"_Window total includes {unarchived} recall records with no recall_number; "
                      "they are reported here but cannot be keyed into the archive._"]
    if unnumbered_records:
        cell = lambda v: str(v or "").replace("|", "/").replace("\n", " ")[:90]
        lines += ["", "## Records without a recall number", "",
                  "Not in the archive, so lookups and change tracking do not cover them.", "",
                  "| Firm | Product type | Classification | Report date | Reason (cut to 90 characters) |",
                  "| --- | --- | --- | --- | --- |"]
        lines += [f"| {cell(r.get('recalling_firm'))} | {cell(r.get('product_type'))} | {cell(r.get('classification'))} | "
                  f"{cell(r.get('report_date'))} | {cell(r.get('reason_for_recall'))} |" for r in unnumbered_records]
    if repeaters:
        lines += ["", "## Repeat recallers", "",
                  "Named firms with 3+ recall records in the window. Records without a firm name are excluded. "
                  "Record counts are a review screen, not a finding about a firm.", "",
                  "| Firm | Recall records | Class I |", "| --- | ---: | ---: |"]
        for r in repeaters:
            lines.append(f"| {r['firm']} | {r['recalls']} | {r['class_i']} |")
    if changes and changes.get("changes_logged"):
        lines += ["", "## Changes FDA made to archived records", "",
                  f"{changes['changes_logged']} status or classification changes on {changes['recalls_changed']} recall records, "
                  "all changes logged since tracking began. A lower bound: older records are rechecked only while marked "
                  "Ongoing, and only since that check was added. Seen on is the run that noticed the change, not the date FDA made it.", "",
                  "| Field | From | To | Changes |", "| --- | --- | --- | ---: |"]
        for t in changes["transitions"]:
            lines.append(f"| {t['field']} | {t['old'] or '(blank)'} | {t['new'] or '(blank)'} | {t['count']} |")
        closures = changes.get("closures")
        if closures and closures["records"]:
            lines += ["", f"Records seen moving from Ongoing to Completed or Terminated: {closures['records']}, from "
                      f"{closures['firms']} firm name(s) in the archive. When a few firms hold most of them, the count "
                      "reflects batches of related records more than separate closures. Firm names are as FDA wrote them.",
                      "", "| Firm | Records seen closing |", "| --- | ---: |"]
            lines += [f"| {r['firm'].replace('|', '/')} | {r['records']} |" for r in closures["top"]]
        lines += ["", "Most recently noticed (up to 5):", "",
                  "| Seen on | Recall number | Product type | Field | From | To |", "| --- | --- | --- | --- | --- | --- |"]
        for d in changes["detail"][:5]:
            lines.append(f"| {d['seen_on']} | {d['recall_number']} | {d['product_type']} | {d['field']} | "
                         f"{d['old'] or '(blank)'} | {d['new'] or '(blank)'} |")
    if rechecked and rechecked["asked"]:
        line = (f"This run asked openFDA again about {rechecked['asked']} archived records reported before the window "
                f"and still marked Ongoing: {rechecked['returned']} were returned and {rechecked['changed']} had a new "
                "status or classification.")
        missing = rechecked["asked"] - rechecked["returned"] - rechecked["failed"]
        if missing:
            line += f" {missing} were not returned and keep their last seen values."
        if rechecked["failed"]:
            line += f" {rechecked['failed']} were not checked because a request failed."
        lines += ["", "## Older open records rechecked", "", line + " No change can also mean openFDA has not "
                  "published an update yet; the endpoint dates are at the top."]
    if overlap and overlap["multi"]:
        lines += ["", "## Reasons that fit more than one theme", "",
                  f"In the whole archive, {overlap['multi']} of {overlap['matched']} records with a theme "
                  f"({overlap['multi'] / overlap['matched']:.0%}) also match another theme's keywords. The first theme "
                  "in the list wins, so theme counts depend on that order. Most common pairs (a record can be in "
                  "several):", "",
                  "| Counted as | Also matches | Records |", "| --- | --- | ---: |"]
        lines += [f"| {r['chosen']} | {r['also']} | {r['records']} |" for r in overlap["pairs"]]
    if theme_ongoing:
        lines += ["", "## Ongoing share by reason theme", "",
                  "All archived records, grouped by a keyword theme of the recall reason, using the last status seen. "
                  "The largest-firm column shows how much of a theme comes from one firm name; where it is high, the "
                  "share mostly reflects that firm. openFDA status updates can lag, so a share near 100% does not show that none have "
                  "closed. Newer records have had less time to close, records are not recall "
                  "events, and the intervals are narrower than they should be.", "",
                  "| Reason theme | Records | Ongoing | Share (95% interval) | Largest firm's share of records |",
                  "| --- | ---: | ---: | ---: | ---: |"]
        lines += [f"| {r['theme']} | {r['records']} | {r['ongoing']} | {r['share']:.0%} ({r['low']:.0%} to "
                  f"{r['high']:.0%}) | {r['largest_firm_share']:.0%} |" for r in theme_ongoing]
    if older_closure:
        lines += ["", "## Older records no longer marked Ongoing", "",
                  "Archived records reported before the window, by classification, using the last status seen "
                  "(Completed or Terminated count as no longer Ongoing). Records are not recall events and many can "
                  "close together, so the intervals are narrower than they should be. This is not a time-to-close "
                  "measure, and openFDA can lag.", "",
                  "| Classification | Records | No longer Ongoing | Share (95% interval) |", "| --- | ---: | ---: | ---: |"]
        lines += [f"| {r['classification']} | {r['records']} | {r['closed']} | {r['share']:.0%} "
                  f"({r['low']:.0%} to {r['high']:.0%}) |" for r in older_closure]
    if date_change:
        d = date_change
        lines += ["", "## Latest report date against the one before", "",
                  f"Recall records dated {d['latest']} and {d['previous']}. One week can differ a lot from the next, "
                  "and records are not recall events, so this is not a trend. The last column shows how many of the latest "
                  "date's records come from a single firm name, since one firm's batch can make most of a change.", "",
                  f"| Product type | Classification | {d['previous']} | {d['latest']} | Change | Most from one firm on {d['latest']} |",
                  "| --- | --- | ---: | ---: | ---: | ---: |"]
        for r in d["rows"]:
            lines.append(f"| {r['product_type']} | {r['classification']} | {r['previous']} | {r['latest']} | "
                         f"{r['latest'] - r['previous']:+} | {r.get('largest_firm_latest', 0)} |")
    if distribution:
        lines += ["", "## Distribution wording", "",
                  "Whether each record's distribution text says \"nationwide\". A text match only: other wording can "
                  "still list most states or describe online sales, so it does not mean distribution was limited. "
                  "Check the record itself before deciding a recall cannot reach an area.", "",
                  "| Classification | Recall records | Says nationwide | Other wording | Blank |",
                  "| --- | ---: | ---: | ---: | ---: |"]
        for d in distribution:
            lines.append(f"| {d['classification']} | {d['records']} | {d['nationwide']} | {d['other']} | {d['blank']} |")
    if state and state.get("rows"):
        name = state["name"]
        lines += ["", f"## Distribution text that names {name}", "",
                  f"A text match on each record's distribution wording. \"Names {name}\" counts records that list it "
                  "without saying \"nationwide\". \"Neither\" does not show a product stayed out of the state. Check "
                  "the FDA record before acting on it. Counts are records, not recall events.", "",
                  f"| Classification | Recall records | Says nationwide | Names {name} | Neither | Blank |",
                  "| --- | ---: | ---: | ---: | ---: | ---: |"]
        lines += [f"| {r['classification']} | {r['records']} | {r['nationwide']} | {r['named']} | {r['neither']} | "
                  f"{r['blank']} |" for r in state["rows"]]
        if found := state["class_one"]:
            shown = found[:10]
            lines += ["", f"Class I records that name {name} ({len(shown)} of {len(found)} shown, by firm):", "",
                      "| Recall number | Firm | Product type |", "| --- | --- | --- |"]
            lines += [f"| {r['recall_number']} | {r['firm'].replace('|', '/')} | {r['product_type']} |" for r in shown]
    lines += ["", "## Highest-severity recall records in the window", ""]
    for rec in spotlight:
        reason = (rec.get("reason_for_recall") or "no reason given")[:220]
        count = rec.get("same_text_records", 1)
        repeated = f" ({count} recall records with the same firm, date and reason text)" if count > 1 else ""
        lines.append(
            f"- **{rec.get('classification', '?')}** ({rec.get('report_date', '?')}): "
            f"{rec.get('recalling_firm', 'Unknown firm')} - {reason}{repeated}"
        )
    lines += [
        "",
        "![Recall records per report date](recalls_last_30d.png)",
        "",
        "![Recall records by severity class](recalls_by_class.png)",
        "",
        "Data: [openFDA](https://open.fda.gov/) enforcement reports. Not medical advice.",
        "",
    ]
    return "\n".join(lines)


def plot_daily_counts(records: list[dict], out_path,
                      window_start: dt.date, window_end: dt.date,
                      data_through: dt.date | None = None) -> bool:
    series = daily_series(records, window_start, window_end)
    if not series:
        return False
    days = [d for d, _ in series]
    counts = [c for _, c in series]
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.bar(days, counts, color="#2b8a3e")
    ax.set_title(f"FDA recall records by report date, {window_start} to {window_end}")
    ax.set_ylabel("Recall records (not distinct events)")
    ax.margins(x=0.01)
    if data_through and data_through < window_end:
        left = max(dt.datetime.combine(data_through, dt.time(12)),
                   dt.datetime.combine(window_start, dt.time.min) - dt.timedelta(hours=12))
        right = dt.datetime.combine(window_end, dt.time(12))
        ax.axvspan(left, right, color="grey", alpha=0.16,
                   label="After earliest endpoint metadata date")
        ax.legend(loc="upper left", fontsize=8)
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_classification_share(records: list[dict], out_path) -> bool:
    """Horizontal bar chart of recalls by severity class for the window."""
    counts = _severity_buckets(classification_counts(records))
    total = sum(counts.values())
    if not total:
        return False
    classes = [c for c, n in counts.items() if n]
    values = [counts[c] for c in classes]
    colors = {"Class I": "#c92a2a", "Class II": "#e8590c", "Class III": "#868e96",
              "Other or unclassified": "#adb5bd"}
    fig, ax = plt.subplots(figsize=(7.5, 3.2))
    bars = ax.barh(classes, values, color=[colors[c] for c in classes])
    for bar, val in zip(bars, values):
        ax.annotate(f"{val} ({val / total:.1%})",
                    xy=(bar.get_width(), bar.get_y() + bar.get_height() / 2),
                    xytext=(4, 0), textcoords="offset points",
                    va="center", fontsize=9)
    ax.set_title("Recall records by FDA severity class")
    ax.set_xlabel("Recall records")
    ax.margins(x=0.18)
    ax.invert_yaxis()  # Class I (most severe) on top
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_lag_by_bucket(records: list[dict], out_path) -> bool:
    """Stacked bars of recall records per initiation-to-report lag bucket,
    split by classification. Same date rules as lag_distribution. With no
    usable lag it removes a chart left by an earlier run."""
    colors = {"Class I": "#c92a2a", "Class II": "#f08c00", "Class III": "#adb5bd", "Other or unclassified": "#495057"}
    groups = {name: lag_distribution([r for r in records if (r.get("classification") if r.get("classification")
                                      in CLASS_ORDER else "Other or unclassified") == name]) for name in colors}
    labels = [b["bucket"] for b in lag_distribution([])]
    totals = [sum(groups[name][i]["recalls"] for name in groups) for i in range(len(labels))]
    if not sum(totals):
        Path(out_path).unlink(missing_ok=True)
        return False
    fig, ax = plt.subplots(figsize=(8, 4))
    base = [0] * len(labels)
    for name, color in colors.items():
        values = [b["recalls"] for b in groups[name]]
        if sum(values):
            ax.bar(labels, values, bottom=base, color=color, label=name)
            base = [x + y for x, y in zip(base, values)]
    for i, total in enumerate(totals):
        ax.annotate(str(total), xy=(i, total), xytext=(0, 3), textcoords="offset points", ha="center", fontsize=8)
    ax.set_title("Recall records by lag from initiation to enforcement report", fontsize=11)
    ax.set_xlabel("Days from recall initiation to report date (records with both dates, window only)")
    ax.set_ylabel("Recall records")
    ax.set_ylim(0, max(totals) * 1.12)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_open_age(data: dict, out_path) -> bool:
    """Stacked bars of Ongoing recall records per age bucket, split by product
    type. With nothing to draw it removes a chart left by an earlier run."""
    groups = (data or {}).get("groups") or {}
    if not groups:
        Path(out_path).unlink(missing_ok=True)
        return False
    labels = data["buckets"]
    fig, ax = plt.subplots(figsize=(8, 4.2))
    base = [0] * len(labels)
    for name, counts in sorted(groups.items(), key=lambda item: (-sum(item[1]), item[0])):
        ax.bar(labels, counts, bottom=base, label=name)
        base = [a + b for a, b in zip(base, counts)]
    for i, total in enumerate(base):
        ax.annotate(str(total), xy=(i, total), xytext=(0, 3), textcoords="offset points", ha="center", fontsize=8)
    ax.set_ylim(0, max(base) * 1.12)
    ax.set_title("Ongoing recall records by age since initiation (window records)", fontsize=11)
    ax.set_ylabel("Recall records")
    ax.set_xlabel("Ongoing = FDA has not terminated the recall, not that product is still on shelves", fontsize=8)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_theme_counts(themes: list[dict], out_path) -> bool:
    """Stacked horizontal bars per reason theme: Class I vs other classes.
    Themes come from a keyword heuristic (illustrative, not an FDA taxonomy)."""
    if not themes:
        return False
    ordered = sorted(themes, key=lambda t: (t["recalls"], t["theme"]))  # largest at top
    names = [t["theme"] for t in ordered]
    class_i = [t["class_i"] for t in ordered]
    other = [t["recalls"] - t["class_i"] for t in ordered]
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.barh(names, class_i, color="#c92a2a", label="Class I")
    ax.barh(names, other, left=class_i, color="#adb5bd", label="Other or unclassified")
    for i, t in enumerate(ordered):
        ax.annotate(str(t["recalls"]), xy=(t["recalls"], i), xytext=(4, 0),
                    textcoords="offset points", va="center", fontsize=8)
    ax.set_title("Recall records by reason theme (keyword heuristic, illustrative)", fontsize=11)
    ax.set_xlabel("Recall records in window")
    ax.margins(x=0.14)
    ax.legend(fontsize=8, loc="lower right")
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True


def plot_top_firms(firms: list[tuple[str, int]], out_path, n: int = 10) -> bool:
    """Horizontal bar chart of the firms with the most recall records in the
    window. Long names are truncated so the bars stay readable."""
    if not firms:
        return False
    top = firms[:n]
    labels = [f if len(f) <= 38 else f[:35] + "..." for f, _c in top][::-1]
    counts = [c for _f, c in top][::-1]
    fig, ax = plt.subplots(figsize=(9, max(3.5, 0.4 * len(top) + 1.5)))
    ax.barh(labels, counts, color="#2f9e44")
    for i, c in enumerate(counts):
        ax.text(c, i, f" {c}", va="center", fontsize=8)
    ax.set_xlabel("recall records in window")
    ax.set_title("Top recalling firms (window)")
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)
    return True
