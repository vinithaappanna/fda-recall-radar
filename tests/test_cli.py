import csv
import json

from recallradar import cli

FIELDS = ["recall_number", "report_date", "classification", "recalling_firm", "reason_for_recall"]
ROWS = [
    ["D-1", "20261101", "Class I", "Par Health USA, LLC", "Particulate matter in solution"],
    ["D-2", "20261105", "Class II", "PAR HEALTH USA LLC", "CGMP Deviations"],
    ["F-3", "20261103", "Class II", "Acme Foods", "Undeclared milk allergen"],
    ["D-4", "20261110", "Class I", "Other Co", "Lack of Assurance of Sterility"],
]


def archive(tmp_path):
    p = tmp_path / "h.csv"
    with p.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(FIELDS)
        w.writerows(ROWS)
    return p


def test_find_recall_case_insensitive_and_missing(tmp_path):
    rows = cli.load_archive(archive(tmp_path))
    assert cli.find_recall(rows, "d-2")["recalling_firm"] == "PAR HEALTH USA LLC"
    assert cli.find_recall(rows, "X-9") is None


def test_firm_summary_merges_spellings(tmp_path):
    out = cli.firm_summary(cli.load_archive(archive(tmp_path)), "par health")
    assert out["recalls"] == 2 and out["by_class"] == {"Class I": 1, "Class II": 1}
    assert len(out["matched_firms"]) == 2 and out["latest_report_date"] == "20261105"
    assert cli.firm_summary(cli.load_archive(archive(tmp_path)), "nobody") is None


def test_theme_summary_and_missing_archive(tmp_path):
    rows = cli.load_archive(archive(tmp_path))
    out = cli.theme_summary(rows, "sterility")
    assert out == {"theme": "Sterility", "recalls": 1, "class_i": 1, "recall_numbers": ["D-4"]}
    assert cli.load_archive(tmp_path / "missing.csv") == []


def test_main_exit_codes_and_json(tmp_path, capsys):
    p = archive(tmp_path)
    assert cli.main(["recall", "D-1"], archive=p) == 0
    assert json.loads(capsys.readouterr().out)["classification"] == "Class I"
    assert cli.main(["firm", "zzz"], archive=p) == 1
    assert "no firm found" in capsys.readouterr().out


def test_month_summary_counts_and_top_firms(tmp_path):
    rows = cli.load_archive(archive(tmp_path))
    m = cli.month_summary(rows, "2026-11")
    assert m["recalls"] == 4 and m["by_class"] == {"Class I": 2, "Class II": 2}
    assert m["top_firms"][0] == {"firm": "Acme Foods", "recalls": 1}  # ties break alphabetically


def test_month_summary_rejects_bad_or_empty_month(tmp_path):
    rows = cli.load_archive(archive(tmp_path))
    assert cli.month_summary(rows, "nov") is None and cli.month_summary(rows, "2025-01") is None


def test_month_command_prints_json_and_misses(tmp_path, capsys):
    assert cli.main(["month", "2026-11"], archive=archive(tmp_path)) == 0
    assert '"recalls": 4' in capsys.readouterr().out
    assert cli.main(["month", "2020-01"], archive=archive(tmp_path)) == 1


def test_product_type_summary_counts_and_case_insensitive(tmp_path):
    p = tmp_path / "p.csv"
    with p.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(FIELDS + ["product_type", "status"])
        w.writerow(["D-1", "20261101", "Class I", "A", "Particulate matter in solution", "Drugs", "Ongoing"])
        w.writerow(["D-2", "20261102", "Class II", "B", "CGMP Deviations", "Drugs", "Terminated"])
        w.writerow(["F-3", "20261103", "Class II", "C", "Undeclared milk allergen", "Food", "Ongoing"])
    rows = cli.load_archive(p)
    out = cli.product_type_summary(rows, "drugs")
    assert out["recalls"] == 2 and out["by_class"] == {"Class I": 1, "Class II": 1}
    assert out["by_status"] == {"Ongoing": 1, "Terminated": 1} and len(out["top_themes"]) == 2
    assert cli.product_type_summary(rows, "Devices") is None


def test_ptype_command_prints_and_misses(tmp_path, capsys):
    p = tmp_path / "p2.csv"
    with p.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(FIELDS + ["product_type", "status"])
        w.writerow(["D-1", "20261101", "Class I", "A", "Particulate matter", "Drugs", "Ongoing"])
    assert cli.main(["ptype", "Drugs"], archive=p) == 0 and '"recalls": 1' in capsys.readouterr().out
    assert cli.main(["ptype", "Devices"], archive=p) == 1


def test_class_i_recent_window_is_relative_to_archive_latest_date():
    rows = [
        {"recall_number": "D-1", "report_date": "20261101", "classification": "Class I", "recalling_firm": "A", "product_type": "Drugs", "reason_for_recall": "Particulate matter"},
        {"recall_number": "D-2", "report_date": "20261120", "classification": "Class I", "recalling_firm": "B", "product_type": "Drugs", "reason_for_recall": "CGMP Deviations"},
        {"recall_number": "D-3", "report_date": "20261125", "classification": "Class II", "recalling_firm": "C", "product_type": "Food", "reason_for_recall": "Milk"},
        {"recall_number": "D-4", "report_date": "bad", "classification": "Class I", "recalling_firm": "D", "product_type": "Drugs", "reason_for_recall": "x"},
    ]
    out = cli.class_i_recent(rows, days=10)
    assert out["through"] == "2026-11-25" and out["class_i"] == 1 and out["recalls"][0]["recall_number"] == "D-2"
    assert cli.class_i_recent(rows, days=30)["class_i"] == 2          # D-1 now inside the window; bad date skipped
    assert cli.class_i_recent([{"report_date": "bad"}]) is None


def test_classi_command_json_and_empty(tmp_path, capsys):
    assert cli.main(["classi", "--days", "30"], archive=archive(tmp_path)) == 0
    assert '"class_i": 2' in capsys.readouterr().out
    empty = tmp_path / "e.csv"
    empty.write_text("recall_number,report_date,classification\n")
    assert cli.main(["classi"], archive=empty) == 1


def _cmp_rows():
    mk = lambda n, d, c, r: {"recall_number": n, "report_date": d, "classification": c, "product_type": "Drugs",
                             "recalling_firm": "F", "reason_for_recall": r}
    return [mk("1", "20261003", "Class I", "Particulate matter"), mk("2", "20261010", "Class II", "CGMP Deviations"),
            mk("3", "20261104", "Class II", "CGMP Deviations"), mk("4", "20261105", "Class II", "CGMP Deviations"),
            mk("5", "20261106", "Class I", "Particulate matter"), mk("6", "20261107", "Class II", "CGMP Deviations")]


def test_compare_months_counts_and_theme_changes():
    out = cli.compare_months(_cmp_rows(), "2026-10", "2026-11")
    assert out["recalls"] == [2, 4] and out["change"] == 2 and out["class_i"] == [1, 1]
    top = out["theme_changes"][0]
    assert top["change"] == 2 and top["from"] == 1 and top["to"] == 3


def test_compare_months_missing_or_malformed_is_none():
    assert cli.compare_months(_cmp_rows(), "2026-10", "2026-12") is None
    assert cli.compare_months(_cmp_rows(), "oct", "2026-11") is None


def test_compare_command(tmp_path, capsys):
    p = tmp_path / "c.csv"
    with p.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["recall_number", "report_date", "classification", "product_type", "recalling_firm", "reason_for_recall"])
        for r in _cmp_rows():
            w.writerow([r["recall_number"], r["report_date"], r["classification"], r["product_type"], r["recalling_firm"], r["reason_for_recall"]])
    assert cli.main(["compare", "2026-10", "2026-11"], archive=p) == 0 and '"change": 2' in capsys.readouterr().out
    assert cli.main(["compare", "2026-10", "2027-01"], archive=p) == 1


def test_top_firms_counts_shares_ties_and_blanks():
    mk = lambda firm, cls, d: {"recalling_firm": firm, "classification": cls, "report_date": d}
    rows = [mk("Acme", "Class I", "20261001"), mk(" ACME ", "Class II", "20261105"), mk("Beta", "Class II", "20261001"),
            mk("Alpha", "Class II", "20261001"), mk("", "Class I", "20261001"), mk(None, "Class I", "20261001")]
    out = cli.top_firms(rows, n=3)
    assert out["firms"] == 3 and out["recalls"] == 4                       # blanks skipped
    assert out["top"][0] == {"firm": "ACME", "recalls": 2, "class_i": 1, "months": 2, "share": 0.5}
    assert [f["firm"] for f in out["top"][1:]] == ["ALPHA", "BETA"]        # tie: name order
    assert cli.top_firms(rows, n=1)["top"][0]["firm"] == "ACME" and cli.top_firms(rows, n=0)["top"] == []
    assert cli.top_firms(rows, n=3, min_recalls=2)["top"][0]["firm"] == "ACME" and len(cli.top_firms(rows, min_recalls=2)["top"]) == 1


def test_topfirms_command_and_empty(tmp_path, capsys):
    assert cli.main(["topfirms", "--n", "2"], archive=archive(tmp_path)) == 0
    assert '"firms": 4' in capsys.readouterr().out   # two Par Health spellings stay separate
    assert cli.top_firms([]) == {"firms": 0, "recalls": 0, "top": []}


def test_posting_batches_counts_report_dates_and_skips_bad_dates():
    from recallradar.cli import posting_batches
    rows = [{"report_date": "20261028"}] * 3 + [{"report_date": "20261104"}] + [{"report_date": ""}, {}]
    out = posting_batches(rows, top=1)
    assert out["report_dates"] == 2 and out["recalls"] == 4 and out["skipped_no_date"] == 2
    assert out["median_batch"] == 2.0 and out["largest_batch"] == 3 and out["top_share"] == 0.75
    assert out["top"] == [{"report_date": "20261028", "recalls": 3}]
    assert posting_batches([{"report_date": "bad"}]) is None


def test_batches_cli_prints_posting_caveat(tmp_path, capsys):
    from recallradar.cli import main
    a = tmp_path / "a.csv"
    a.write_text("recall_number,report_date\nD-1,20261028\nD-2,20261028\n")
    assert main(["batches"], archive=a) == 0
    out = json.loads(capsys.readouterr().out)
    assert "not evidence of a surge" in out["note"] and "not confirmed" in out["note"]
    assert out["coverage"]["report_dates"] == 1 and "limited sample" in out["coverage"]["limitation"]


def test_unusualweeks_themefocus_compare_carry_coverage_limitations(tmp_path, capsys):
    rows = ["recall_number,report_date,classification,reason_for_recall,recalling_firm"]
    rows += [f"D-{i},2026{m}{d},Class II,CGMP Deviations,Firm {i % 3}" for i, (m, d) in enumerate(
        [("10", "07"), ("10", "14"), ("11", "04"), ("11", "11")] * 3)]
    a = tmp_path / "a.csv"
    a.write_text("\n".join(rows) + "\n")
    for argv in (["unusualweeks"], ["themefocus", "--min", "1"], ["compare", "2026-10", "2026-11"], ["batches"]):
        assert cli.main(argv, archive=a) == 0
        out = json.loads(capsys.readouterr().out)
        assert out["coverage"]["first_report_date"] == "20261007" and out["coverage"]["report_dates"] == 4
        assert "does not" not in out["coverage"]["limitation"] and "limited sample" in out["coverage"]["limitation"]


def test_coverage_detail_reports_weekdays_gaps_and_age():
    rows = [{"report_date": "20261028"}, {"report_date": "20261104"}, {"report_date": "20261118"}, {"report_date": "x"}]
    out = cli.coverage_detail(rows, today=__import__("datetime").date(2026, 11, 25))
    assert out["first_report_date"] == "20261028" and out["last_report_date"] == "20261118"
    assert out["report_dates"] == 3 and out["weekdays"] == ["Wednesday"] and out["gaps_days"] == [7, 14]
    assert out["newest_report_date_age_days"] == 7 and "limited sample" in out["limitation"]
    assert cli.coverage_detail([], today=__import__("datetime").date(2026, 1, 1))["report_dates"] == 0


def test_coverage_cli_prints_json(tmp_path, capsys):
    a = tmp_path / "a.csv"
    a.write_text("recall_number,report_date\nD-1,20261028\n")
    assert cli.main(["coverage"], archive=a) == 0
    assert json.loads(capsys.readouterr().out)["report_dates"] == 1


def test_recall_id_check_flags_format_year_and_mixed_letters():
    rows = [{"recall_number": "D-0001-2027", "report_date": "20261028", "product_type": "Drugs"},
            {"recall_number": "D-0002-2027", "report_date": "20261104", "product_type": "Drugs"},
            {"recall_number": "D-0003-2026", "report_date": "20261104", "product_type": "Drugs"},   # year mismatch
            {"recall_number": "Z-0004-2026", "report_date": "20260915", "product_type": "Devices"},  # Sept: same year
            {"recall_number": "D-0005-2027", "report_date": "20261104", "product_type": "Devices"},  # letter D now mixed
            {"recall_number": "bad", "report_date": "20261104"}, {"report_date": "20261104"}]
    out = cli.recall_id_check(rows)
    assert out["bad_format"] == 2 and out["bad_format_examples"] == ["bad", "(blank)"]
    assert out["year_suffix_matches_report_year_oct_rolled"] == 4 and out["year_mismatch_examples"] == ["D-0003-2026"]
    assert out["prefix_to_product_type"]["D"] == {"Devices": 1, "Drugs": 3}
    assert out["letters_with_mixed_product_types"] == ["D"] and "hypothesis" in out["note"]


def test_idcheck_cli_exit_status(tmp_path, capsys):
    a = tmp_path / "a.csv"
    a.write_text("recall_number,report_date,product_type\nD-1-2027,20261028,Drugs\n")
    assert cli.main(["idcheck"], archive=a) == 0
    assert json.loads(capsys.readouterr().out)["year_suffix_mismatch"] == 0
    a.write_text("recall_number,report_date,product_type\nbad,20261028,Drugs\n")
    assert cli.main(["idcheck"], archive=a) == 1


def test_reason_search_counts_by_class_product_and_firm():
    rows = [{"recall_number": "D-3", "classification": "Class I", "product_type": "Drugs", "recalling_firm": "A", "reason_for_recall": "Particulate matter in vial"},
            {"recall_number": "D-1", "classification": "Class II", "product_type": "Drugs", "recalling_firm": "A", "reason_for_recall": "PARTICULATE found"},
            {"recall_number": "H-2", "classification": "Class II", "product_type": "Food", "recalling_firm": "B", "reason_for_recall": "Undeclared milk"},
            {"recall_number": "Z-9", "reason_for_recall": None}]
    out = cli.reason_search(rows, " Particulate ")
    assert out["keyword"] == "particulate" and out["matches"] == 2 and out["share"] == 0.5
    assert out["by_classification"] == {"Class I": 1, "Class II": 1} and out["by_product_type"] == {"Drugs": 2}
    assert out["top_firms"] == [{"firm": "A", "matches": 2}] and out["examples"] == ["D-1", "D-3"]
    assert cli.reason_search(rows, "zzz")["matches"] == 0 and cli.reason_search(rows, "  ") is None
    assert cli.reason_search([], "x")["share"] == 0.0


def test_reasonsearch_cli(tmp_path, capsys):
    a = tmp_path / "a.csv"
    a.write_text("recall_number,report_date,reason_for_recall\nD-1,20261028,Listeria found\n")
    assert cli.main(["reasonsearch", "listeria"], archive=a) == 0
    assert json.loads(capsys.readouterr().out)["matches"] == 1
    assert cli.main(["reasonsearch", " "], archive=a) == 1


def test_firm_name_variants_groups_exact_normalization_only():
    rows = [{"recalling_firm": n} for n in ["Acme Inc.", "ACME, INC", "Acme Inc.", "Acme Labs", "Zed LLC", ""]]
    out = cli.firm_name_variants(rows)
    assert out["distinct_names"] == 4 and out["distinct_after_normalizing"] == 3   # Acme Inc., ACME INC, Acme Labs, Zed LLC; blank skipped
    assert out["groups_with_variants"] == 1
    g = out["groups"][0]
    assert g["normalized"] == "acme" and g["recalls"] == 3 and g["spellings"] == {"ACME, INC": 1, "Acme Inc.": 2}
    assert cli.firm_name_variants([]) == {"distinct_names": 0, "distinct_after_normalizing": 0, "groups_with_variants": 0, "groups": []}


def test_firmvariants_cli_and_real_archive_runs(tmp_path, capsys):
    a = tmp_path / "a.csv"
    a.write_text("recall_number,report_date,recalling_firm\nD-1,20261028,Acme Inc\nD-2,20261028,ACME LLC\n")
    assert cli.main(["firmvariants"], archive=a) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["groups_with_variants"] == 1 and "cannot tell" in out["note"]


KEYED = {"watchlist": ["sterility"], "recall": ["D-1"], "firm": ["acme"], "month": ["2026-10"], "ptype": ["Drugs"], "theme": ["Sterility"],
         "reasonsearch": ["cgmp"], "compare": ["2026-10", "2026-11"]}


def _command_names():
    import re
    from pathlib import Path
    src = Path(cli.__file__).read_text()
    names = set(re.findall(r'add_parser\("(\w+)"\)', src))
    for block in re.findall(r'for name in \(([^)]*)\)', src):
        names |= set(re.findall(r'"(\w+)"', block))
    return sorted(names)


def test_every_command_is_in_the_docstring_and_readme():
    """Doc-drift guard: a command added to the CLI must be documented."""
    from pathlib import Path
    readme = (Path(cli.__file__).resolve().parents[2] / "README.md").read_text()
    names = _command_names()
    assert len(names) >= 15
    assert not [c for c in names if f"query.py {c}" not in cli.__doc__], "missing from cli.py docstring"
    assert not [c for c in names if c not in readme], "missing from README"


def test_every_command_survives_empty_and_single_recall_archives(tmp_path, capsys):
    head = "recall_number,report_date,recall_initiation_date,classification,product_type,recalling_firm,reason_for_recall,status,source_endpoint\n"
    empty, one = tmp_path / "e.csv", tmp_path / "o.csv"
    empty.write_text(head)
    one.write_text(head + "D-1,20261028,20260910,Class II,Drugs,ACME,CGMP,Ongoing,drug\n")
    for arch in (empty, one):
        for c in _command_names():
            try:
                rc = cli.main([c] + KEYED.get(c, []), archive=arch)
            except SystemExit as e:
                raise AssertionError(f"{c} exited {e.code} on {arch.name}")
            assert capsys.readouterr().out.strip(), f"{c} printed nothing on {arch.name} (rc {rc})"


import pytest as _pytest


@_pytest.mark.parametrize("argv", [["topfirms", "--n=0"], ["topfirms", "--n=-3"], ["batches", "--top=0"],
                                   ["themefocus", "--min=-1"], ["newfirms", "--days=0"], ["classi", "--days=-1"],
                                   ["classi", "--days=abc"]])
def test_count_and_window_options_reject_zero_negative_and_non_numbers(argv, capsys):
    """Regression: these used to run and print an empty or meaningless result with exit 0."""
    with _pytest.raises(SystemExit) as e:
        cli.main(argv)
    assert e.value.code == 2
    assert "usage" in capsys.readouterr().err


def test_blank_firm_matches_nothing_and_keys_are_trimmed(tmp_path, capsys):
    """Regression: `firm ''` matched every firm and printed the whole archive; padded keys failed."""
    path = tmp_path / "a.csv"
    with path.open("w", newline="") as fh:
        w = csv.writer(fh); w.writerow(FIELDS); w.writerows(ROWS)
    for blank in ("", "   "):
        assert cli.main(["firm", blank], archive=path) == 1
        assert "no firm found" in capsys.readouterr().out
    assert cli.main(["firm", " acme "], archive=path) == 0
    assert "Acme Foods" in capsys.readouterr().out
    assert cli.main(["recall", " d-1 "], archive=path) == 0
    assert json.loads(capsys.readouterr().out)["recall_number"] == "D-1"


def test_changes_command_groups_transitions_and_joins_the_archive(tmp_path, capsys):
    a = tmp_path / "a.csv"
    a.write_text("recall_number,report_date,recalling_firm,product_type\nD-1,20261028,Acme Inc,Drugs\nD-2,20261028,Beta Co,Devices\n")
    (tmp_path / "field_changes.csv").write_text(
        "seen_on,recall_number,field,old,new\n2026-12-04,D-1,status,Completed,Terminated\n"
        "2026-12-04,D-2,status,Completed,Terminated\n2026-12-05,D-9,classification,Class II,Class I\n")
    assert cli.main(["changes"], archive=a) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["changes_logged"] == 3 and out["recalls_changed"] == 3
    assert out["transitions"][0] == {"field": "status", "old": "Completed", "new": "Terminated", "count": 2}
    assert out["detail"][0]["recall_number"] == "D-9" and out["detail"][0]["firm"] == "not in archive"
    assert {d["product_type"] for d in out["detail"]} == {"Drugs", "Devices", "not in archive"}
    assert "lower bound" in out["note"]
    (tmp_path / "field_changes.csv").unlink()
    assert cli.main(["changes"], archive=a) == 1


def _lag_archive(tmp_path, rows):
    p = tmp_path / "lag.csv"
    with p.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["recall_number", "report_date", "recall_initiation_date", "classification"])
        w.writerows(rows)
    return p


def test_initiation_lag_median_classes_and_negative_count(tmp_path):
    p = _lag_archive(tmp_path, [
        ["R-1", "20261110", "20261101", "Class II"],   # lag 9
        ["R-2", "20261110", "20261112", "Class I"],    # lag -2: report row predates initiation
        ["R-3", "", "20261101", "Class II"],           # missing report date
        ["R-4", "20261110", "baddate", "Class II"],    # unparseable
    ])
    out = cli.initiation_lag(cli.load_archive(p))
    assert out["records_with_both_dates"] == 2
    assert out["median_lag_days"] == 3.5 and out["min_lag_days"] == -2 and out["max_lag_days"] == 9
    assert out["negative_lags"] == 1 and out["missing_a_date"] == 1 and out["unparseable_dates"] == 1
    assert out["median_lag_by_class"] == {"Class I": -2, "Class II": 9}


def test_initiation_lag_empty_and_main_wiring(tmp_path, capsys):
    assert cli.initiation_lag([]) is None
    p = _lag_archive(tmp_path, [["R-1", "20261110", "20261101", "Class II"]])
    assert cli.main(["initlag"], archive=p) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["median_lag_days"] == 9 and "note" in out and "coverage" in out
    p2 = tmp_path / "none.csv"
    assert cli.main(["initlag"], archive=p2) == 1
    assert "no records" in capsys.readouterr().out


def test_firm_status_mix_order_shares_and_empty(tmp_path, capsys):
    p = tmp_path / "h.csv"
    with p.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["recall_number", "report_date", "recalling_firm", "status"])
        w.writerows([
            ["R-1", "20261101", "Zeta Corp", "Ongoing"],
            ["R-2", "20261102", "Zeta Corp", "Completed"],
            ["R-3", "20261103", "Zeta Corp", "Ongoing"],
            ["R-4", "20261103", "Acme", "Ongoing"],
            ["R-5", "20261104", "Acme", "Ongoing"],
        ])
    out = cli.firm_status_mix(cli.load_archive(p), 5)
    assert [f["firm"] for f in out["firms"]] == ["Zeta Corp", "Acme"]       # recalls, then name
    assert out["firms"][0]["by_status"] == {"Completed": 1, "Ongoing": 2}
    assert out["firms"][0]["ongoing_share"] == round(2 / 3, 4)
    assert out["firms"][1]["ongoing_share"] == 1.0
    assert cli.firm_status_mix([], 5) is None
    assert cli.main(["firmstatus"], archive=p) == 0
    printed = json.loads(capsys.readouterr().out)
    assert printed["firms"][0]["firm"] == "Zeta Corp" and "note" in printed and "coverage" in printed


def test_type_class_mix_shares_order_and_empty(tmp_path, capsys):
    p = tmp_path / "t.csv"
    with p.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["recall_number", "report_date", "product_type", "classification"])
        w.writerows([["1", "20261101", "Drugs", "Class I"], ["2", "20261101", "Drugs", "Class II"],
                     ["3", "20261101", "Drugs", "Class II"], ["4", "20261101", "Food", "Class I"],
                     ["5", "20261101", "", "Class III"]])
    out = cli.type_class_mix(cli.load_archive(p))
    assert [t["product_type"] for t in out["types"]] == ["Drugs", "Food", "Unknown"]
    assert out["types"][0]["by_class"] == {"Class I": 1, "Class II": 2}
    assert out["types"][0]["class_i_share"] == round(1 / 3, 4) and out["types"][1]["class_i_share"] == 1.0
    assert out["types"][2]["class_i_share"] == 0.0
    assert cli.type_class_mix([]) is None
    assert cli.main(["typeclass"], archive=p) == 0
    assert "note" in json.loads(capsys.readouterr().out)


def test_class_i_firms_order_shares_and_empty(tmp_path, capsys):
    p = tmp_path / "c.csv"
    with p.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["recall_number", "report_date", "recalling_firm", "classification"])
        w.writerows([["1", "20261101", "Zeta", "Class I"], ["2", "20261101", "Zeta", "Class I"], ["3", "20261101", "Zeta", "Class II"],
                     ["4", "20261101", "Acme", "Class I"], ["5", "20261101", "Calm", "Class II"]])
    out = cli.class_i_firms(cli.load_archive(p), 5)
    assert out["class_i_records"] == 3 and out["firms_with_class_i"] == 2          # Calm has none and is left out
    assert [f["firm"] for f in out["firms"]] == ["Zeta", "Acme"]
    assert out["firms"][0] == {"firm": "Zeta", "class_i": 2, "records": 3, "class_i_share": round(2 / 3, 4)}
    assert len(cli.class_i_firms(cli.load_archive(p), 1)["firms"]) == 1
    assert cli.class_i_firms([], 5) is None
    assert cli.main(["classifirms"], archive=p) == 0
    assert "note" in json.loads(capsys.readouterr().out)


def test_class_i_by_month_counts_orders_and_skips_undated(tmp_path, capsys):
    rows = [{"report_date": "20261003", "classification": "Class I"},
            {"report_date": "20261015", "classification": "Class II"},
            {"report_date": "20260930", "classification": "Class II"},
            {"report_date": "bad", "classification": "Class I"},
            {"report_date": "", "classification": "Class I"}]
    out = cli.class_i_by_month(rows)
    assert out["months"] == [{"month": "2026-09", "recalls": 1, "class_i": 0, "class_i_share": 0.0},
                             {"month": "2026-10", "recalls": 2, "class_i": 1, "class_i_share": 0.5}]
    assert out["undated_records"] == 2
    assert cli.class_i_by_month([]) is None and cli.class_i_by_month([{"report_date": "x"}]) is None
    p = tmp_path / "none.csv"
    assert cli.main(["classmonth"], archive=p) == 1
    assert "no dated" in capsys.readouterr().out


def test_type_by_month_counts_orders_and_skips_undated(tmp_path, capsys):
    rows = [{"report_date": "20261003", "product_type": "Drugs"},
            {"report_date": "20261015", "product_type": "Drugs"},
            {"report_date": "20261016", "product_type": "Devices"},
            {"report_date": "20260930", "product_type": ""},
            {"report_date": "bad", "product_type": "Drugs"}]
    out = cli.type_by_month(rows)
    assert out["months"] == [{"month": "2026-09", "recalls": 1, "by_type": {"Unknown": 1}},
                             {"month": "2026-10", "recalls": 3, "by_type": {"Devices": 1, "Drugs": 2}}]
    assert out["undated_records"] == 1 and cli.type_by_month([]) is None
    assert cli.main(["typemonth"], archive=tmp_path / "none.csv") == 1
    assert "no dated" in capsys.readouterr().out


def test_status_by_month_counts_share_and_skips_undated(tmp_path, capsys):
    rows = [{"report_date": "20261003", "status": "Ongoing"},
            {"report_date": "20261015", "status": "Terminated"},
            {"report_date": "20261016", "status": "Ongoing"},
            {"report_date": "20260930", "status": ""},
            {"report_date": "bad", "status": "Ongoing"}]
    out = cli.status_by_month(rows)
    assert out["months"] == [{"month": "2026-09", "recalls": 1, "by_status": {"Unknown": 1}, "ongoing_share": 0.0},
                             {"month": "2026-10", "recalls": 3, "by_status": {"Ongoing": 2, "Terminated": 1}, "ongoing_share": 0.6667}]
    assert out["undated_records"] == 1 and cli.status_by_month([]) is None
    assert cli.main(["statusmonth"], archive=tmp_path / "none.csv") == 1
    assert "no dated" in capsys.readouterr().out


def test_firms_by_month_distinct_firms_case_and_undated(tmp_path, capsys):
    rows = [{"report_date": "20261003", "recalling_firm": "Acme Inc"},
            {"report_date": "20261004", "recalling_firm": " acme inc "},
            {"report_date": "20261005", "recalling_firm": "Beta"},
            {"report_date": "20260930", "recalling_firm": ""},
            {"report_date": "bad", "recalling_firm": "Acme Inc"}]
    out = cli.firms_by_month(rows)
    assert out["months"] == [{"month": "2026-09", "recalls": 1, "firms": 1, "records_per_firm": 1.0},
                             {"month": "2026-10", "recalls": 3, "firms": 2, "records_per_firm": 1.5}]
    assert out["undated_records"] == 1 and cli.firms_by_month([]) is None
    assert cli.main(["firmmonth"], archive=tmp_path / "none.csv") == 1
    assert "no dated" in capsys.readouterr().out


def test_theme_by_month_groups_orders_and_skips_undated(tmp_path, capsys):
    rows = [{"report_date": "20261003", "reason_for_recall": "Sterility assurance concerns"},
            {"report_date": "20261004", "reason_for_recall": "Lack of sterility"},
            {"report_date": "20261005", "reason_for_recall": "label mix-up xyzzy"},
            {"report_date": "bad", "reason_for_recall": "Lack of sterility"}]
    out = cli.theme_by_month(rows)
    assert len(out["months"]) == 1 and out["months"][0]["month"] == "2026-10" and out["months"][0]["recalls"] == 3
    assert sum(out["months"][0]["by_theme"].values()) == 3 and out["undated_records"] == 1
    assert cli.theme_by_month([]) is None
    assert cli.main(["thememonth"], archive=tmp_path / "none.csv") == 1
    assert "no dated" in capsys.readouterr().out


NO_ARG_COMMANDS = ["topfirms", "unusualweeks", "coverage", "changes", "initlag", "classmonth", "typemonth", "statusmonth",
                   "firmmonth", "thememonth", "themekeywords", "typeclass", "classifirms", "firmstatus", "idcheck", "firmvariants",
                   "batches", "themefocus", "newfirms", "classi"]


def test_every_no_argument_command_survives_small_empty_and_missing_archives(tmp_path, capsys):
    """Sweep: no query command may raise on a four-row archive, a header-only
    archive or a missing file. Exit 0 or 1 is fine (1 means 'nothing to
    report'); a traceback is not."""
    small = archive(tmp_path)
    empty = tmp_path / "e.csv"
    empty.write_text(",".join(FIELDS) + "\n")
    missing = tmp_path / "nope.csv"
    for name in NO_ARG_COMMANDS:
        for path in (small, empty, missing):
            code = cli.main([name], archive=path)
            out = capsys.readouterr().out
            assert code in (0, 1), (name, path.name, code)
            assert out.strip(), (name, path.name)


def test_sweep_list_covers_every_registered_no_argument_command():
    import re
    import inspect
    src = inspect.getsource(cli.main)
    names = set(re.findall(r'sub\.add_parser\("(\w+)"\)(?:;|\n)', src))
    with_args = set(re.findall(r'sub\.add_parser\("(\w+)"\)\.add_argument|(\w+) = sub\.add_parser\("(\w+)"\)', src))
    flat = {n for t in with_args for n in t if n}
    unaccounted = names - set(NO_ARG_COMMANDS) - flat
    assert not unaccounted, unaccounted


def test_themelag_groups_by_theme_applies_minimum_and_drops_bad_lags(tmp_path, capsys):
    fields = ["recall_number", "report_date", "recall_initiation_date", "classification", "recalling_firm", "reason_for_recall"]
    rows = []
    for i in range(3):   # sterility: lags 10, 20, 30
        rows.append([f"D-{i}", "20261110", ["20261031", "20261021", "20261011"][i],
                     "Class II", "A", "Lack of Assurance of Sterility"])
    rows.append(["D-9", "20261110", "20261120", "Class II", "A", "Lack of Assurance of Sterility"])   # negative lag: left out
    rows.append(["D-8", "20261110", "", "Class II", "A", "Lack of Assurance of Sterility"])           # missing: left out
    p = tmp_path / "h.csv"
    with p.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(fields)
        w.writerows(rows)
    assert cli.main(["themelag", "--min", "3"], archive=p) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["themes"] == [{"theme": "Sterility", "recalls": 3, "median": 20, "p90": 30}]
    assert "not events" in out["note"]
    assert cli.main(["themelag", "--min", "4"], archive=p) == 1          # nothing meets the minimum
    assert "no reason theme" in capsys.readouterr().out


def test_slowshare_counts_over_cutoff_strictly_and_drops_bad_lags(tmp_path, capsys):
    fields = ["recall_number", "report_date", "recall_initiation_date", "classification", "recalling_firm", "reason_for_recall"]
    rows = [["D-1", "20261201", "20261001", "Class I", "A", "x"],     # 61 days: slow at the 60-day cutoff
            ["D-2", "20261201", "20261002", "Class I", "A", "x"],     # exactly 60 days: not slow
            ["D-3", "20261201", "20261120", "Class II", "A", "x"],    # 11 days
            ["D-4", "20261201", "20261210", "Class II", "A", "x"],    # negative lag: left out
            ["D-5", "20261201", "", "Class II", "A", "x"]]            # missing: left out
    p = tmp_path / "h.csv"
    with p.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(fields)
        w.writerows(rows)
    assert cli.main(["slowshare"], archive=p) == 0
    out = json.loads(capsys.readouterr().out)
    got = {r["classification"]: (r["recalls"], r["slow"], r["share"]) for r in out["classes"]}
    assert got == {"Class I": (2, 1, 0.5), "Class II": (1, 0, 0.0)}
    assert "not an FDA standard" in out["note"] and out["slow_days"] == 60
    assert cli.main(["slowshare", "--days=10"], archive=p) == 0
    got = {r["classification"]: r["slow"] for r in json.loads(capsys.readouterr().out)["classes"]}
    assert got == {"Class I": 2, "Class II": 1}
    assert cli.main(["slowshare"], archive=tmp_path / "none.csv") == 1


def test_typelag_groups_by_product_type_minimum_blank_and_bad_lags(tmp_path, capsys):
    fields = ["recall_number", "report_date", "recall_initiation_date", "classification", "product_type", "recalling_firm", "reason_for_recall"]
    rows = []
    for i, init in enumerate(["20261031", "20261021", "20261011"]):      # Drugs: lags 10, 20, 30
        rows.append([f"D-{i}", "20261110", init, "Class II", "Drugs", "A", "x"])
    for i in range(3):                                                    # blank type: lag 5 each
        rows.append([f"U-{i}", "20261110", "20261105", "Class II", "", "B", "x"])
    rows.append(["D-9", "20261110", "20261120", "Class II", "Drugs", "A", "x"])    # negative lag: left out
    rows.append(["D-8", "20261110", "", "Class II", "Drugs", "A", "x"])            # missing: left out
    p = tmp_path / "h.csv"
    with p.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(fields)
        w.writerows(rows)
    assert cli.main(["typelag", "--min", "3"], archive=p) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["product_types"] == [{"product_type": "Drugs", "recalls": 3, "median": 20, "p90": 30},
                                    {"product_type": "Unknown", "recalls": 3, "median": 5, "p90": 5}]
    assert "not events" in out["note"]
    assert cli.main(["typelag", "--min", "4"], archive=p) == 1
    assert "no product type" in capsys.readouterr().out


def test_classiintervals_shares_intervals_minimum_and_note(tmp_path, capsys):
    fields = ["recall_number", "report_date", "recall_initiation_date", "classification", "product_type", "recalling_firm", "reason_for_recall"]
    rows = [[f"D-{i}", "20261110", "20261101", "Class I" if i < 5 else "Class II", "Drugs", "A", "x"] for i in range(20)]   # 5 of 20
    rows += [[f"F-{i}", "20261110", "20261101", "Class II", "Food", "B", "x"] for i in range(3)]                                # thin
    p = tmp_path / "h.csv"
    with p.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(fields)
        w.writerows(rows)
    assert cli.main(["classiintervals", "--min", "10"], archive=p) == 0
    out = json.loads(capsys.readouterr().out)
    assert [r["product_type"] for r in out["product_types"]] == ["Drugs"]
    d = out["product_types"][0]
    assert (d["recalls"], d["class_i"], d["share"]) == (20, 5, 0.25) and d["low"] < 0.25 < d["high"]
    assert "not events" in out["note"] and "not a finding" in out["note"]
    assert cli.main(["classiintervals", "--min", "30"], archive=p) == 1
    assert "no product type" in capsys.readouterr().out


def test_ongoingintervals_shares_status_case_minimum_and_recency_note(tmp_path, capsys):
    fields = ["recall_number", "report_date", "recall_initiation_date", "classification", "product_type", "recalling_firm", "reason_for_recall", "status"]
    rows = [[f"D-{i}", "20261110", "20261101", "Class II", "Drugs", "A", "x", "Ongoing" if i < 6 else "Terminated"] for i in range(10)]   # 6 of 10
    rows += [[f"F-{i}", "20261110", "20261101", "Class II", "Food", "B", "x", "ONGOING"] for i in range(3)]                                  # thin
    p = tmp_path / "h.csv"
    with p.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(fields)
        w.writerows(rows)
    assert cli.main(["ongoingintervals"], archive=p) == 0
    out = json.loads(capsys.readouterr().out)
    assert [r["product_type"] for r in out["product_types"]] == ["Drugs"]
    d = out["product_types"][0]
    assert (d["recalls"], d["ongoing"], d["share"]) == (10, 6, 0.6) and d["low"] < 0.6 < d["high"]
    assert "newer" in out["note"] and "not events" in out["note"]
    assert cli.main(["ongoingintervals", "--min", "5"], archive=p) == 0
    assert {r["product_type"] for r in json.loads(capsys.readouterr().out)["product_types"]} == {"Drugs"}
    assert cli.main(["ongoingintervals", "--min", "20"], archive=p) == 1
    assert "no product type" in capsys.readouterr().out


def test_coverage_excludes_invalid_report_dates_and_counts_affected_rows():
    rows = [{"report_date": value} for value in
            ("20261104", " 20261104 ", "20261118", "20260230", "abcdefgh", "", None, 20261201)]
    base = cli.archive_coverage(rows)
    detail = cli.coverage_detail(rows)
    assert base["rows_without_valid_report_date"] == 5 and base["rows"] == 8
    assert base["first_report_date"] == "20261104" and base["last_report_date"] == "20261118"
    assert base["report_dates"] == 2 and detail["gaps_days"] == [14]
    assert all(detail[key] == value for key, value in base.items())
    invalid_only = cli.coverage_detail(rows[3:])
    assert invalid_only["first_report_date"] is None and invalid_only["report_dates"] == 0
    assert invalid_only["rows_without_valid_report_date"] == 5


def test_classiqueue_exports_ongoing_class_one_groups_as_safe_csv(tmp_path, capsys):
    import csv as _csv
    import io as _io
    from recallradar import cli

    path = tmp_path / "h.csv"
    fields = ["recall_number", "report_date", "recall_initiation_date", "classification", "product_type",
              "recalling_firm", "reason_for_recall", "status", "source_endpoint"]
    base = {"report_date": "20261216", "recall_initiation_date": "20261101", "classification": "Class I",
            "product_type": "Food", "recalling_firm": "=cmd", "reason_for_recall": "Listeria, possible",
            "status": "Ongoing", "source_endpoint": "food"}
    rows = [{**base, "recall_number": "F-1"}, {**base, "recall_number": "F-2"},
            {**base, "recall_number": "F-3", "status": "Terminated"}, {**base, "recall_number": "F-4", "classification": "Class II"}]
    with path.open("w", newline="") as fh:
        w = _csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    assert cli.main(["classiqueue", "--csv"], archive=path) == 0
    out = list(_csv.DictReader(_io.StringIO(capsys.readouterr().out)))
    assert len(out) == 1 and out[0]["records"] == "2" and out[0]["firm"] == "'=cmd"
    assert out[0]["reason_excerpt"] == "Listeria, possible"


def test_watchlist_matches_whole_words_in_firm_or_reason(tmp_path, capsys):
    path = archive(tmp_path)
    rows = cli.load_archive(path)
    out = cli.watchlist(rows, ["par  health", "milk", "ass", "Sterility", "MILK", " "])
    assert [(r["term"], r["records"], r["class_i"]) for r in out] == [
        ("par health", 2, 1), ("milk", 1, 0), ("ass", 0, 0), ("Sterility", 1, 1)]   # "ass" is not "Assurance"
    assert out[0]["recall_numbers"] == ["D-2", "D-1"] and out[0]["latest_report_date"] == "20261105"
    assert cli.main(["watchlist", "milk", "=cmd", "--csv"], path) == 0
    lines = capsys.readouterr().out.splitlines()
    assert lines[1] == "milk,1,0,0,20261103,F-3" and lines[2].startswith("'=cmd,0,")
    assert cli.main(["watchlist", "nothing here"], path) == 0
    assert "no match does not mean no recall" in json.loads(capsys.readouterr().out)["note"]
    assert cli.main(["watchlist", " "], path) == 1


def test_summarize_changes_counts_each_closed_record_once_by_firm():
    rows = [{"recall_number": n, "recalling_firm": f, "product_type": "Drugs"}
            for n, f in [("A", "Acme"), ("B", "Acme"), ("C", "Beta")]]
    ch = lambda n, old, new, field="status": {"seen_on": "2026-12-27", "recall_number": n,
                                              "field": field, "old": old, "new": new}
    out = cli.summarize_changes([ch("A", "Ongoing", "Completed"), ch("A", "Completed", "Terminated"),
                                 ch("B", "Ongoing", "Terminated"), ch("C", "Class II", "Class I", "classification"),
                                 ch("Z", "Ongoing", "Terminated")], rows)
    assert out["closures"] == {"records": 3, "firms": 1,
                               "top": [{"firm": "Acme", "records": 2}, {"firm": "not in archive", "records": 1}]}


def test_year_summary_splits_years_and_shows_date_range(tmp_path, capsys):
    import json

    from recallradar import cli

    def row(date, cls="Class II", status="Ongoing", firm="Acme"):
        return {"report_date": date, "classification": cls, "status": status, "recalling_firm": firm}
    out = cli.year_summary([row("20261209", "Class I"), row("20261216", status="Terminated", firm="ACME "),
                            row("20270106", firm="Other"), row(""), row("bad")])
    assert out == [
        {"year": "2026", "records": 2, "class_i": 1, "ongoing": 1, "firm_names": 1,
         "first_report_date": "2026-12-09", "last_report_date": "2026-12-16"},
        {"year": "2027", "records": 1, "class_i": 0, "ongoing": 1, "firm_names": 1,
         "first_report_date": "2027-01-06", "last_report_date": "2027-01-06"}]
    assert cli.main(["years"], archive=tmp_path / "none.csv") == 1


def test_reported_since_orders_class_one_first_and_includes_the_start_date():
    import datetime as dt

    from recallradar import cli

    def row(number, date, cls):
        return {"recall_number": number, "report_date": date, "classification": cls, "recalling_firm": "=X"}
    out = cli.reported_since([row("A", "20261209", "Class II"), row("B", "20261208", "Class I"),
                              row("C", "20261216", "Class II"), row("D", "20261209", "Class I"),
                              row("E", "bad", "Class I")], dt.date(2026, 12, 9))
    assert [r["recall_number"] for r in out] == ["D", "C", "A"]


def test_archive_integrity_counts_each_problem():
    from recallradar import cli

    def row(number, report="20261209", initiated="20261101", cls="Class I"):
        return {"recall_number": number, "report_date": report, "recall_initiation_date": initiated,
                "classification": cls}
    assert cli.archive_integrity([row("A"), row("B", cls="Class III")])["passed"]
    out = cli.archive_integrity([row("A"), row("A"), row(""), row("C", report="x"), row("D", initiated=""),
                                 row("E", initiated="20261210"), row("F", cls="Class IV"), row("n/a", cls="Not Yet Classified")])
    assert not out["passed"]
    assert {k: v["count"] for k, v in out["checks"].items()} == {
        "missing_recall_number": 2, "duplicate_recall_number": 1, "bad_report_date": 1, "bad_initiation_date": 1,
        "initiated_after_report": 1, "unknown_classification": 1}
    assert not cli.archive_integrity([])["passed"]
