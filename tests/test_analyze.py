import datetime as dt

from recallradar import analyze


def test_parse_report_date():
    assert analyze.parse_report_date("20261115") == dt.date(2026, 11, 15)


def test_severity_rank_orders_classes():
    assert analyze.severity_rank("Class I") > analyze.severity_rank("Class II")
    assert analyze.severity_rank("Class II") > analyze.severity_rank("Class III")
    assert analyze.severity_rank("Class IV") == 0


def test_dedupe_by_recall_number(sample_records):
    out = analyze.dedupe_by_recall_number(sample_records)
    numbers = [r["recall_number"] for r in out]
    assert numbers.count("D-001-2027") == 1
    assert len(out) == len(sample_records) - 1


def test_classification_counts(sample_records):
    counts = analyze.classification_counts(sample_records)
    assert counts["Class I"] == 3  # includes the duplicate; dedupe is a separate step
    assert counts["Class III"] == 1


def test_product_type_counts(sample_records):
    counts = analyze.product_type_counts(sample_records)
    assert counts["Food"] == 3
    assert counts["Devices"] == 1


def test_top_firms_respects_n(sample_records):
    top = analyze.top_firms(sample_records, n=2)
    assert top[0] == ("Acme Pharma", 3)
    assert len(top) == 2


def test_recalls_by_day_skips_missing_dates(sample_records):
    by_day = dict(analyze.recalls_by_day(sample_records))
    assert by_day[dt.date(2026, 11, 10)] == 3
    assert by_day[dt.date(2026, 11, 12)] == 1
    assert sum(by_day.values()) == len(sample_records) - 1


def test_most_severe_prefers_class_one_then_newest(sample_records):
    spotlight = analyze.most_severe(sample_records, n=2)
    assert all(r["classification"] == "Class I" for r in spotlight)
    assert spotlight[0]["recall_number"] == "F-003-2027"  # Class I, 11/12 beats 11/10


def test_daily_series_fills_missing_days_with_zero(sample_records):
    series = dict(analyze.daily_series(sample_records, dt.date(2026, 11, 9), dt.date(2026, 11, 14)))
    assert len(series) == 6
    assert series[dt.date(2026, 11, 9)] == 0
    assert series[dt.date(2026, 11, 11)] == 0
    assert series[dt.date(2026, 11, 10)] == 3


def test_daily_series_empty_range():
    assert analyze.daily_series([], dt.date(2026, 11, 10), dt.date(2026, 11, 9)) == []


def test_summarize_empty():
    summary = analyze.summarize([])
    assert summary["total"] == 0
    assert summary["first_day"] is None
    assert summary["days_with_recalls"] == 0


def test_backfill_fills_only_blanks():
    from recallradar.analyze import backfill_fields
    archived = {"recall_number": "D-1", "recall_initiation_date": ""}
    fresh = {"recall_number": "D-1", "recall_initiation_date": "20261001"}
    assert backfill_fields(archived, fresh, ["recall_initiation_date"]) is True
    assert archived["recall_initiation_date"] == "20261001"
    # an existing value is never overwritten
    fresh["recall_initiation_date"] = "20261111"
    assert backfill_fields(archived, fresh, ["recall_initiation_date"]) is False
    assert archived["recall_initiation_date"] == "20261001"


def test_reporting_lag_skips_incomplete_and_inverted_records():
    from recallradar.analyze import reporting_lag_days
    records = [
        {"recall_initiation_date": "20261001", "report_date": "20261011"},  # 10
        {"recall_initiation_date": "", "report_date": "20261011"},          # missing
        {"recall_initiation_date": "20261011"},                             # missing report
        {"recall_initiation_date": "20261020", "report_date": "20261011"},  # inverted
        {"recall_initiation_date": "not-a-date", "report_date": "20261011"},
    ]
    assert reporting_lag_days(records) == [10]


def test_lag_summary_median_p90_max():
    from recallradar.analyze import lag_summary
    assert lag_summary([]) == {"count": 0, "median": None, "p90": None, "max": None}
    records = [{"recall_initiation_date": "20261001",
                "report_date": f"202610{day:02d}"} for day in range(2, 12)]
    out = lag_summary(records)
    assert out["count"] == 10
    assert out["median"] == 5.5  # lags 1..10
    assert out["max"] == 10
    assert 1 <= out["p90"] <= 10


def test_lag_by_classification_groups_and_skips_empty():
    from recallradar.analyze import lag_by_classification
    records = [
        {"classification": "Class I", "recall_initiation_date": "20261001", "report_date": "20261011"},
        {"classification": "Class I", "recall_initiation_date": "20261001", "report_date": "20261021"},
        {"classification": "Class II", "recall_initiation_date": "20261001", "report_date": "20261006"},
        {"classification": "Class III", "recall_initiation_date": "", "report_date": "20261006"},
    ]
    out = lag_by_classification(records)
    assert set(out) == {"Class I", "Class II"}  # Class III has no usable lag
    assert out["Class I"]["median"] == 15.0
    assert out["Class II"]["count"] == 1


def test_report_renders_lag_by_class_table():
    import datetime as dt
    from recallradar import report
    md = report.render_markdown(
        {"total": 1, "days_with_recalls": 1, "by_classification": {}, "by_product_type": {}, "top_firms": []},
        [], dt.date(2026, 10, 1), dt.date(2026, 10, 30),
        lag={"count": 2, "median": 5, "p90": 6, "max": 6},
        lag_by_class={"Class I": {"count": 2, "median": 5, "p90": 6, "max": 6}})
    assert "| Class I | 2 | 5 | 6 |" in md


def test_repeat_recallers_threshold_and_order():
    from recallradar.analyze import repeat_recallers
    recs = ([{"recalling_firm": "A", "classification": "Class I"}] * 2
            + [{"recalling_firm": "A", "classification": "Class II"}]
            + [{"recalling_firm": "B", "classification": "Class II"}] * 3
            + [{"recalling_firm": "C", "classification": "Class I"}] * 2)
    out = repeat_recallers(recs)
    assert [f["firm"] for f in out] == ["A", "B"]  # tie on 3 recalls: more Class I first
    assert out[0] == {"firm": "A", "recalls": 3, "class_i": 2}
    assert repeat_recallers(recs, min_recalls=2)[-1]["firm"] == "C"
    assert repeat_recallers([]) == []


def test_report_renders_repeat_recallers():
    import datetime as dt
    from recallradar import report
    md = report.render_markdown(
        {"total": 1, "days_with_recalls": 1, "by_classification": {}, "by_product_type": {}, "top_firms": []},
        [], dt.date(2026, 10, 1), dt.date(2026, 10, 30),
        repeaters=[{"firm": "Acme", "recalls": 4, "class_i": 1}])
    assert "## Repeat recallers" in md and "| Acme | 4 | 1 |" in md


def test_severity_by_product_crosstab():
    from recallradar.analyze import severity_by_product
    recs = [{"product_type": "Drugs", "classification": "Class I"},
            {"product_type": "Drugs", "classification": "Class II"},
            {"product_type": "Food", "classification": "Class III"},
            {"product_type": "Food", "classification": "Weird"}]
    out = severity_by_product(recs)
    assert out["Drugs"] == {"Class I": 1, "Class II": 1, "Class III": 0, "Other or unclassified": 0}
    assert out["Food"] == {"Class I": 0, "Class II": 0, "Class III": 1, "Other or unclassified": 1}
    assert sum(sum(row.values()) for row in out.values()) == len(recs)


def test_report_renders_severity_by_product():
    import datetime as dt
    from recallradar import report
    md = report.render_markdown(
        {"total": 1, "days_with_recalls": 1, "by_classification": {}, "by_product_type": {}, "top_firms": []},
        [], dt.date(2026, 10, 1), dt.date(2026, 10, 30),
        severity_by_product={"Drugs": {"Class I": 1, "Class II": 3, "Class III": 0, "Other or unclassified": 1}})
    assert "| Drugs | 1 | 3 | 0 | 1 | 5 | 20% |" in md


def test_status_breakdown_counts_shares_and_unknown():
    from recallradar.analyze import status_breakdown
    recs = [{"status": "Ongoing"}] * 3 + [{"status": "Terminated"}] + [{}]
    out = status_breakdown(recs)
    assert out[0] == ("Ongoing", 3, 0.6)
    assert {s for s, _, _ in out} == {"Ongoing", "Terminated", "Unknown"}
    assert status_breakdown([]) == []


def test_report_renders_status_table():
    import datetime as dt
    from recallradar import report
    md = report.render_markdown(
        {"total": 1, "days_with_recalls": 1, "by_classification": {}, "by_product_type": {}, "top_firms": []},
        [], dt.date(2026, 10, 1), dt.date(2026, 10, 30),
        statuses=[("Ongoing", 3, 0.75)])
    assert "| Ongoing | 3 | 75% |" in md


def test_report_notes_unarchived_recalls():
    import datetime as dt
    from recallradar import report
    args = ({"total": 5, "days_with_recalls": 1, "by_classification": {}, "by_product_type": {}, "top_firms": []},
            [], dt.date(2026, 10, 1), dt.date(2026, 10, 30))
    assert "2 recall records with no recall_number" in report.render_markdown(*args, unarchived=2)
    assert "no recall_number" not in report.render_markdown(*args)


def test_weekly_counts_groups_by_monday_and_skips_bad_dates():
    import datetime as dt
    from recallradar.analyze import weekly_counts
    recs = [
        {"report_date": "20261102", "classification": "Class I"},   # Monday
        {"report_date": "20261108", "classification": "Class II"},  # Sunday, same week
        {"report_date": "20261109", "classification": "Class I"},   # next Monday
        {"report_date": "", "classification": "Class I"},
        {"report_date": "bad"},
    ]
    out = weekly_counts(recs)
    assert [w["week_start"] for w in out] == [dt.date(2026, 11, 2), dt.date(2026, 11, 9)]
    assert out[0] == {"week_start": dt.date(2026, 11, 2), "recalls": 2, "class_i": 1}
    assert weekly_counts([]) == []


def test_report_renders_weekly_table():
    import datetime as dt
    from recallradar import report
    md = report.render_markdown(
        {"total": 1, "days_with_recalls": 1, "by_classification": {}, "by_product_type": {}, "top_firms": []},
        [], dt.date(2026, 10, 1), dt.date(2026, 10, 30),
        weekly=[{"week_start": dt.date(2026, 11, 2), "recalls": 2, "class_i": 1}])
    assert "| 2026-11-02 | 2 | 1 |" in md


def test_reason_theme_keywords_and_priority():
    from recallradar.analyze import reason_theme
    assert reason_theme("Particulate matter identified in solution") == "Contamination / particulate"
    assert reason_theme("Lack of Assurance of Sterility") == "Sterility"
    assert reason_theme("CGMP Deviations") == "Manufacturing practice (CGMP)"
    assert reason_theme("Undeclared milk allergen") == "Labeling / undeclared allergen"
    assert reason_theme("Failed dissolution specification") == "Potency / dissolution / stability"
    assert reason_theme("Contaminated; also CGMP deviations") == "Contamination / particulate"  # first wins
    assert reason_theme("Lack of Processing Controls") == "Manufacturing practice (CGMP)"
    assert reason_theme("Products lack 510(k) clearance.") == "Regulatory clearance"
    assert reason_theme("Cybersecurity vulnerability in protocol") == "Software / cybersecurity"
    assert reason_theme("main lift may unexpectedly drop") == "Device defect / performance"
    assert reason_theme("something else") == "Other" and reason_theme(None) == "Other"


def test_reason_theme_counts_sorted_with_class_i():
    from recallradar.analyze import reason_theme_counts
    recs = [{"reason_for_recall": "CGMP Deviations", "classification": "Class II"},
            {"reason_for_recall": "CGMP deviations", "classification": "Class I"},
            {"reason_for_recall": "Mold found", "classification": "Class I"}]
    out = reason_theme_counts(recs)
    assert out[0] == {"theme": "Manufacturing practice (CGMP)", "recalls": 2, "class_i": 1}
    assert out[1]["theme"] == "Contamination / particulate" and out[1]["class_i"] == 1


def test_report_renders_theme_table_labeled_heuristic():
    from recallradar import analyze, report
    import datetime as dt
    summary = analyze.summarize([{"report_date": "20261110", "classification": "Class I",
                                  "product_type": "Drugs", "recalling_firm": "X"}])
    md = report.render_markdown(summary, [], dt.date(2026, 11, 1), dt.date(2026, 11, 18),
                                themes=[{"theme": "Sterility", "recalls": 3, "class_i": 1}])
    assert "| Sterility | 3 | 1 |" in md and "not an FDA taxonomy" in md


def test_themes_by_product_groups_and_unknown():
    from recallradar.analyze import themes_by_product
    recs = [{"product_type": "Drugs", "reason_for_recall": "CGMP Deviations"},
            {"product_type": "Drugs", "reason_for_recall": "Lack of Assurance of Sterility"},
            {"product_type": "Devices", "reason_for_recall": "Cybersecurity vulnerability"},
            {"reason_for_recall": "weird"}]
    out = themes_by_product(recs)
    assert out["Drugs"] == {"Manufacturing practice (CGMP)": 1, "Sterility": 1}
    assert out["Devices"] == {"Software / cybersecurity": 1}
    assert out["Unknown"] == {"Other": 1}


def test_theme_product_table_picks_top_with_tie_break_and_share():
    from recallradar import report, analyze
    import datetime as dt
    summary = analyze.summarize([{"report_date": "20261110", "classification": "Class I",
                                  "product_type": "Drugs", "recalling_firm": "X"}])
    md = report.render_markdown(summary, [], dt.date(2026, 11, 1), dt.date(2026, 11, 18),
                                themes_product={"Drugs": {"Sterility": 2, "CGMP": 2, "Other": 1}})
    assert "| Drugs | 5 | CGMP | 40% |" in md  # tie broken alphabetically


def test_top_firms_by_product_ranking_ties_and_limit():
    from recallradar.analyze import top_firms_by_product
    def r(area, firm, cls="Class II"):
        return {"product_type": area, "recalling_firm": firm, "classification": cls}
    recs = ([r("Devices", "Acme")] * 3 + [r("Devices", "Beta", "Class I")] * 2 + [r("Devices", "Aaa")] * 2
            + [r("Devices", "Zed")] + [r("Drugs", "Pharma Co")] + [{"recalling_firm": "", "classification": "Class I"}])
    out = top_firms_by_product(recs, n=3)
    # Beta beats Aaa on Class I at equal recall count; Zed is cut by the limit
    assert out["Devices"] == [("Acme", 3, 0), ("Beta", 2, 2), ("Aaa", 2, 0)]
    assert out["Drugs"] == [("Pharma Co", 1, 0)]
    assert out["Unknown"] == [("Unknown", 1, 1)]
    assert top_firms_by_product(recs, n=0)["Devices"] == [] and top_firms_by_product([]) == {}


def test_firms_by_product_section_renders():
    from recallradar import analyze, report
    import datetime as dt
    summary = analyze.summarize([{"report_date": "20261110", "classification": "Class I",
                                  "product_type": "Drugs", "recalling_firm": "X"}])
    md = report.render_markdown(summary, [], dt.date(2026, 11, 1), dt.date(2026, 11, 18),
                                firms_by_product={"Devices": [("Acme", 3, 1)]})
    assert "| Devices | Acme | 3 | 1 |" in md


def test_open_recall_age_filters_and_orders():
    import datetime as dt
    from recallradar.analyze import open_recall_age
    today = dt.date(2026, 11, 20)
    def r(cls, init, status="Ongoing"):
        return {"classification": cls, "recall_initiation_date": init, "status": status}
    recs = [r("Class II", "20261110"), r("Class II", "20261030"), r("Class I", "20261119"),
            r("Class II", "20261101", "Completed"),      # closed: ignored
            r("Class III", ""), r("Class III", "garbage"), r("Class III", "20261201"),   # missing/bad/future
            r("Weird", "20261120")]
    out = open_recall_age(recs, today)
    assert [o["classification"] for o in out] == ["Class I", "Class II", "Class III", "Weird"]
    assert out[0] == {"classification": "Class I", "open": 1, "all_open_records": 1, "median_age_days": 1, "oldest_days": 1, "long_open": 0}
    assert out[1] == {"classification": "Class II", "open": 2, "all_open_records": 2, "median_age_days": 15.5, "oldest_days": 21, "long_open": 0}
    assert out[2]["open"] == 0 and out[2]["all_open_records"] == 3 and out[2]["long_open"] is None
    assert out[3]["median_age_days"] == 0           # initiated today: age 0 is valid
    assert open_recall_age([], today) == []


def test_open_ages_section_renders():
    from recallradar import analyze, report
    import datetime as dt
    summary = analyze.summarize([{"report_date": "20261110", "classification": "Class I",
                                  "product_type": "Drugs", "recalling_firm": "X"}])
    md = report.render_markdown(summary, [], dt.date(2026, 11, 1), dt.date(2026, 11, 18),
                                open_ages=[{"classification": "Class II", "open": 2, "all_open_records": 2, "long_open": 0,
                                            "median_age_days": 15.0, "oldest_days": 21}])
    assert "| Class II | 2 | 2 | 15 | 21 | 0 |" in md


def test_class_one_share_by_month():
    from recallradar.analyze import class_one_share_by_month
    def r(d, cls):
        return {"report_date": d, "classification": cls}
    recs = ([r("20261005", "Class I")] * 3 + [r("20261006", "Class II")] * 7
            + [r("20261101", "Class I")] * 2          # Nov too small
            + [r("", "Class I"), r("bad", "Class I")])
    out = class_one_share_by_month(recs, min_recalls=10)
    assert out == [{"month": "2026-10", "recalls": 10, "class_i": 3, "share": 0.3}]
    assert class_one_share_by_month(recs, min_recalls=2)[1]["month"] == "2026-11"
    assert class_one_share_by_month([]) == []


def test_class_one_months_section_renders():
    from recallradar import analyze, report
    import datetime as dt
    summary = analyze.summarize([{"report_date": "20261110", "classification": "Class I",
                                  "product_type": "Drugs", "recalling_firm": "X"}])
    md = report.render_markdown(summary, [], dt.date(2026, 11, 1), dt.date(2026, 11, 18),
                                class_one_months=[{"month": "2026-10", "recalls": 10, "class_i": 3, "share": 0.3}])
    assert "| 2026-10 | 10 | 3 | 30% |" in md


def test_themes_by_month_top_and_fold():
    from recallradar.analyze import themes_by_month, reason_theme
    contam = "Listeria monocytogenes contamination"
    cgmp = "CGMP Deviations."
    odd = "zzz unusual"
    assert len({reason_theme(contam), reason_theme(cgmp), reason_theme(odd)}) == 3
    def r(d, reason):
        return {"report_date": d, "reason_for_recall": reason}
    recs = [r("20261001", contam)] * 3 + [r("20261101", contam), r("20261102", cgmp),
            r("20261103", odd), r("", cgmp), r("bad", cgmp)]
    out = themes_by_month(recs, top=1)
    assert out["themes"] == [reason_theme(contam), "Other themes"]
    assert [m["month"] for m in out["months"]] == ["2026-10", "2026-11"]
    nov = out["months"][1]["counts"]
    assert nov[reason_theme(contam)] == 1 and nov["Other themes"] == 2
    assert themes_by_month([]) == {"themes": [], "months": []}


def test_month_themes_section_renders():
    from recallradar import analyze, report
    import datetime as dt
    summary = analyze.summarize([{"report_date": "20261110", "classification": "Class I",
                                  "product_type": "Drugs", "recalling_firm": "X"}])
    md = report.render_markdown(summary, [], dt.date(2026, 11, 1), dt.date(2026, 11, 18),
                                month_themes={"themes": ["A", "Other themes"],
                                              "months": [{"month": "2026-10", "counts": {"A": 3, "Other themes": 1}}]})
    assert "| 2026-10 | 3 | 1 |" in md


def test_data_quality_notes_counts_each_oddity():
    from recallradar.analyze import data_quality_notes
    recs = [
        {"classification": "Class I", "recall_initiation_date": "20261001", "report_date": "20261010"},   # clean
        {"classification": "", "recall_initiation_date": "20261001", "report_date": "20261010"},          # no class
        {"classification": "Class II", "recall_initiation_date": "", "report_date": "20261010"},          # no init
        {"classification": "Class II", "recall_initiation_date": "20261020", "report_date": "20261010"},  # before
        {"classification": "Class II", "recall_initiation_date": "garbage", "report_date": "20261010"},   # bad
    ]
    assert data_quality_notes(recs) == {"records": 5, "missing_initiation": 1, "bad_dates": 1,
                                        "report_before_initiation": 1, "missing_classification": 1}
    assert data_quality_notes([])["records"] == 0


def test_source_notes_section_renders_only_with_records():
    from recallradar import analyze, report
    import datetime as dt
    summary = analyze.summarize([{"report_date": "20261110", "classification": "Class I",
                                  "product_type": "Drugs", "recalling_firm": "X"}])
    args = (summary, [], dt.date(2026, 11, 1), dt.date(2026, 11, 18))
    md = report.render_markdown(*args, quality_notes={"records": 9, "missing_initiation": 1, "bad_dates": 0,
                                                       "report_before_initiation": 2, "missing_classification": 0})
    assert "Source data notes" in md and "2 are reported before their initiation date" in md
    assert "Reporting lag requires both dates and a report date on or after initiation" in md
    assert "Open-record age requires Ongoing status and an initiation date no later than the window end" in md
    assert "Missing classification alone does not exclude a record" in md
    assert "Source data notes" not in report.render_markdown(*args, quality_notes={"records": 0})
    scoped = report.render_markdown(*args, unarchived=2, archive_size=462, quality_notes={
        "records": 394, "missing_initiation": 0, "bad_dates": 0,
        "report_before_initiation": 0, "missing_classification": 0})
    assert "the 394 recall records with a report date in the rolling window 2026-11-01 to 2026-11-18" in scoped
    assert "462 records keyed by recall_number" in scoped and "2 of the window records have no recall_number" in scoped


def test_open_recall_age_counts_long_open_strictly_over_threshold():
    import datetime as dt
    from recallradar.analyze import open_recall_age
    today = dt.date(2026, 11, 20)
    def r(days):
        return {"classification": "Class II", "status": "Ongoing",
                "recall_initiation_date": (today - dt.timedelta(days=days)).strftime("%Y%m%d")}
    out = open_recall_age([r(89), r(90), r(91), r(200)], today)
    assert out[0]["long_open"] == 2                      # 91 and 200; exactly 90 is not over
    assert open_recall_age([r(10), r(20)], today, long_open_days=15)[0]["long_open"] == 1


def test_firm_concentration_shares_and_ties():
    from recallradar.analyze import firm_concentration
    recs = ([{"recalling_firm": "A", "classification": "Class I"}] * 3
            + [{"recalling_firm": "B", "classification": "Class II"}] * 3
            + [{"recalling_firm": "C", "classification": "Class I"}]
            + [{"classification": "Class II"}])                       # no firm name
    out = firm_concentration(recs, top=2)
    assert out["firms"] == 4 and out["recalls"] == 8
    assert out["top_firms"] == [("A", 3), ("B", 3)]                    # tie broken by name
    assert out["top_share"] == 6 / 8 and out["top_class_i_share"] == 3 / 4
    empty = firm_concentration([])
    assert empty["recalls"] == 0 and empty["top_share"] == 0.0 and empty["top_firms"] == []


def test_firm_concentration_section_renders():
    from recallradar import analyze, report
    import datetime as dt
    summary = analyze.summarize([{"report_date": "20261110", "classification": "Class I",
                                  "product_type": "Drugs", "recalling_firm": "X"}])
    conc = {"firms": 4, "recalls": 8, "top": 2, "top_share": 0.75, "top_class_i_share": 0.75,
            "top_firms": [("A", 3), ("B", 3)]}
    md = report.render_markdown(summary, [], dt.date(2026, 11, 1), dt.date(2026, 11, 18), concentration=conc)
    assert "top 2 firms account for 75% of recall records" in md and "- A: 3" in md


def test_plot_top_firms_renders_and_handles_long_names_and_empty(tmp_path):
    from recallradar import report
    firms = [("A Very Long Recalling Firm Name Incorporated LLC", 12), ("Beta Co", 9), ("Gamma", 4)]
    assert report.plot_top_firms(firms, tmp_path / "f.png") is True
    assert (tmp_path / "f.png").stat().st_size > 1000
    assert report.plot_top_firms([], tmp_path / "e.png") is False
    md = report.render_markdown(*_summary_args(), concentration={
        "firms": 4, "recalls": 8, "top": 2, "top_share": 0.75, "top_class_i_share": 0.75,
        "top_firms": [("A", 3), ("B", 3)]})
    assert "top_firms.png" in md


def _summary_args():
    from recallradar import analyze
    import datetime as dt
    summary = analyze.summarize([{"report_date": "20261110", "classification": "Class I",
                                  "product_type": "Drugs", "recalling_firm": "X"}])
    return summary, [], dt.date(2026, 11, 1), dt.date(2026, 11, 18)


def test_oldest_open_recalls_filters_sorts_and_caps():
    import datetime as dt
    from recallradar.analyze import oldest_open_recalls
    today = dt.date(2026, 11, 22)
    def r(firm, init, status="Ongoing", cls="Class II", num="R-1"):
        return {"recalling_firm": firm, "recall_initiation_date": init, "status": status,
                "classification": cls, "recall_number": num}
    recs = [r("New", "20261120"), r("Old", "20260201", cls="Class I", num="R-2"),
            r("Mid", "20260901", num="R-3"), r("Done", "20260101", status="Completed"),
            r("Bad", "garbage"), r("Future", "20270101")]
    out = oldest_open_recalls(recs, today)
    assert [(o["firm"], o["age_days"]) for o in out] == [("Old", 294), ("Mid", 82), ("New", 2)]
    assert out[0]["classification"] == "Class I" and out[0]["initiation_date"] == "2026-02-01"
    assert len(oldest_open_recalls(recs * 3, today, n=2)) == 2
    assert oldest_open_recalls([], today) == []


def test_oldest_open_section_renders():
    from recallradar import analyze, report
    import datetime as dt
    summary = analyze.summarize([{"report_date": "20261110", "classification": "Class I",
                                  "product_type": "Drugs", "recalling_firm": "X"}])
    md = report.render_markdown(summary, [], dt.date(2026, 11, 1), dt.date(2026, 11, 18),
                                oldest_open=[{"recall_number": "R-2", "firm": "Old Co",
                                              "classification": "Class I",
                                              "initiation_date": "2026-02-01", "age_days": 294}])
    assert "| R-2 | Old Co | Class I | 2026-02-01 | 294 |" in md


def test_lag_by_product_type_and_section_renders():
    from recallradar import analyze, report
    import datetime as dt
    def r(ptype, init, rep):
        return {"product_type": ptype, "recall_initiation_date": init, "report_date": rep,
                "classification": "Class II", "recalling_firm": "X"}
    recs = [r("Drugs", "20261101", "20261111"), r("Drugs", "20261101", "20261121"),
            r("Food", "20261101", "20261104"), r("Devices", "20261101", None),
            r("Food", "20261110", "20261105")]       # negative lag skipped
    out = analyze.lag_by_product_type(recs)
    assert out["Drugs"]["median"] == 15 and out["Drugs"]["count"] == 2
    assert out["Food"]["count"] == 1 and "Devices" not in out
    summary = analyze.summarize(recs)
    md = report.render_markdown(summary, [], dt.date(2026, 11, 1), dt.date(2026, 11, 18),
                                lag_by_product=out)
    assert md.index("| Drugs | 2 | 15 | 20 |") < md.index("| Food | 1 | 3 | 3 |")
    assert analyze.lag_by_product_type([]) == {}


def test_slowest_reported_orders_skips_bad_and_renders():
    from recallradar import analyze, report
    import datetime as dt
    def r(num, firm, init, rep):
        return {"recall_number": num, "recalling_firm": firm, "recall_initiation_date": init,
                "report_date": rep, "classification": "Class II", "product_type": "Food"}
    recs = [r("R-1", "B", "20261001", "20261101"), r("R-2", "A", "20261001", "20261101"),
            r("R-3", "C", "20261001", "20261005"), r("R-4", "D", "20261105", "20261101"),
            r("R-5", "E", "bad", "20261101"), r("R-6", "F", None, None)]
    out = analyze.slowest_reported(recs, n=3)
    assert [(o["recall_number"], o["lag_days"]) for o in out] == [("R-2", 31), ("R-1", 31), ("R-3", 4)]
    assert analyze.slowest_reported([]) == []
    md = report.render_markdown(analyze.summarize(recs), [], dt.date(2026, 11, 1), dt.date(2026, 11, 18),
                                slowest=out)
    assert "| R-2 | A | Class II | 31 |" in md


def test_lag_distribution_buckets_edges_and_render():
    from recallradar import analyze, report
    import datetime as dt
    def r(lag):
        init = dt.date(2026, 1, 1)
        return {"recall_initiation_date": init.strftime("%Y%m%d"),
                "report_date": (init + dt.timedelta(days=lag)).strftime("%Y%m%d")}
    recs = [r(0), r(14), r(15), r(30), r(31), r(90), r(91), r(500), {"report_date": "20260101"}]
    out = {b["bucket"]: b["recalls"] for b in analyze.lag_distribution(recs)}
    assert out == {"0-14 days": 2, "15-30 days": 2, "31-60 days": 1, "61-90 days": 1, "over 90 days": 2}
    assert sum(b["share"] for b in analyze.lag_distribution(recs)) > 0.999
    assert all(b["recalls"] == 0 and b["share"] == 0.0 for b in analyze.lag_distribution([]))
    md = report.render_markdown(analyze.summarize(recs), [], dt.date(2026, 11, 1), dt.date(2026, 11, 18),
                                lag_dist=analyze.lag_distribution(recs))
    assert "| 0-14 days | 2 | 25.0% |" in md


def test_class_mix_by_firm_floor_order_and_render():
    from recallradar import analyze, report
    import datetime as dt
    def r(firm, cls): return {"recalling_firm": firm, "classification": cls}
    recs = ([r("A", "Class I")] * 2 + [r("A", "Class II")] + [r("B", "Class I")] * 3
            + [r("C", "Class II")] * 5 + [r("D", "Class I")])        # D below floor, C no Class I
    out = analyze.class_mix_by_firm(recs)
    assert [(o["firm"], o["class_i_share"]) for o in out] == [("B", 1.0), ("A", 0.6667)]
    assert analyze.class_mix_by_firm([]) == []
    md = report.render_markdown(analyze.summarize(recs), [], dt.date(2026, 11, 1), dt.date(2026, 11, 18),
                                firm_class_mix=out)
    assert "| B | 3 | 3 | 100.0% |" in md


def test_report_date_gaps_median_longest_and_render():
    from recallradar import analyze, report
    import datetime as dt
    recs = [{"report_date": d} for d in ["20261101", "20261101", "20261103", "20261110", "20261111", "bad", None]]
    out = analyze.report_date_gaps(recs, n=2)
    assert out["report_dates"] == 4 and out["median_gap_days"] == 2
    assert out["days_without_retrieved_records_within_span"] == 7
    assert out["longest"] == [{"from": "2026-11-03", "to": "2026-11-10", "days": 7},
                              {"from": "2026-11-01", "to": "2026-11-03", "days": 2}]
    assert (out["dated_records"], out["peak_date"], out["peak_records"]) == (5, "2026-11-01", 2)
    assert analyze.report_date_gaps([])["peak_date"] is None
    assert analyze.report_date_gaps(recs[2:5])["peak_date"] == "2026-11-03"
    md = report.render_markdown(analyze.summarize([r for r in recs if r["report_date"] and r["report_date"] != "bad"]), [], dt.date(2026, 11, 1), dt.date(2026, 11, 18), date_gaps=out)
    assert "| 2026-11-03 | 2026-11-10 | 7 |" in md
    assert "2/5 (40.0%)" in md
    assert "7 calendar days between the first and last report dates have no retrieved records" in md
    assert "not distinct recall events" in md


def test_lag_by_report_month_median_floor_and_render():
    from recallradar import analyze, report
    import datetime as dt
    def r(rep, lag):
        init = dt.date.fromisoformat(rep) - dt.timedelta(days=lag)
        return {"report_date": rep.replace("-", ""), "recall_initiation_date": init.strftime("%Y%m%d")}
    recs = [r("2026-10-05", l) for l in (10, 20, 30, 40)] + [r("2026-11-05", 5), r("2026-11-06", 9)]
    recs += [{"report_date": "20261006"}, r("2026-10-07", -1), {"report_date": "20261301"}]
    out = analyze.lag_by_report_month(recs, min_recalls=3)
    assert out == [{"month": "2026-10", "recalls": 4, "all_dated_records": 6, "median_lag": 25.0}]
    assert analyze.lag_by_report_month([]) == []
    md = report.render_markdown(analyze.summarize(recs), [], dt.date(2026, 11, 1), dt.date(2026, 11, 18), lag_months=out)
    assert "| 2026-10 | 4 | 6 | 25 |" in md


def test_archive_by_report_month_counts_shares_and_render():
    from recallradar import analyze, report
    import datetime as dt
    hist = [{"report_date": "20260915", "classification": "Class I"}, {"report_date": "20260920", "classification": "Class II"},
            {"report_date": "20261001", "classification": "Class I"}, {"report_date": "junk", "classification": "Class I"}]
    out = analyze.archive_by_report_month(hist)
    assert out == [{"month": "2026-09", "recalls": 2, "class_i": 1, "class_i_share": 0.5},
                   {"month": "2026-10", "recalls": 1, "class_i": 1, "class_i_share": 1.0}]
    assert analyze.archive_by_report_month([]) == []
    md = report.render_markdown(analyze.summarize(hist[:3]), [], dt.date(2026, 11, 1), dt.date(2026, 11, 18), archive_months=out)
    assert "| 2026-09 | 2 | 1 | 50.0% |" in md


def test_status_by_classification_order_unknown_and_render():
    from recallradar import analyze, report
    recs = [{"classification": "Class II", "status": "Ongoing"}, {"classification": "Class I", "status": "Terminated"},
            {"classification": "Class I", "status": " ongoing "}, {"classification": "Class I", "status": "Ongoing"},
            {"status": "Ongoing"}, {"classification": "Class I", "status": "  "}]
    out = analyze.status_by_classification(recs)
    assert [r["classification"] for r in out] == ["Class I", "Class II", "Unknown"]
    assert out[0] == {"classification": "Class I", "recalls": 4, "ongoing": 2, "unknown_status": 1, "ongoing_share": 0.5}
    assert analyze.status_by_classification([]) == []
    md = report.render_markdown(analyze.summarize(recs), [], dt.date(2026, 11, 1), dt.date(2026, 11, 18), status_classes=out)
    assert "| Class I | 4 | 2 | 1 | 50.0% |" in md


def test_firm_month_recurrence_distinct_months_and_render():
    from recallradar import analyze, report
    h = [{"recalling_firm": " acme ", "report_date": "20260905"}, {"recalling_firm": "ACME", "report_date": "20260906"},
         {"recalling_firm": "Acme", "report_date": "20261010"}, {"recalling_firm": "Beta", "report_date": "20261010"},
         {"recalling_firm": "Beta", "report_date": "20261011"}, {"recalling_firm": "", "report_date": "20261011"},
         {"recalling_firm": "Gamma", "report_date": "bad"}]
    out = analyze.firm_month_recurrence(h)
    assert out == {"firms": 2, "repeat_firms": 1, "top": [{"firm": "ACME", "months": 2, "recalls": 3}]}
    assert analyze.firm_month_recurrence([]) == {"firms": 0, "repeat_firms": 0, "top": []}
    md = report.render_markdown(analyze.summarize(h[:3]), [], dt.date(2026, 11, 1), dt.date(2026, 11, 18), recurrence=out)
    assert "| ACME | 2 | 3 |" in md and "lower bound" in md


def test_wilson_interval_known_values_and_theme_intervals_render():
    from recallradar import analyze, report
    import datetime as dt
    assert analyze.wilson_interval(0, 0) == (0.0, 0.0)
    lo, hi = analyze.wilson_interval(5, 10)
    assert (lo, hi) == (0.2366, 0.7634)
    assert analyze.wilson_interval(10, 10)[1] == 1.0
    recs = [{"classification": "Class I" if i < 4 else "Class II", "reason_for_recall": "Salmonella contamination"} for i in range(10)]
    recs += [{"classification": "Class II", "reason_for_recall": "Mislabeled carton label error"}] * 3
    out = analyze.theme_class_i_intervals(recs)
    assert len(out) == 1 and out[0]["recalls"] == 10 and out[0]["class_i"] == 4 and out[0]["share"] == 0.4   # small theme skipped
    assert out[0]["low"] < 0.4 < out[0]["high"]
    md = report.render_markdown(analyze.summarize(recs), [], dt.date(2026, 11, 1), dt.date(2026, 11, 18), theme_intervals=out)
    assert "| 10 | 4 | 40.0% |" in md and "Wilson" in md


def test_open_age_by_product_type_rules_and_render():
    from recallradar import analyze, report
    today = dt.date(2026, 11, 26)
    def r(ptype, init, status="Ongoing"):
        return {"product_type": ptype, "recall_initiation_date": init, "status": status}
    recs = [r("Drugs", "20260826"), r("Drugs", "20261026"), r("Drugs", "20250101", "Terminated"),
            r("Devices", "20261101"), r("Devices", "20270101"), r("Devices", "junk"), r("Devices", ""), r("Food", "")]
    out = analyze.open_age_by_product_type(recs, today)
    assert [(r["product_type"], r["all_open_records"], r["open"]) for r in out] == [
        ("Devices", 4, 1), ("Drugs", 2, 2), ("Food", 1, 0)]
    assert out[1]["median_age_days"] == 61.5 and out[2]["oldest_days"] is None
    assert analyze.open_age_by_product_type([], today) == []
    md = report.render_markdown(analyze.summarize(recs), [], dt.date(2026, 11, 1), dt.date(2026, 11, 18), open_by_type=out)
    assert "| Drugs | 2 | 2 | 61.5 | 92 | 1 |" in md


def test_initiated_vs_reported_by_month_counts_and_skips_bad_dates():
    from recallradar import analyze, report
    def r(init, rep):
        return {"recall_initiation_date": init, "report_date": rep}
    recs = [r("20260920", "20261005"), r("20261001", "20261006"), r("20261015", "20261105"), r("junk", "20261105"), r("", "20261105")]
    out = analyze.initiated_vs_reported_by_month(recs)
    assert out == [{"month": "2026-09", "initiated": 1, "reported": 0},
                   {"month": "2026-10", "initiated": 2, "reported": 2},
                   {"month": "2026-11", "initiated": 0, "reported": 1}]
    assert analyze.initiated_vs_reported_by_month([]) == []
    md = report.render_markdown(analyze.summarize(recs), [], dt.date(2026, 11, 1), dt.date(2026, 11, 18), init_vs_rep=out)
    assert "| 2026-10 | 2 | 2 |" in md


def test_class_i_firm_concentration_shares_ties_and_render():
    from recallradar import analyze, report
    recs = [{"classification": "Class I", "recalling_firm": f} for f in ["B", "A", "A", "C", "D"]]
    recs += [{"classification": "Class II", "recalling_firm": "A"}, {"classification": "Class I"}]
    out = analyze.class_i_firm_concentration(recs, top=2)
    assert out == {"class_i": 6, "firms": 5, "top_share": 0.5,
                   "top": [{"firm": "A", "class_i": 2}, {"firm": "B", "class_i": 1}]}
    assert analyze.class_i_firm_concentration([]) == {"class_i": 0, "firms": 0, "top_share": 0.0, "top": []}
    md = report.render_markdown(analyze.summarize(recs), [], dt.date(2026, 11, 1), dt.date(2026, 11, 18), class_i_conc=out)
    assert "| A | 2 |" in md and "50.0%" in md


def test_product_class_i_intervals_skip_small_sort_and_render():
    from recallradar import analyze, report
    def r(p, c): return {"product_type": p, "classification": c}
    recs = [r("Drugs", "Class I")] * 5 + [r("Drugs", "Class II")] * 5 + [r("Food", "Class I")] * 2 + [r("Devices", "Class II")] * 12
    out = analyze.product_class_i_intervals(recs)
    assert [o["product_type"] for o in out] == ["Drugs", "Devices"]          # Food skipped (2 recalls)
    assert out[0]["share"] == 0.5 and (out[0]["low"], out[0]["high"]) == (0.2366, 0.7634)
    assert out[1]["share"] == 0.0 and out[1]["low"] == 0.0
    assert analyze.product_class_i_intervals([]) == []
    md = report.render_markdown(analyze.summarize(recs), [], dt.date(2026, 11, 1), dt.date(2026, 11, 18), product_intervals=out)
    assert "| Drugs | 10 | 5 | 50.0% | 23.7% to 76.3% |" in md
    assert "even if their class is unknown" in md
    assert "not a test of differences between product types" in md


def test_ongoing_share_with_interval_skips_small_sorts_and_renders():
    from recallradar import analyze, report
    def r(p, s): return {"product_type": p, "status": s}
    recs = [r("Drugs", "Ongoing")] * 5 + [r("Drugs", "Terminated")] * 4 + [r("Drugs", "  ")] + [r("Food", " ongoing ")] * 12 + [r("Devices", "Ongoing")] * 3
    out = analyze.ongoing_share_with_interval(recs)
    assert [o["product_type"] for o in out] == ["Food", "Drugs"]               # Devices skipped (3 recalls)
    assert out[1]["share"] == 0.5 and (out[1]["low"], out[1]["high"]) == (0.2366, 0.7634)
    assert out[0]["share"] == 1.0 and out[0]["high"] == 1.0
    assert analyze.ongoing_share_with_interval([]) == []
    md = report.render_markdown(analyze.summarize(recs), [], dt.date(2026, 11, 1), dt.date(2026, 11, 18), ongoing_intervals=out)
    assert "| Drugs | 10 | 5 | 1 | 50.0% | 23.7% to 76.3% |" in md and "mixes status with recall age" in md


def test_report_weekday_counts_lists_all_days_and_skips_bad_dates():
    from recallradar import analyze, report
    # 2026-11-04 is a Wednesday, 2026-11-09 a Monday
    recs = [{"report_date": "20261104"}] * 3 + [{"report_date": "20261109"}] + [{"report_date": "bad"}, {}]
    out = analyze.report_weekday_counts(recs)
    assert [w["weekday"] for w in out][:3] == ["Monday", "Tuesday", "Wednesday"] and len(out) == 7
    got = {w["weekday"]: (w["recalls"], w["share"]) for w in out}
    assert got["Wednesday"] == (3, 0.75) and got["Monday"] == (1, 0.25) and got["Friday"] == (0, 0.0)
    assert all(w["share"] == 0.0 for w in analyze.report_weekday_counts([]))
    md = report.render_markdown(analyze.summarize(recs[:4]), [], dt.date(2026, 11, 1), dt.date(2026, 11, 18), weekday_counts=out)
    assert out[2]["distinct_dates"] == 1
    assert "| Wednesday | 3 | 1 | 75.0% |" in md and "publication or collection timing" in md


def test_multi_record_events_groups_exact_text_and_reports_share():
    from recallradar import analyze, report
    def r(firm, reason, date="20261104", cls="Class II"):
        return {"recalling_firm": firm, "reason_for_recall": reason, "report_date": date, "classification": cls}
    recs = [r("Acme ", "Mislabel"), r("ACME", " mislabel "), r("Acme", "mislabel"),   # one event of 3
            r("Acme", "mislabel", date="20261111"),                                # other date: separate
            r("Beta", "Sterility", cls="Class I"), r("Beta", "Sterility", cls="Class I"),
            r("Beta", "Sterility", cls="Class II"),                                # other class: separate
            r("", "x"), r("Gamma", "")]                                            # skipped
    out = analyze.multi_record_events(recs)
    assert (out["events"], out["multi_events"], out["recalls_in_multi"]) == (4, 2, 5)
    assert out["share_in_multi"] == round(5 / 7, 4)
    assert [(e["firm"], e["recalls"]) for e in out["top"]] == [("ACME", 3), ("BETA", 2)]
    assert analyze.multi_record_events([])["share_in_multi"] == 0.0
    md = report.render_markdown(analyze.summarize(recs[:7]), [], dt.date(2026, 11, 1), dt.date(2026, 11, 18), events=out)
    assert "| ACME | Class II | 3 | mislabel |" in md and "not an FDA event id" in md


def test_slow_reported_share_by_class_uses_strict_cutoff_and_skips_bad_dates():
    from recallradar import analyze, report
    def r(cls, init, rep): return {"classification": cls, "recall_initiation_date": init, "report_date": rep}
    recs = [r("Class I", "20260101", "20260302"),   # 60 days: not slow (strictly more than 60)
            r("Class I", "20260101", "20260303"),   # 61 days: slow
            r("Class II", "20260301", "20260305"),
            r("Class II", "20260305", "20260301"),  # negative: skipped
            r("Class III", "bad", "20260301")]      # unparseable: skipped
    out = analyze.slow_reported_share_by_class(recs)
    assert [(o["classification"], o["recalls"], o["slow"], o["share"]) for o in out] == [
        ("Class I", 2, 1, 0.5), ("Class II", 1, 0, 0.0)]
    assert analyze.slow_reported_share_by_class([]) == []
    md = report.render_markdown(analyze.summarize(recs[:3]), [], dt.date(2026, 3, 1), dt.date(2026, 3, 10), slow_share=out)
    assert "| Class I | 2 | 1 | 50.0% |" in md and "illustrative" in md


def test_lag_by_reason_theme_groups_sorts_and_applies_minimum():
    from recallradar import analyze, report
    def r(reason, init, rep): return {"reason_for_recall": reason, "recall_initiation_date": init, "report_date": rep,
                                      "classification": "Class II"}
    recs = ([r("Sterility assurance failure", "20260101", "20260111")] * 3        # 10 days
            + [r("Mislabeled product", "20260101", "20260201")] * 3               # 31 days
            + [r("Sterility assurance failure", "20260105", "20260101")]          # negative lag: ignored
            + [r("Mislabeled product", "bad", "20260201")])                       # unparseable: ignored
    out = analyze.lag_by_reason_theme(recs, min_recalls=3)
    assert [(o["recalls"], o["median"]) for o in out] == [(3, 31), (3, 10)]
    assert analyze.lag_by_reason_theme(recs, min_recalls=4) == []
    assert analyze.lag_by_reason_theme([]) == []
    md = report.render_markdown(analyze.summarize(recs[:6]), [], dt.date(2026, 1, 1), dt.date(2026, 2, 10), theme_lag=out)
    assert "Reporting lag by reason theme" in md and "keyword heuristic" in md


def test_unusual_weeks_flags_spike_and_skips_edges():
    def week(day, n):
        return [{"report_date": f"202611{day:02d}", "classification": "Class II"} for _ in range(n)]
    # the first week (50) is an edge week and must be ignored
    recs = week(2, 50) + week(9, 10) + week(16, 10) + week(23, 10)
    recs += [{"report_date": f"20261130", "classification": "Class I"} for _ in range(10)]
    recs += [{"report_date": f"20261207", "classification": "Class I"} for _ in range(10)]
    recs += [{"report_date": f"20261214", "classification": "Class I"} for _ in range(40)]
    recs += [{"report_date": f"20261221", "classification": "Class I"} for _ in range(10)]
    recs += [{"report_date": f"20261228", "classification": "Class I"} for _ in range(5)]
    out = analyze.unusual_weeks(recs)
    # interior weeks: Nov 9,16,23,30, Dec 7,14,21 -> counts 10,10,10,10,10,40,10 -> median 10
    assert out["weeks"] == 7 and out["median"] == 10
    assert out["band"] == [round(10 - 2 * 10 ** 0.5, 1), round(10 + 2 * 10 ** 0.5, 1)]
    assert out["flagged"] == [{"week_start": "2026-12-14", "recalls": 40, "direction": "high"}]


def test_unusual_weeks_too_few_weeks_gives_no_flags():
    out = analyze.unusual_weeks([{"report_date": "20261102"}, {"report_date": "20261109"}])
    assert out["median"] is None and out["flagged"] == []
    assert analyze.unusual_weeks([])["flagged"] == []


def test_new_firms_uses_archive_window_and_orders_deterministically():
    recs = [
        {"recalling_firm": "Old Co", "report_date": "20260101", "classification": "Class II"},
        {"recalling_firm": "Old Co", "report_date": "20261120", "classification": "Class I"},   # old firm, recent recall
        {"recalling_firm": "Fresh B", "report_date": "20261110", "classification": "Class I"},
        {"recalling_firm": "Fresh B", "report_date": "20261120", "classification": "Class II"},
        {"recalling_firm": "Fresh A", "report_date": "20261115", "classification": "Class II"},
        {"recalling_firm": "Edge", "report_date": "20261021", "classification": "Class II"},    # exactly 30 days back: not new
        {"recalling_firm": "", "report_date": "20261120"}, {"recalling_firm": "X", "report_date": "bad"},
    ]
    out = analyze.new_firms(recs, days=30)
    assert out["newest_report_date"] == "2026-11-20" and out["firms_in_archive"] == 4 and out["new_firms"] == 2
    assert [f["firm"] for f in out["top"]] == ["Fresh B", "Fresh A"]
    assert out["top"][0] == {"firm": "Fresh B", "first_seen": "2026-11-10", "recalls": 2, "class_i": 1}
    assert analyze.new_firms(recs, days=30, n=1)["top"][0]["firm"] == "Fresh B"
    assert analyze.new_firms([])["new_firms"] == 0


def test_firm_theme_focus_share_ties_and_minimum():
    def rec(firm, reason):
        return {"recalling_firm": firm, "reason_for_recall": reason}
    recs = ([rec("A", "Lack of sterility assurance")] * 4 + [rec("A", "Undeclared allergen: milk")] +
            [rec("B", "Undeclared allergen")] * 3 + [rec("B", "Lack of sterility assurance")] * 3 +
            [rec("C", "Lack of sterility assurance")] * 2 + [rec("", "Lack of sterility assurance")] * 9)
    out = analyze.firm_theme_focus(recs, min_recalls=5)
    assert [r["firm"] for r in out] == ["A", "B"]                 # C under the minimum, blank firm skipped
    assert out[0] == {"firm": "A", "recalls": 5, "top_theme": "Sterility", "theme_recalls": 4, "share": 0.8}
    assert out[1]["share"] == 0.5 and out[1]["top_theme"] == "Labeling / undeclared allergen"   # tie broken by theme name
    assert analyze.firm_theme_focus(recs, min_recalls=5, n=1)[0]["firm"] == "A"
    assert analyze.firm_theme_focus([]) == []


def test_refresh_fields_overwrites_changed_values_and_logs_them():
    from recallradar.analyze import refresh_fields
    archived = {"status": "Ongoing", "classification": "Class II", "recall_initiation_date": "20260910"}
    out = refresh_fields(archived, {"status": "Completed", "classification": "Class II"}, ["status", "classification"])
    assert out == [{"field": "status", "old": "Ongoing", "new": "Completed"}]
    assert archived["status"] == "Completed" and archived["classification"] == "Class II"
    assert refresh_fields(archived, {"status": "Completed"}, ["status"]) == []              # no change, no log
    assert refresh_fields(archived, {"status": "", "classification": None}, ["status", "classification"]) == []
    assert archived["status"] == "Completed"                                                 # a blank never erases
    out = refresh_fields(archived, {"classification": "Class I"}, ["classification"])       # reclassification is logged
    assert out == [{"field": "classification", "old": "Class II", "new": "Class I"}]


def test_slow_record_clusters_group_by_firm_and_initiation_date_and_skip_bad_rows():
    base = {"report_date": "20261201", "classification": "Class III"}
    recs = [{**base, "recalling_firm": "Acme Co", "recall_initiation_date": "20261001"},
            {**base, "recalling_firm": "ACME CO ", "recall_initiation_date": "20261001"},     # same group: case and spaces ignored
            {**base, "recalling_firm": "Acme Co", "recall_initiation_date": "20260930"},      # same firm, other date: new group
            {**base, "recalling_firm": "Other", "recall_initiation_date": "20261001", "classification": "Class II"},
            {**base, "recalling_firm": "Acme Co", "recall_initiation_date": "20260930"},      # third record in the 20260930 group
            {**base, "recalling_firm": "Acme Co", "recall_initiation_date": "20261101"},      # 30 days: not slow
            {**base, "recalling_firm": "Acme Co", "recall_initiation_date": ""},               # missing date: skipped
            {**base, "recalling_firm": "Acme Co", "recall_initiation_date": "20261210"}]      # negative lag: not slow
    out = analyze.slow_record_clusters(recs)
    assert out == [{"classification": "Class III", "slow_records": 4, "groups": 2, "largest_group": 2},
                   {"classification": "Class II", "slow_records": 1, "groups": 1, "largest_group": 1}]
    assert analyze.slow_record_clusters(recs, slow_days=100) == []
    assert analyze.slow_record_clusters([]) == []


def test_archive_date_backfill_requires_a_parseable_nonnegative_lag():
    archived = {'report_date': '20261201', 'recall_initiation_date': ''}
    for rejected in ('20261202', '20261131', '2026111', None, 20261130):
        assert not analyze.backfill_initiation_date(archived, {'recall_initiation_date': rejected})
        assert not archived['recall_initiation_date']
    assert analyze.backfill_initiation_date(archived, {'recall_initiation_date': '20261201'})
    assert not analyze.backfill_initiation_date(archived, {'recall_initiation_date': '20261130'})
    assert archived['recall_initiation_date'] == '20261201'


def test_repeat_recallers_does_not_turn_missing_names_into_a_firm():
    from recallradar.analyze import repeat_recallers
    rows = [{'recalling_firm': n, 'classification': 'Class I'}
            for n in (None, '', '   ', ' Acme ', 'Acme', 'Acme')]
    assert repeat_recallers(rows) == [{'firm': 'Acme', 'recalls': 3, 'class_i': 3}]


def test_open_recall_age_keeps_records_without_a_usable_date():
    from recallradar import analyze, report
    today = dt.date(2026, 11, 26)
    recs = [{"classification": "Class I", "status": " Ongoing ", "recall_initiation_date": "20261116"},
            {"classification": "Class I", "status": "Ongoing", "recall_initiation_date": ""},
            {"classification": "Class II", "status": "ongoing", "recall_initiation_date": "junk"}]
    out = analyze.open_recall_age(recs, today)
    assert [(r["classification"], r["all_open_records"], r["open"], r["median_age_days"]) for r in out] == [
        ("Class I", 2, 1, 10), ("Class II", 1, 0, None)]
    md = report.render_markdown(analyze.summarize(recs), [], dt.date(2026, 11, 1), today, open_ages=out)
    assert "| Class II | 1 | 0 | n/a | n/a | n/a |" in md


def test_canonicalize_firm_names_merges_punctuation_and_case_only():
    from recallradar import analyze

    def r(name):
        return {"recalling_firm": name}
    rows = [r("Acme, Inc."), r("Acme, Inc."), r("ACME Inc"), r("Acme LLC"), r("")]
    out, changed = analyze.canonicalize_firm_names(rows, rows)
    assert [x["recalling_firm"] for x in out] == ["Acme, Inc.", "Acme, Inc.", "Acme, Inc.", "Acme LLC", ""]
    assert changed == 1 and rows[2]["recalling_firm"] == "ACME Inc"


def test_most_severe_collapses_repeated_notices():
    from recallradar import analyze, report

    def r(firm, reason):
        return {"classification": "Class I", "report_date": "20261216", "recalling_firm": firm,
                "reason_for_recall": reason}
    recs = [r("A", "Listeria"), r("A", " listeria "), r("A", "Listeria"), r("B", "Salmonella"), r("C", ""), r("C", "")]
    out = analyze.most_severe(recs)
    assert [(x["recalling_firm"], x["same_text_records"]) for x in out] == [("A", 3), ("B", 1), ("C", 1), ("C", 1)]
    md = report.render_markdown(analyze.summarize(recs), out, dt.date(2026, 12, 1), dt.date(2026, 12, 24))
    assert "(3 recall records with the same firm, date and reason text)" in md


def test_weekly_coverage_marks_partial_and_empty_weeks():
    from recallradar import analyze, report

    weeks = analyze.weekly_counts([{"report_date": "20261216", "classification": "Class I"}])
    out = analyze.weekly_coverage(weeks, dt.date(2026, 12, 8), dt.date(2026, 12, 23), dt.date(2026, 12, 16))
    assert [(w["week_start"].day, w["recalls"], w["coverage_note"]) for w in out] == [
        (7, 0, "starts before the window"),
        (14, 1, "runs past the openFDA update date"),
        (21, 0, "runs past the window end; runs past the openFDA update date")]
    md = report.render_markdown(analyze.summarize([]), [], dt.date(2026, 12, 8), dt.date(2026, 12, 23),
                                dt.date(2026, 12, 16), weekly=weeks)
    assert "| 2026-12-14 | 1 | 1 | runs past the openFDA update date |" in md


def test_multi_record_events_counts_records_and_groups_by_class():
    from recallradar.analyze import multi_record_events

    def r(cls, firm, reason):
        return {"classification": cls, "recalling_firm": firm, "reason_for_recall": reason, "report_date": "20261216"}
    out = multi_record_events([r("Class II", "A", "x"), r("Class I", "B", "y"), r("Class I", "B", "Y "),
                               r("Class I", "C", "z"), r("Class I", "", "z")])
    assert out["by_class"] == [{"classification": "Class I", "records": 3, "groups": 2},
                               {"classification": "Class II", "records": 1, "groups": 1}]


def test_class_one_open_notices_groups_and_orders():
    from recallradar import analyze, report

    def r(firm, init, status="Ongoing", cls="Class I", reason="Listeria"):
        return {"recalling_firm": firm, "recall_initiation_date": init, "status": status, "classification": cls,
                "reason_for_recall": reason, "report_date": "20261216", "product_type": "Food"}
    recs = [r("A", "20261210"), r("A", "20261201"), r("B", "20261101"), r("C", ""),
            r("D", "20260101", status="Terminated"), r("E", "20260101", cls="Class II")]
    out = analyze.class_one_open_notices(recs, dt.date(2026, 12, 25), n=5)
    assert (out["records"], out["groups"]) == (4, 3)
    assert [(x["firm"], x["records"], x["age_days"]) for x in out["rows"]] == [("B", 1, 54), ("A", 2, 24), ("C", 1, None)]
    md = report.render_markdown(analyze.summarize(recs), [], dt.date(2026, 11, 25), dt.date(2026, 12, 25),
                                class_one_open=out)
    assert "| C | Food | 1 | n/a | Listeria |" in md


def test_distribution_wording_counts_nationwide_other_and_blank():
    from recallradar.analyze import distribution_wording

    def rec(cls, text):
        return {"classification": cls, "distribution_pattern": text}

    out = distribution_wording([rec("Class II", "Nationwide"), rec("Class I", "US Nation-wide."),
                                rec("Class I", "NATION WIDE distribution"), rec("Class I", "Florida and Georgia"),
                                rec("Class I", "Not distributed nationwide"), rec("Class I", None), rec("Class I", "  ")])
    assert [r["classification"] for r in out] == ["Class I", "Class II"]
    assert out[0] == {"classification": "Class I", "records": 6, "nationwide": 2, "other": 2, "blank": 2}
    assert out[1]["nationwide"] == 1


def test_latest_date_change_compares_the_two_newest_report_dates():
    from recallradar.analyze import latest_date_change

    def rec(day, cls="Class I", ptype="Food"):
        return {"report_date": day, "classification": cls, "product_type": ptype}

    out = latest_date_change([rec("20261202"), rec("20261209"), rec("20261216"), rec("20261216"),
                              rec("20261216", "Class II", "Drugs"), rec("bad")])
    assert (out["previous"].isoformat(), out["latest"].isoformat()) == ("2026-12-09", "2026-12-16")
    assert out["rows"] == [{"product_type": "Drugs", "classification": "Class II", "latest": 1, "previous": 0,
                            "largest_firm_latest": 0},                       # no firm names in these rows
                           {"product_type": "Food", "classification": "Class I", "latest": 2, "previous": 1,
                            "largest_firm_latest": 0}]
    assert latest_date_change([rec("20261216")]) == {}


def test_reason_theme_catches_unapproved_product_wordings():
    from recallradar.analyze import reason_theme
    assert reason_theme("Marketed Without an Approved NDA/ANDA") == "Regulatory clearance"
    assert reason_theme("device that has not been cleared or approved by the FDA") == "Regulatory clearance"


def test_report_says_how_many_records_no_theme_matched():
    import datetime as dt
    from recallradar import analyze, report
    recs = [{"report_date": "20261110", "classification": c, "product_type": "Drugs", "recalling_firm": "X",
             "reason_for_recall": r} for c, r in [("Class I", "something else"), ("Class II", "CGMP deviations"),
                                                  ("Class II", "another thing"), ("Class II", "Mold found")]]
    md = report.render_markdown(analyze.summarize(recs), [], dt.date(2026, 11, 1), dt.date(2026, 11, 30),
                                themes=analyze.reason_theme_counts(recs))
    assert "No keyword matched 2 of 4 records (50%), including 1 Class I." in md


def test_older_closure_by_class_counts_only_records_before_the_window():
    import datetime as dt

    from recallradar import analyze, report

    def rec(day, cls, status):
        return {"report_date": day, "classification": cls, "status": status}

    history = [rec("20261001", "Class II", "Ongoing"), rec("20261001", "Class II", "Terminated"),
               rec("20261001", "Class I", "Completed"), rec("20261201", "Class I", "Ongoing"),   # inside window
               rec("bad", "Class I", "Terminated"), rec("20261001", "Class I", "")]
    out = analyze.older_closure_by_class(history, dt.date(2026, 11, 28))
    assert [(r["classification"], r["records"], r["closed"], r["share"]) for r in out] == [
        ("Class I", 1, 1, 1.0), ("Class II", 2, 1, 0.5)]
    assert out[1]["low"] < 0.5 < out[1]["high"]
    md = report.render_markdown(analyze.summarize([]), [], dt.date(2026, 11, 28), dt.date(2026, 12, 28),
                                older_closure=out)
    assert "| Class II | 2 | 1 | 50% (" in md and "not a time-to-close" in md


def test_ongoing_share_by_theme_reports_largest_firm_share_and_skips_small_themes():
    def rec(firm, status, reason="Listeria monocytogenes contamination"):
        return {"recalling_firm": firm, "status": status, "reason_for_recall": reason}

    records = [rec("Acme", "Terminated")] * 8 + [rec("Beta", "Ongoing"), rec("Gamma", "ongoing")]
    records += [rec("Delta", "Ongoing", "Undeclared milk")] * 2
    (row,) = analyze.ongoing_share_by_theme(records)
    assert (row["records"], row["ongoing"], row["share"], row["largest_firm_share"]) == (10, 2, 0.2, 0.8)
    assert row["low"] < 0.2 < row["high"]
    assert analyze.ongoing_share_by_theme([]) == []


def test_reason_theme_matches_leaks_breakage_and_named_contaminants():
    for reason, theme in [("Affected tubing sets may leak.", "Device defect / performance"),
                          ("Driver bit may fracture during use", "Device defect / performance"),
                          ("Radiopaque material may detach from the marker", "Device defect / performance"),
                          ("Products may contain elevated levels of thallium", "Contamination / particulate"),
                          ("elevated level of lead in canned peaches", "Contamination / particulate"),
                          ("temperatures that may allow growth of pathogens", "Contamination / particulate")]:
        assert analyze.reason_theme(reason) == theme, reason
    assert analyze.reason_theme("Potential choking hazard due to product formulation.") == "Other"


def test_theme_keyword_audit_names_the_first_matching_keyword():
    rows = [{"reason_for_recall": r} for r in
            ("Listeria contamination", "Listeria found", "Tubing may leak", "Choking hazard")]
    out = analyze.theme_keyword_audit(rows)
    assert [(r["theme"], r["keyword"], r["records"]) for r in out] == [
        ("Contamination / particulate", "contaminat", 1), ("Contamination / particulate", "listeria", 1),
        ("Device defect / performance", "may leak", 1), ("Other", "", 1)]
    assert sum(r["records"] for r in out) == len(rows)


def test_short_acronym_keywords_do_not_match_inside_other_words():
    assert analyze.reason_theme("Loose parts may fall out; device may fracture") == "Device defect / performance"
    assert analyze.reason_theme("OOS result for assay") == "Potency / dissolution / stability"
    assert analyze.reason_theme("Unspecified SSDs may have been installed") == "Software / cybersecurity"


def test_latest_date_change_counts_the_largest_single_firm_on_the_latest_date():
    def rec(day, firm):
        return {"report_date": day, "product_type": "Drugs", "classification": "Class II", "recalling_firm": firm}

    records = [rec("20261202", "Acme")] * 5 + [rec("20261209", "Acme Inc")] * 3 + [rec("20261209", "Beta")]
    (row,) = analyze.latest_date_change(records)["rows"]
    assert (row["previous"], row["latest"], row["largest_firm_latest"]) == (5, 4, 3)


def test_theme_overlap_counts_records_matching_more_than_one_theme():
    rows = [{"reason_for_recall": r} for r in
            ("Lack of assurance of sterility; particulate found", "Listeria contamination", "Choking hazard")]
    out = analyze.theme_overlap(rows)
    assert (out["records"], out["matched"], out["multi"]) == (3, 2, 1)
    assert out["pairs"] == [{"chosen": "Contamination / particulate", "also": "Sterility", "records": 1}]
    assert analyze.theme_overlap([])["multi"] == 0


def test_state_mentions_splits_nationwide_named_neither_blank():
    def rec(number, text, cls="Class I"):
        return {"recall_number": number, "classification": cls, "recalling_firm": "Firm " + number,
                "distribution_pattern": text, "product_type": "Food"}
    out = analyze.state_mentions([
        rec("1", "NY, NJ, PA"), rec("2", "new jersey only"), rec("3", "Nationwide including NJ"),
        rec("4", "ENJOY stores in Ohio, nj"), rec("5", ""), rec("6", "Not nationwide: NJ.", "Class II"),
    ])
    first, second = out["rows"]
    assert (first["records"], first["nationwide"], first["named"], first["neither"], first["blank"]) == (5, 1, 2, 1, 1)
    assert second["named"] == 1
    assert [r["recall_number"] for r in out["class_one"]] == ["1", "2"]


def test_state_reach_class_one_keeps_nationwide_and_named_and_guards_formulas():
    def rec(number, text, cls="Class I", date="20261201", firm="Firm"):
        return {"recall_number": number, "classification": cls, "report_date": date, "recalling_firm": firm,
                "distribution_pattern": text, "reason_for_recall": "line one\nline two"}
    out = analyze.state_reach_class_one([
        rec("1", "Nationwide"), rec("2", "NJ, NY", date="20261208", firm="=cmd()"), rec("3", "Ohio only"),
        rec("4", "NJ", "Class II"), rec("5", ""),
    ])
    assert [(r["recall_number"], r["match"]) for r in out] == [("2", "names NJ"), ("1", "nationwide")]
    assert out[0]["recalling_firm"] == "'=cmd()" and out[0]["reason_for_recall"] == "line one line two"


def test_dedupe_keeps_every_record_without_a_recall_number():
    from recallradar import analyze

    records = [{"recall_number": "N/A", "recalling_firm": "a"}, {"recall_number": "N/A", "recalling_firm": "b"},
               {"recall_number": ""}, {"recall_number": "D-1"}, {"recall_number": "D-1"}]
    assert len(analyze.dedupe_by_recall_number(records)) == 4
    assert analyze.unnumbered(" n/a ") and analyze.unnumbered(None) and not analyze.unnumbered("D-1")
