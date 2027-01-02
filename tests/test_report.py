"""Tests for report rendering: markdown freshness lines and chart semantics."""
import datetime as dt

import pytest

from recallradar import report

SUMMARY = {
    "total": 3,
    "days_with_recalls": 2,
    "by_classification": {"Class I": 1, "Class II": 2, "Class III": 0},
    "by_product_type": {"drug": 2, "food": 1},
    "top_firms": [("Acme Labs", 2), ("Beta Foods", 1)],
}
SPOTLIGHT = [
    {"recalling_firm": "Acme Labs", "classification": "Class I",
     "reason_for_recall": "undeclared allergen", "report_date": "20261101"},
]
START = dt.date(2026, 10, 17)
END = dt.date(2026, 11, 15)


def test_markdown_lists_per_endpoint_freshness():
    md = report.render_markdown(
        SUMMARY, SPOTLIGHT, START, END,
        data_through=dt.date(2026, 11, 4),
        endpoint_updated={"drug": dt.date(2026, 11, 4),
                          "food": dt.date(2026, 11, 2),
                          "device": dt.date(2026, 11, 4)},
    )
    assert "**3 recall records** across 2 report dates" in md
    assert "Multiple records can belong to the same recall event" in md
    assert "drug 2026-11-04" in md
    assert "food 2026-11-02" in md
    assert "device 2026-11-04" in md
    # per-endpoint line replaces the single blanket date
    assert "Earliest openFDA endpoint metadata date: 2026-11-04" not in md


def test_markdown_falls_back_to_single_date():
    md = report.render_markdown(SUMMARY, SPOTLIGHT, START, END,
                                data_through=dt.date(2026, 11, 4))
    assert "Earliest openFDA endpoint metadata date: 2026-11-04" in md


def test_markdown_omits_freshness_when_unknown():
    md = report.render_markdown(SUMMARY, SPOTLIGHT, START, END)
    assert "Earliest openFDA endpoint metadata date" not in md
    assert "last_updated" not in md


def test_chart_uses_record_grain_and_keeps_metadata_cutoff(tmp_path, monkeypatch):
    records = [
        {"report_date": "20261101", "classification": "Class II",
         "product_type": "drug", "recalling_firm": "Acme",
         "reason_for_recall": "x", "recall_number": "A-1"},
    ]
    out = tmp_path / "chart.png"
    captured = {}
    original = report.plt.subplots

    def capture(*args, **kwargs):
        fig, ax = original(*args, **kwargs)
        captured["axis"] = ax
        return fig, ax

    monkeypatch.setattr(report.plt, "subplots", capture)
    ok = report.plot_daily_counts(records, out, START, END,
                                  data_through=dt.date(2026, 11, 4))
    assert ok and out.exists() and out.stat().st_size > 0
    ax = captured["axis"]
    assert "FDA recall records by report date" in ax.get_title()
    assert ax.get_ylabel() == "Recall records (not distinct events)"
    assert [t.get_text() for t in ax.get_legend().get_texts()] == ["After earliest endpoint metadata date"]


def test_plot_without_freshness_still_renders(tmp_path):
    records = [
        {"report_date": "20261101", "classification": "Class II",
         "product_type": "drug", "recalling_firm": "Acme",
         "reason_for_recall": "x", "recall_number": "A-1"},
    ]
    out = tmp_path / "chart.png"
    assert report.plot_daily_counts(records, out, START, END) is True


def test_classification_share_chart(tmp_path):
    records = [
        {"classification": "Class I", "report_date": "20261101"},
        {"classification": "Class II", "report_date": "20261102"},
        {"classification": "Class II", "report_date": "20261103"},
    ]
    out = tmp_path / "class.png"
    assert report.plot_classification_share(records, out) is True
    assert out.exists() and out.stat().st_size > 0


def test_classification_share_empty_returns_false(tmp_path):
    assert report.plot_classification_share([], tmp_path / "x.png") is False


def test_theme_chart_renders_and_empty_is_false(tmp_path):
    from recallradar import report
    themes = [{"theme": "Sterility", "recalls": 5, "class_i": 1},
              {"theme": "Other", "recalls": 9, "class_i": 0}]
    assert report.plot_theme_counts(themes, tmp_path / "t.png") is True
    assert (tmp_path / "t.png").stat().st_size > 1000
    assert report.plot_theme_counts([], tmp_path / "x.png") is False
    assert not (tmp_path / "x.png").exists()


def test_stale_banner_threshold_and_content():
    import datetime as dt
    from recallradar import report
    today = dt.date(2026, 11, 20)
    fresh = {"drug": dt.date(2026, 11, 14), "food": dt.date(2026, 11, 20)}   # 6 and 0 days
    assert report.stale_banner(fresh, today) is None
    assert report.stale_banner(None, today) is None and report.stale_banner({}, today) is None
    edge = {"drug": dt.date(2026, 11, 13)}                                    # exactly 7: not stale
    assert report.stale_banner(edge, today) is None
    stale = {"drug": dt.date(2026, 11, 11), "device": dt.date(2026, 11, 12), "food": dt.date(2026, 11, 19)}
    msg = report.stale_banner(stale, today)
    assert "device 8 days" in msg and "drug 9 days" in msg and "food" not in msg


def test_report_shows_banner_only_when_stale():
    import datetime as dt
    from recallradar import analyze, report
    summary = analyze.summarize([{"report_date": "20261110", "classification": "Class I",
                                  "product_type": "Drugs", "recalling_firm": "X"}])
    now = dt.datetime(2026, 11, 20, 12, tzinfo=dt.timezone.utc)
    args = (summary, [], dt.date(2026, 10, 21), dt.date(2026, 11, 20))
    stale = report.render_markdown(*args, endpoint_updated={"drug": dt.date(2026, 11, 11)}, generated_at=now)
    fresh = report.render_markdown(*args, endpoint_updated={"drug": dt.date(2026, 11, 19)}, generated_at=now)
    assert "Stale upstream data" in stale and "Stale upstream data" not in fresh


def test_report_names_endpoints_without_freshness_metadata():
    md = report.render_markdown(SUMMARY, SPOTLIGHT, START, END,
                                endpoint_updated={"food": END},
                                expected_endpoints=("food", "drug", "device"),
                                generated_at=dt.datetime(2026, 11, 15, tzinfo=dt.timezone.utc))
    assert "food 2026-11-15" in md
    assert "Upstream freshness unknown" in md and "for device, drug" in md
    assert "Stale upstream data" not in md
    assert "Upstream freshness unknown" not in report.render_markdown(
        SUMMARY, SPOTLIGHT, START, END, endpoint_updated={"food": END}, expected_endpoints=("food",))


def test_unusable_dates_are_counted_but_excluded_from_date_series():
    from recallradar import analyze

    records = [{"report_date": v} for v in ("20261102", "2026112", "20261131", None, 20261103)]
    summary = analyze.summarize(records)
    assert summary["total"] == 5 and summary["days_with_recalls"] == 1
    assert analyze.recalls_by_day(records) == [(dt.date(2026, 11, 2), 1)]
    md = report.render_markdown(summary, analyze.most_severe(records), START, END)
    assert "4 record(s) have no usable report date" in md


def test_endpoint_counts_distinguish_source_from_product_and_show_zero():
    from recallradar import analyze

    rows = [{"source_endpoint": "device", "product_type": "Medical Devices", "report_date": "20261102"},
            {"source_endpoint": "device", "report_date": "20261101"},
            {"source_endpoint": "device", "report_date": "20261131"},
            {"source_endpoint": "device", "report_date": "20261102"}, {}]
    md = report.render_markdown(analyze.summarize(rows), [], START, END,
                                expected_endpoints=("drug", "device"))
    assert "| device | 4 | 2 | 2026-11-02 |" in md and "| drug | 0 | 0 | n/a |" in md
    assert "| Unknown | 1 | 0 | n/a |" in md and "not endpoint freshness" in md
    assert "not proof of no recall events" in md


def test_report_warns_when_endpoint_metadata_is_in_future():
    md = report.render_markdown(SUMMARY, SPOTLIGHT, START, END,
                                endpoint_updated={"drug": END + dt.timedelta(days=1), "food": END},
                                generated_at=dt.datetime.combine(END, dt.time(12), dt.timezone.utc))
    assert "metadata dates in the future for drug" in md


def test_latest_retrieved_record_does_not_represent_endpoint_freshness():
    latest = dt.date(2026, 11, 9)
    md = report.render_markdown(dict(SUMMARY, last_day=latest), SPOTLIGHT, START, END,
                                data_through=END)
    assert f'Latest report date with a retrieved record: {latest}' in md
    assert f'Earliest openFDA endpoint metadata date: {END}' in md
    assert 'not the completeness of the source' in md
    assert 'data published through' not in md


def test_outdated_metadata_shading_does_not_extend_requested_chart_window(tmp_path, monkeypatch):
    from matplotlib.axes import Axes

    spans = []
    original = Axes.axvspan

    def capture(self, left, right, **kwargs):
        spans.append((left, right))
        return original(self, left, right, **kwargs)

    monkeypatch.setattr(Axes, 'axvspan', capture)
    assert report.plot_daily_counts([], tmp_path / 'chart.png', START, END, START - dt.timedelta(days=90))
    (left, right), = spans
    assert (left + dt.timedelta(hours=12)).date() == START
    assert right.date() == END


def test_report_table_headers_and_alt_text_use_record_grain():
    md = report.render_markdown(SUMMARY, SPOTLIGHT, START, END, unarchived=2)
    assert "| Classification | Recall records |" in md
    assert "| Product type | Recall records |" in md
    assert "![Recall records per report date](recalls_last_30d.png)" in md
    assert "2 recall records with no recall_number" in md
    assert "Multiple records can belong to the same recall event" in md


def test_classification_chart_displays_all_records_including_unknown(tmp_path, monkeypatch):
    seen = {}
    real = report.plt.subplots

    def capture(*args, **kwargs):
        fig, ax = real(*args, **kwargs)
        seen["ax"] = ax
        return fig, ax

    monkeypatch.setattr(report.plt, "subplots", capture)
    records = [{"classification": "Class I"}, {}, {"classification": "Pending"}, {"classification": ""}]
    assert report.plot_classification_share(records, tmp_path / "chart.png")
    ax = seen["ax"]
    assert [x.get_text() for x in ax.get_yticklabels()] == ["Class I", "Other or unclassified"]
    assert [x.get_text() for x in ax.texts] == ["1 (25.0%)", "3 (75.0%)"]
    assert report.plot_classification_share([{}], tmp_path / "unknown.png")
    assert [x.get_text() for x in seen["ax"].texts] == ["1 (100.0%)"]


def test_severity_table_accounts_for_records_without_a_standard_classification():
    summary = {**SUMMARY, "total": 6,
               "by_classification": {"Class I": 1, "Class II": 2, "Pending": 1, "": 1, "Unknown": 1}}
    md = report.render_markdown(summary, SPOTLIGHT, START, END)
    severity = md.split("## By severity", 1)[1].split("## By product area", 1)[0]
    assert "| Class I | 1 |" in severity and "| Class II | 2 |" in severity
    assert "| Class III | 0 |" in severity and "| Other or unclassified | 3 |" in severity


def test_report_lists_logged_fda_changes_with_lower_bound_caveat():
    import datetime as dt
    from recallradar import analyze, cli, report

    log = [{"seen_on": "2026-12-04", "recall_number": "H-1", "field": "status", "old": "Completed", "new": "Terminated"},
           {"seen_on": "2026-12-22", "recall_number": "H-2", "field": "status", "old": "Ongoing", "new": "Completed"}]
    changes = cli.summarize_changes(log, [{"recall_number": "H-2", "product_type": "Food"}])
    args = (analyze.summarize([]), [], dt.date(2026, 11, 25), dt.date(2026, 12, 25))
    md = report.render_markdown(*args, changes=changes)
    assert "## Changes FDA made to archived records" in md
    assert "2 status or classification changes on 2 recall records" in md and "lower bound" in md
    assert "| 2026-12-22 | H-2 | Food | status | Ongoing | Completed |" in md
    assert md.index("| 2026-12-22 |") < md.index("| 2026-12-04 |")
    assert "Changes FDA made" not in report.render_markdown(*args)


def test_event_table_shows_class_share_of_records_and_of_groups():
    from recallradar import analyze, report

    def rec(cls, reason):
        return {"recalling_firm": "Acme", "reason_for_recall": reason, "report_date": "20261216", "classification": cls}

    events = analyze.multi_record_events([rec("Class I", "a")] * 3 + [rec("Class II", "b")])
    summary = {"total": 4, "days_with_recalls": 1, "by_classification": {}, "by_product_type": {}, "top_firms": []}
    md = report.render_markdown(summary, [], dt.date(2026, 12, 1), dt.date(2026, 12, 30), events=events)
    assert "| Class I | 3 | 75.0% | 1 | 50.0% |" in md and "| Class II | 1 | 25.0% | 1 | 50.0% |" in md


def test_lag_chart_stacks_classes_and_removes_a_stale_file(tmp_path, monkeypatch):
    def rec(cls, initiated):
        return {"classification": cls, "recall_initiation_date": initiated, "report_date": "20261201"}
    records = [rec("Class I", "20261121"), rec("Class II", "20261122"), rec("Not Yet Classified", "20261001"),
               rec("Class II", "")]
    seen = []
    monkeypatch.setattr(report.plt, "close", seen.append)
    out = tmp_path / "lag.png"
    assert report.plot_lag_by_bucket(records, out) and out.stat().st_size > 0
    ax = seen[0].axes[0]
    assert sum(p.get_height() for p in ax.patches) == 3
    assert [t.get_text() for t in ax.get_legend().get_texts()] == ["Class I", "Class II", "Other or unclassified"]
    assert [t.get_text() for t in ax.texts] == ["2", "0", "0", "1", "0"]
    assert not report.plot_lag_by_bucket([], out) and not out.exists()


def test_open_age_buckets_and_chart(tmp_path, monkeypatch):
    import datetime as dt

    from recallradar import analyze

    today = dt.date(2026, 12, 31)
    def rec(days, ptype="Food", status="Ongoing"):
        return {"status": status, "product_type": ptype,
                "recall_initiation_date": (today - dt.timedelta(days=days)).strftime("%Y%m%d")}
    data = analyze.open_age_buckets([rec(30), rec(31), rec(180, "Drugs"), rec(181, "Drugs"),
                                     rec(10, status="Terminated"), rec(-1), {"status": "Ongoing"}], today)
    assert data["groups"] == {"Food": [1, 1, 0, 0, 0], "Drugs": [0, 0, 0, 1, 1]} and data["skipped"] == 2
    seen = []
    monkeypatch.setattr(report.plt, "close", seen.append)
    out = tmp_path / "a.png"
    assert report.plot_open_age(data, out) and out.stat().st_size > 0
    assert [t.get_text() for t in seen[0].axes[0].texts] == ["1", "1", "0", "1", "1"]
    assert not report.plot_open_age({"groups": {}}, out) and not out.exists()


def test_unnumbered_records_are_listed():
    import datetime as dt

    from recallradar import analyze, report

    rec = {"recall_number": "", "recalling_firm": "A|B Co", "product_type": "Food", "classification": "Class II",
           "report_date": "20261230", "reason_for_recall": "x" * 200}
    day = dt.date(2026, 12, 31)
    text = report.render_markdown(analyze.summarize([rec]), analyze.most_severe([rec]), day, day,
                                  unarchived=1, unnumbered_records=[rec])
    assert "## Records without a recall number" in text
    assert f"| A/B Co | Food | Class II | 20261230 | {'x' * 90} |" in text
    assert "without a recall number" not in report.render_markdown(analyze.summarize([]), [], day, day)
