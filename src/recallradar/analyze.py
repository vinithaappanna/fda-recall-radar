"""Pure analysis functions over openFDA enforcement records."""
from __future__ import annotations

import datetime as dt
import re
from collections import Counter

SEVERITY_RANK = {"Class I": 3, "Class II": 2, "Class III": 1}


def parse_report_date(value: str) -> dt.date:
    if not isinstance(value, str) or len(value) != 8 or not value.isascii() or not value.isdigit():
        raise ValueError("expected an eight-digit date (YYYYMMDD)")
    return dt.datetime.strptime(value, "%Y%m%d").date()


def severity_rank(classification: str) -> int:
    """Higher means more severe; unknown classifications rank 0."""
    return SEVERITY_RANK.get(classification, 0)


def unnumbered(number: str | None) -> bool:
    """True when a record has no usable recall number. openFDA sends "N/A" for
    records that have not been given one, and several of those are different
    recalls, so they must not share a key."""
    return (number or "").strip().upper() in ("", "N/A")


def dedupe_by_recall_number(records: list[dict]) -> list[dict]:
    """Keep the first record per recall_number; records without one are kept."""
    seen: set[str] = set()
    out: list[dict] = []
    for rec in records:
        key = rec.get("recall_number")
        if not unnumbered(key):
            if key in seen:
                continue
            seen.add(key)
        out.append(rec)
    return out


def firm_key(name: str) -> str:
    """Comparison key for a firm name: ignores case, commas, periods and extra
    spaces only. Legal suffixes and other words are kept, so "Acme Inc" and
    "Acme LLC" stay separate."""
    return " ".join(re.sub(r"[.,]", " ", name.casefold()).split())


def canonicalize_firm_names(records: list[dict], reference: list[dict]) -> tuple[list[dict], int]:
    """Copies of `records` with each firm name replaced by the most common
    spelling in `reference` that has the same firm_key (ties: first
    alphabetically). Returns the copies and how many records changed. Missing
    names are left as they are; inputs are not modified."""
    spellings: dict[str, Counter] = {}
    for rec in reference:
        name = rec.get("recalling_firm") or ""
        if firm_key(name):
            spellings.setdefault(firm_key(name), Counter())[name] += 1
    best = {k: min(c, key=lambda n: (-c[n], n)) for k, c in spellings.items()}
    out, changed = [], 0
    for rec in records:
        name = rec.get("recalling_firm") or ""
        new = best.get(firm_key(name), name)
        changed += new != name
        out.append({**rec, "recalling_firm": new} if new != name else dict(rec))
    return out, changed


def classification_counts(records: list[dict]) -> Counter:
    return Counter(rec.get("classification", "Unknown") for rec in records)


def product_type_counts(records: list[dict]) -> Counter:
    return Counter(rec.get("product_type", "Unknown") for rec in records)


def top_firms(records: list[dict], n: int = 10) -> list[tuple[str, int]]:
    return Counter(rec.get("recalling_firm", "Unknown") for rec in records).most_common(n)


def recalls_by_day(records: list[dict]) -> list[tuple[dt.date, int]]:
    counts: Counter = Counter()
    for rec in records:
        try:
            counts[parse_report_date(rec.get("report_date"))] += 1
        except ValueError:
            continue
    return sorted(counts.items())


def daily_series(records: list[dict], start: dt.date, end: dt.date) -> list[tuple[dt.date, int]]:
    """Recall counts for every day in [start, end], with explicit zeros.

    Days without recalls are missing from the source data, not zero - fill
    them so charts show the real window instead of only active days.
    """
    counts = dict(recalls_by_day(records))
    series = []
    day = start
    while day <= end:
        series.append((day, counts.get(day, 0)))
        day += dt.timedelta(days=1)
    return series


def most_severe(records: list[dict], n: int = 5) -> list[dict]:
    """Most severe records: Class I first, ties broken by newest report date.
    Records with the same class, report date, firm and reason text show once,
    with `same_text_records` saying how many there are, so one repeated notice
    does not fill the list."""
    def key(rec: dict):
        try:
            d = parse_report_date(rec.get("report_date", "19000101"))
        except ValueError:
            d = dt.date(1900, 1, 1)
        return (severity_rank(rec.get("classification", "")), d)

    out: dict[tuple, dict] = {}
    for rec in sorted(records, key=key, reverse=True):
        reason = " ".join((rec.get("reason_for_recall") or "").casefold().split())
        # records without a reason are never treated as the same notice
        same = (rec.get("classification"), rec.get("report_date"), rec.get("recalling_firm"), reason) if reason else (id(rec),)
        if same in out:
            out[same]["same_text_records"] += 1
        else:
            out[same] = {**rec, "same_text_records": 1}
    return list(out.values())[:n]


def summarize(records: list[dict]) -> dict:
    by_day = recalls_by_day(records)
    endpoint_days: dict[str, set[dt.date]] = {}
    for record in records:
        try:
            day = parse_report_date(record.get("report_date") or "")
        except ValueError:
            continue
        endpoint = record.get("source_endpoint") or "Unknown"
        endpoint_days.setdefault(endpoint, set()).add(day)
    return {
        "total": len(records),
        "by_source_endpoint": dict(Counter(rec.get("source_endpoint") or "Unknown" for rec in records)),
        "latest_report_date_by_source_endpoint": {ep: max(days) for ep, days in endpoint_days.items()},
        "report_date_count_by_source_endpoint": {ep: len(days) for ep, days in endpoint_days.items()},
        "by_classification": dict(classification_counts(records)),
        "by_product_type": dict(product_type_counts(records)),
        "top_firms": top_firms(records),
        "days_with_recalls": len(by_day),
        "undated_records": len(records) - sum(n for _, n in by_day),
        "first_day": by_day[0][0] if by_day else None,
        "last_day": by_day[-1][0] if by_day else None,
    }


def backfill_fields(existing: dict, fresh: dict, fields: list[str]) -> bool:
    """Fill blank fields on an archived record from a fresh fetch.

    Returns True when anything changed. Existing values always win - this
    only enriches records archived before a field was tracked.
    """
    changed = False
    for name in fields:
        if not existing.get(name) and fresh.get(name):
            existing[name] = fresh[name]
            changed = True
    return changed



def backfill_initiation_date(existing: dict, fresh: dict) -> bool:
    """Fill an empty archive date only when it can support a valid reporting lag."""
    try:
        initiated = parse_report_date(fresh.get("recall_initiation_date"))
        reported = parse_report_date(existing.get("report_date"))
    except ValueError:
        return False
    return initiated <= reported and backfill_fields(existing, fresh, ["recall_initiation_date"])


def refresh_fields(existing: dict, fresh: dict, fields: list[str]) -> list[dict]:
    """Update archived fields that FDA has since changed (status Ongoing -> Completed, a
    reclassification). Unlike backfill_fields, a non-blank fresh value replaces a different
    archived one; a blank fresh value never erases anything. Returns one change record per
    field changed ({field, old, new}) so every overwrite is logged, not silent."""
    changes = []
    for name in fields:
        new = (fresh.get(name) or "").strip()
        old = existing.get(name, "")
        if new and new != old:
            existing[name] = new
            changes.append({"field": name, "old": old, "new": new})
    return changes


def reporting_lag_days(records: list[dict]) -> list[int]:
    """Days from recall initiation to the enforcement report, per record.

    Records missing either date, with unparseable dates, or with the report
    dated before the initiation (source-data noise) are skipped.
    """
    lags = []
    for rec in records:
        raw_init, raw_rep = rec.get("recall_initiation_date"), rec.get("report_date")
        if not raw_init or not raw_rep:
            continue
        try:
            lag = (parse_report_date(raw_rep) - parse_report_date(raw_init)).days
        except ValueError:
            continue
        if lag >= 0:
            lags.append(lag)
    return lags


def lag_summary(records: list[dict]) -> dict:
    """Median/p90/max reporting lag over records that have both dates."""
    lags = sorted(reporting_lag_days(records))
    if not lags:
        return {"count": 0, "median": None, "p90": None, "max": None}
    mid = len(lags) // 2
    median = lags[mid] if len(lags) % 2 else (lags[mid - 1] + lags[mid]) / 2
    p90 = lags[min(len(lags) - 1, int(len(lags) * 0.9))]
    return {"count": len(lags), "median": median, "p90": p90, "max": lags[-1]}


def lag_by_classification(records: list[dict]) -> dict[str, dict]:
    """Reporting-lag summary per classification (Class I/II/III/Unknown).

    Shows whether the most severe recalls reach the enforcement report
    faster or slower than the rest.
    """
    groups: dict[str, list[dict]] = {}
    for rec in records:
        groups.setdefault(rec.get("classification") or "Unknown", []).append(rec)
    return {cls: lag_summary(recs) for cls, recs in groups.items()
            if lag_summary(recs)["count"]}


def repeat_recallers(records: list[dict], min_recalls: int = 3, n: int = 5) -> list[dict]:
    """Named firms with several recall records, not necessarily events.

    Blank firm names cannot establish a repeat and are excluded. Ties break
    on Class I record count, then name.
    """
    firms: dict[str, dict] = {}
    for rec in records:
        name = rec.get("recalling_firm")
        if not isinstance(name, str) or not (name := name.strip()):
            continue
        f = firms.setdefault(name, {"firm": name, "recalls": 0, "class_i": 0})
        f["recalls"] += 1
        f["class_i"] += rec.get("classification") == "Class I"
    out = [f for f in firms.values() if f["recalls"] >= min_recalls]
    return sorted(out, key=lambda f: (-f["recalls"], -f["class_i"], f["firm"]))[:n]


def severity_by_product(records: list[dict]) -> dict[str, dict[str, int]]:
    """Count every record by product type, including unrecognized classifications."""
    out: dict[str, dict[str, int]] = {}
    for rec in records:
        row = out.setdefault(rec.get("product_type") or "Unknown",
                             {"Class I": 0, "Class II": 0, "Class III": 0, "Other or unclassified": 0})
        cls = rec.get("classification")
        bucket = cls if cls in SEVERITY_RANK else "Other or unclassified"
        row[bucket] += 1
    return out


def status_breakdown(records: list[dict]) -> list[tuple[str, int, float]]:
    """(status, count, share) for recall status (Ongoing, Completed,
    Terminated...), largest first. Shows how much of the window is still open."""
    counts = Counter(rec.get("status") or "Unknown" for rec in records)
    total = sum(counts.values())
    return [(st, n, n / total) for st, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))]


def weekly_counts(records: list[dict]) -> list[dict]:
    """Recalls per ISO week (Monday start) with Class I counts, oldest first.
    Records with a missing or unparseable report_date are skipped."""
    weeks: dict[dt.date, dict] = {}
    for rec in records:
        try:
            day = parse_report_date(rec.get("report_date") or "")
        except ValueError:
            continue
        monday = day - dt.timedelta(days=day.weekday())
        w = weeks.setdefault(monday, {"week_start": monday, "recalls": 0, "class_i": 0})
        w["recalls"] += 1
        w["class_i"] += rec.get("classification") == "Class I"
    return [weeks[k] for k in sorted(weeks)]


def weekly_coverage(weeks: list[dict], window_start: dt.date, window_end: dt.date,
                    data_through: dt.date | None = None) -> list[dict]:
    """Every Monday-start week touching the window, with a note on why its
    count may be low. Weeks with no records appear as zero rows. `weeks` is
    weekly_counts output; data_through is the earliest openFDA update date.
    A week with records outside the window is kept and labelled, not dropped."""
    by_start = {w["week_start"]: w for w in weeks}
    monday = window_start - dt.timedelta(days=window_start.weekday())
    mondays = set(by_start)
    while monday <= window_end:
        mondays.add(monday)
        monday += dt.timedelta(days=7)
    out = []
    for monday in sorted(mondays):
        row = by_start.get(monday, {"week_start": monday, "recalls": 0, "class_i": 0})
        sunday = monday + dt.timedelta(days=6)
        notes = []
        if monday < window_start:
            notes.append("starts before the window")
        if sunday > window_end:
            notes.append("runs past the window end")
        if data_through is not None and sunday > data_through:
            notes.append("runs past the openFDA update date")
        if sunday < window_start or monday > window_end:
            notes = ["outside the window"]
        out.append({**row, "coverage_note": "; ".join(notes)})
    return out


def unusual_weeks(records: list[dict], min_weeks: int = 6) -> dict:
    """Flag weeks whose recall count is high or low against the typical week.
    Typical is the median of weekly counts; the band is median +/- 2*sqrt(median),
    a rough Poisson-style band that is a screening heuristic, not a test. The
    first and last weeks may be partial, so both edge weeks are always excluded. Returns no flags
    when there are fewer than `min_weeks` interior weeks."""
    weeks = weekly_counts(records)[1:-1]
    if len(weeks) < min_weeks:
        return {"weeks": len(weeks), "median": None, "band": None, "flagged": []}
    counts = sorted(w["recalls"] for w in weeks)
    mid = len(counts) // 2
    median = counts[mid] if len(counts) % 2 else (counts[mid - 1] + counts[mid]) / 2
    half = 2 * median ** 0.5
    lo, hi = round(median - half, 1), round(median + half, 1)
    flagged = [{"week_start": w["week_start"].isoformat(), "recalls": w["recalls"],
                "direction": "high" if w["recalls"] > hi else "low"}
               for w in weeks if w["recalls"] > hi or w["recalls"] < lo]
    return {"weeks": len(weeks), "median": median, "band": [lo, hi], "flagged": flagged}


REASON_THEMES = [
    ("Contamination / particulate", ("particulate", "contaminat", "foreign", "glass", "metal", "mold", "microbial", "bacteria", "listeria", "salmonella", "e. coli", "growth of pathogens", "clostridium", "thallium", "level of lead", "levels of lead")),
    ("Sterility", ("steril", "endotoxin", "lack of assurance")),
    ("Manufacturing practice (CGMP)", ("cgmp", "good manufacturing", "manufacturing practice", "processing control", "process control", "not processed")),
    ("Labeling / undeclared allergen", ("label", "undeclared", "allergen", "misbrand", "packag")),
    ("Potency / dissolution / stability", ("potency", "dissolution", "stability", "out of specification", "oos", "subpotent", "superpotent", "impurit")),
    ("Software / cybersecurity", ("software", "cybersecurity", "vulnerab", "firmware", "ssd", "calibration")),
    ("Regulatory clearance", ("510(k)", "clearance", "unapproved", "not approved", "without an approved", "cleared or approved")),
    ("Device defect / performance", ("defective", "defect", "disconnect", "separation", "nonconform", "do not conform", "difficult", "unexpectedly", "performance", "adhesi", "mechanism", "fail", "kits contain", "swell", "valve", "wrong", "may leak", "fracture", "may break", "detach")),
]


# Short acronyms that also sit inside ordinary words ("loose" contains "oos").
_WHOLE_WORD = {"oos": re.compile(r"\boos\b"), "ssd": re.compile(r"\bssds?\b")}


def _has_keyword(word: str, text: str) -> bool:
    pattern = _WHOLE_WORD.get(word)
    return bool(pattern.search(text)) if pattern else word in text


def reason_theme(reason: str) -> str:
    """Keyword heuristic mapping free-text recall reasons to a coarse theme.
    First matching theme wins; unmatched reasons are 'Other'. Illustrative
    grouping for triage, not an FDA taxonomy."""
    text = (reason or "").lower()
    for name, words in REASON_THEMES:
        if any(_has_keyword(w, text) for w in words):
            return name
    return "Other"


def theme_keyword_audit(records: list[dict]) -> list[dict]:
    """For each theme, which keyword made each record match (the first one in
    that theme's list, the same order reason_theme uses), with one example
    reason per keyword. A way to review the heuristic and spot wrong matches.
    Unmatched records are counted under 'Other' with no keyword. Sorted by
    theme order, then records."""
    found: dict[tuple, list] = {}
    for rec in records:
        reason = rec.get("reason_for_recall") or ""
        theme = reason_theme(reason)
        words = dict(REASON_THEMES).get(theme, ())
        word = next((w for w in words if _has_keyword(w, reason.lower())), "")
        cell = found.setdefault((theme, word), [0, reason])
        cell[0] += 1
    order = {name: i for i, (name, _w) in enumerate(REASON_THEMES)}
    return [{"theme": t, "keyword": w, "records": n, "example": example[:160]}
            for (t, w), (n, example) in sorted(found.items(),
                                               key=lambda kv: (order.get(kv[0][0], len(order)), -kv[1][0], kv[0][1]))]


def theme_overlap(records: list[dict]) -> dict:
    """How often a reason matches keywords from more than one theme. reason_theme
    keeps the first match, so these records could have been grouped elsewhere and
    their theme counts depend on list order. Returns the matched and multi-match
    record counts and the most common (chosen, also matched) pairs."""
    matched = multi = 0
    pairs: Counter = Counter()
    for rec in records:
        text = (rec.get("reason_for_recall") or "").lower()
        hits = [name for name, words in REASON_THEMES if any(_has_keyword(w, text) for w in words)]
        if not hits:
            continue
        matched += 1
        if len(hits) > 1:
            multi += 1
            pairs.update((hits[0], other) for other in hits[1:])
    return {"records": len(records), "matched": matched, "multi": multi,
            "pairs": [{"chosen": a, "also": b, "records": n}
                      for (a, b), n in sorted(pairs.items(), key=lambda kv: (-kv[1], kv[0]))[:5]]}


def reason_theme_counts(records: list[dict]) -> list[dict]:
    """Per theme: recalls and Class I recalls, largest first (ties by name)."""
    themes: dict[str, dict] = {}
    for rec in records:
        t = themes.setdefault(reason_theme(rec.get("reason_for_recall", "")),
                              {"theme": "", "recalls": 0, "class_i": 0})
        t["recalls"] += 1
        t["class_i"] += rec.get("classification") == "Class I"
    out = [dict(v, theme=k) for k, v in themes.items()]
    return sorted(out, key=lambda r: (-r["recalls"], r["theme"]))


def themes_by_product(records: list[dict]) -> dict[str, dict[str, int]]:
    """{product_type: {theme: recalls}} using the keyword reason themes.
    Illustrative heuristic; records without a product_type group as 'Unknown'."""
    out: dict[str, dict[str, int]] = {}
    for rec in records:
        row = out.setdefault(rec.get("product_type") or "Unknown", {})
        t = reason_theme(rec.get("reason_for_recall", ""))
        row[t] = row.get(t, 0) + 1
    return out


def top_firms_by_product(records: list[dict], n: int = 3) -> dict[str, list[tuple[str, int, int]]]:
    """{product_type: [(firm, recalls, class_i)]}, top `n` firms per product
    area. Ties break on Class I count, then firm name. Useful for supplier-risk
    review of one area (for example device makers) rather than all recalls."""
    areas: dict[str, dict[str, list[int]]] = {}
    for rec in records:
        firm = rec.get("recalling_firm") or "Unknown"
        c = areas.setdefault(rec.get("product_type") or "Unknown", {}).setdefault(firm, [0, 0])
        c[0] += 1
        c[1] += rec.get("classification") == "Class I"
    return {area: [(f, c[0], c[1]) for f, c in sorted(firms.items(),
                                                       key=lambda kv: (-kv[1][0], -kv[1][1], kv[0]))[:max(n, 0)]]
            for area, firms in areas.items()}


def open_recall_age(records: list[dict], today: dt.date, long_open_days: int = 90) -> list[dict]:
    """Age in days since initiation of still-open recalls (status Ongoing),
    per classification: count, median, oldest and how many are open longer than
    `long_open_days` (strictly greater). Records missing an
    initiation date, with an unparseable one, or dated after `today` are
    left out of the age figures but stay in all_open_records. Classes in Class I, II, III order, then others by name."""
    ages: dict[str, list[int]] = {}
    totals: Counter = Counter()
    for rec in records:
        if (rec.get("status") or "").strip().casefold() != "ongoing":
            continue
        cls = rec.get("classification") or "Unknown"
        totals[cls] += 1
        try:
            age = (today - parse_report_date(rec.get("recall_initiation_date") or "")).days
        except ValueError:
            continue
        if age >= 0:
            ages.setdefault(cls, []).append(age)
    order = {"Class I": 0, "Class II": 1, "Class III": 2}
    out = []
    for cls in sorted(totals, key=lambda c: (order.get(c, 3), c)):
        a = sorted(ages.get(cls, []))
        mid = len(a) // 2
        median = (a[mid] if len(a) % 2 else (a[mid - 1] + a[mid]) / 2) if a else None
        out.append({"classification": cls, "open": len(a), "all_open_records": totals[cls], "median_age_days": median, "oldest_days": a[-1] if a else None,
                    "long_open": sum(1 for x in a if x > long_open_days) if a else None})
    return out


def class_one_share_by_month(records: list[dict], min_recalls: int = 10) -> list[dict]:
    """Share of recalls that are Class I (the most serious classification) per
    report month, oldest first. Months with fewer than min_recalls records are
    skipped as too small to read a share from. Records with a missing or bad
    report date are skipped."""
    months: dict[str, list[int]] = {}
    for rec in records:
        try:
            d = parse_report_date(rec.get("report_date") or "")
        except ValueError:
            continue
        m = months.setdefault(f"{d:%Y-%m}", [0, 0])
        m[0] += 1
        m[1] += rec.get("classification") == "Class I"
    return [{"month": k, "recalls": n, "class_i": c, "share": c / n}
            for k, (n, c) in sorted(months.items()) if n >= min_recalls]


def themes_by_month(records: list[dict], top: int = 4) -> dict:
    """Recall counts per report month for the `top` most common reason themes
    overall (everything else is folded into 'Other themes'). Returns
    {"themes": [...], "months": [{"month", "counts": {theme: n}}]}, months
    oldest first. Records without a parseable report date are skipped."""
    per: dict[str, dict[str, int]] = {}
    overall: dict[str, int] = {}
    for rec in records:
        try:
            d = parse_report_date(rec.get("report_date") or "")
        except ValueError:
            continue
        t = reason_theme(rec.get("reason_for_recall", ""))
        overall[t] = overall.get(t, 0) + 1
        m = per.setdefault(f"{d:%Y-%m}", {})
        m[t] = m.get(t, 0) + 1
    keep = [t for t, _ in sorted(overall.items(), key=lambda kv: (-kv[1], kv[0]))[:top]]
    months = []
    for month in sorted(per):
        counts = {t: per[month].get(t, 0) for t in keep}
        counts["Other themes"] = sum(n for t, n in per[month].items() if t not in keep)
        months.append({"month": month, "counts": counts})
    return {"themes": keep + (["Other themes"] if keep else []), "months": months}


def data_quality_notes(records: list[dict]) -> dict:
    """Counts of source-data oddities so readers know how much to trust the
    date-based sections: missing or unparseable initiation/report dates,
    reports dated before initiation, and missing classification."""
    out = {"records": len(records), "missing_initiation": 0, "bad_dates": 0,
           "report_before_initiation": 0, "missing_classification": 0}
    for rec in records:
        if not rec.get("classification"):
            out["missing_classification"] += 1
        init, rep = rec.get("recall_initiation_date"), rec.get("report_date")
        if not init:
            out["missing_initiation"] += 1
        try:
            d_init = parse_report_date(init) if init else None
            d_rep = parse_report_date(rep or "")
        except ValueError:
            out["bad_dates"] += 1
            continue
        if d_init and d_rep < d_init:
            out["report_before_initiation"] += 1
    return out


def firm_concentration(records: list[dict], top: int = 5) -> dict:
    """How concentrated recalls are among firms: distinct firms, and the share
    of recalls (and of Class I recalls) from the `top` firms with the most
    recalls. A high share means a few recalling firms drive the window.
    Missing firm names count as 'Unknown'. Ties break on name."""
    counts: dict[str, list[int]] = {}
    for rec in records:
        c = counts.setdefault(rec.get("recalling_firm") or "Unknown", [0, 0])
        c[0] += 1
        c[1] += rec.get("classification") == "Class I"
    total = sum(c[0] for c in counts.values())
    total_i = sum(c[1] for c in counts.values())
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1][0], kv[0]))[:top]
    return {"firms": len(counts), "recalls": total, "top": top,
            "top_share": sum(c[0] for _f, c in ranked) / total if total else 0.0,
            "top_class_i_share": sum(c[1] for _f, c in ranked) / total_i if total_i else 0.0,
            "top_firms": [(f, c[0]) for f, c in ranked]}


def oldest_open_recalls(records: list[dict], today: dt.date, n: int = 5) -> list[dict]:
    """The n oldest still-open (status Ongoing) recalls: firm, class,
    initiation date and age in days. Records missing or with unparseable
    initiation dates, or dated after today, are skipped. A long-open recall is
    worth attention, especially a Class I."""
    out = []
    for rec in records:
        if (rec.get("status") or "").strip().casefold() != "ongoing":
            continue
        try:
            started = parse_report_date(rec.get("recall_initiation_date") or "")
        except ValueError:
            continue
        age = (today - started).days
        if age < 0:
            continue
        out.append({"firm": rec.get("recalling_firm") or "Unknown",
                    "classification": rec.get("classification") or "Unknown",
                    "initiation_date": started.isoformat(), "age_days": age,
                    "recall_number": rec.get("recall_number") or "(none)"})
    out.sort(key=lambda r: (-r["age_days"], r["firm"]))
    return out[:n]


def class_one_open_notices(records: list[dict], today: dt.date, n: int = 10) -> dict:
    """Ongoing Class I records grouped where firm, reason text, report date and
    product type match (a heuristic, not an FDA event id), longest open first.
    A group's age runs from its earliest usable initiation date; groups with
    none come last with age None. Records without a reason stay ungrouped."""
    groups: dict[tuple, dict] = {}
    total = 0
    for rec in records:
        if rec.get("classification") != "Class I" or (rec.get("status") or "").strip().casefold() != "ongoing":
            continue
        total += 1
        firm = rec.get("recalling_firm") or "Unknown"
        reason = " ".join((rec.get("reason_for_recall") or "").split())
        ptype = rec.get("product_type") or "Unknown"
        key = (firm.casefold(), reason.casefold(), rec.get("report_date"), ptype) if reason else (id(rec),)
        row = groups.setdefault(key, {"firm": firm, "product_type": ptype, "report_date": rec.get("report_date") or "",
                                      "records": 0, "age_days": None, "reason": reason[:90]})
        row["records"] += 1
        try:
            age = (today - parse_report_date(rec.get("recall_initiation_date") or "")).days
        except ValueError:
            continue
        if age >= 0 and (row["age_days"] is None or age > row["age_days"]):
            row["age_days"] = age
    rows = sorted(groups.values(), key=lambda r: (r["age_days"] is None, -(r["age_days"] or 0), r["firm"], r["reason"]))
    return {"records": total, "groups": len(rows), "rows": rows[:n]}


_NATIONWIDE = re.compile(r"\bnation[\s-]*wide\b", re.IGNORECASE)
_NOT_NATIONWIDE = re.compile(r"\bnot\s+(?:\w+\s+)?nation[\s-]*wide\b", re.IGNORECASE)


def distribution_wording(records: list[dict]) -> list[dict]:
    """Per classification, how many records' distribution text says
    "nationwide", says something else, or is blank. A text match only: wording
    without "nationwide" can still list most states or describe online sales,
    so it does not mean distribution was limited."""
    rows: dict[str, dict] = {}
    for rec in records:
        cls = rec.get("classification") or "Unknown"
        row = rows.setdefault(cls, {"classification": cls, "records": 0, "nationwide": 0, "other": 0, "blank": 0})
        row["records"] += 1
        text = (rec.get("distribution_pattern") or "").strip()
        if not text:
            row["blank"] += 1
        elif _NATIONWIDE.search(text) and not _NOT_NATIONWIDE.search(text):
            row["nationwide"] += 1
        else:
            row["other"] += 1
    order = {"Class I": 0, "Class II": 1, "Class III": 2}
    return sorted(rows.values(), key=lambda r: (order.get(r["classification"], 3), r["classification"]))


def state_mentions(records: list[dict], code: str = "NJ", name: str = "New Jersey") -> dict:
    """Per classification, how many records' distribution text says
    "nationwide", names the state without saying that, does neither, or is
    blank. The two-letter code must appear in capitals as its own word; the
    state name matches in any case. A text match only: "neither" does not show
    the product stayed out of the state, and a named state does not show how
    much went there. Also lists the Class I records that name it."""
    pattern = re.compile(rf"(?<![A-Za-z]){re.escape(code)}(?![A-Za-z])|(?i:\b{re.escape(name)}\b)")
    rows: dict[str, dict] = {}
    class_one = []
    for rec in records:
        cls = rec.get("classification") or "Unknown"
        row = rows.setdefault(cls, {"classification": cls, "records": 0, "nationwide": 0, "named": 0,
                                    "neither": 0, "blank": 0})
        row["records"] += 1
        text = (rec.get("distribution_pattern") or "").strip()
        if not text:
            row["blank"] += 1
        elif _NATIONWIDE.search(text) and not _NOT_NATIONWIDE.search(text):
            row["nationwide"] += 1
        elif pattern.search(text):
            row["named"] += 1
            if cls == "Class I":
                class_one.append({"recall_number": rec.get("recall_number") or "no number",
                                  "firm": rec.get("recalling_firm") or "Unknown",
                                  "product_type": rec.get("product_type") or "Unknown"})
        else:
            row["neither"] += 1
    order = {"Class I": 0, "Class II": 1, "Class III": 2}
    return {"code": code, "name": name,
            "rows": sorted(rows.values(), key=lambda r: (order.get(r["classification"], 3), r["classification"])),
            "class_one": sorted(class_one, key=lambda r: (r["firm"], r["recall_number"]))}


def state_reach_class_one(records: list[dict], code: str = "NJ", name: str = "New Jersey") -> list[dict]:
    """One row per Class I record whose distribution text says "nationwide" or
    names the state, for a follow-up list, newest report first. The same text
    match as state_mentions, so a record left off may still have reached the
    state. Values that a spreadsheet could read as a formula are prefixed with
    an apostrophe."""
    def safe(value) -> str:
        text = " ".join(str(value or "").split())
        return "'" + text if text.startswith(("=", "+", "-", "@")) else text

    out = []
    for rec in records:
        if rec.get("classification") != "Class I":
            continue
        counts = state_mentions([rec], code, name)["rows"][0]
        if not (counts["nationwide"] or counts["named"]):
            continue
        out.append({"recall_number": safe(rec.get("recall_number")), "report_date": safe(rec.get("report_date")),
                    "recall_initiation_date": safe(rec.get("recall_initiation_date")),
                    "status": safe(rec.get("status")), "product_type": safe(rec.get("product_type")),
                    "recalling_firm": safe(rec.get("recalling_firm")),
                    "match": "nationwide" if counts["nationwide"] else f"names {code}",
                    "reason_for_recall": safe(rec.get("reason_for_recall"))})
    out.sort(key=lambda r: (r["recalling_firm"], r["recall_number"]))
    out.sort(key=lambda r: r["report_date"], reverse=True)
    return out


def latest_date_change(records: list[dict]) -> dict:
    """Record counts per (product type, classification) on the latest report
    date in the sample against the report date before it. Returns {} with
    fewer than two valid report dates. Counts are records, not recall events."""
    by_date: dict[dt.date, Counter] = {}
    firms: dict[tuple, Counter] = {}
    for rec in records:
        try:
            day = parse_report_date(rec.get("report_date") or "")
        except ValueError:
            continue
        key = (rec.get("product_type") or "Unknown", rec.get("classification") or "Unknown")
        by_date.setdefault(day, Counter())[key] += 1
        name = firm_key(rec.get("recalling_firm") or "")
        if name:                                  # blank firm names are not one firm
            firms.setdefault((day, key), Counter())[name] += 1
    if len(by_date) < 2:
        return {}
    previous, latest = sorted(by_date)[-2:]
    keys = sorted(set(by_date[latest]) | set(by_date[previous]))
    return {"latest": latest, "previous": previous,
            "rows": [{"product_type": p, "classification": c, "latest": by_date[latest][p, c],
                      "previous": by_date[previous][p, c],
                      "largest_firm_latest": max(firms.get((latest, (p, c)), Counter()).values(), default=0)}
                     for p, c in keys]}


def lag_by_product_type(records: list[dict]) -> dict[str, dict]:
    """Reporting-lag summary per product type (Drugs, Devices, Food, ...).
    Shows which product areas take longest to reach the enforcement report.
    Product types with no usable lag are omitted."""
    groups: dict[str, list[dict]] = {}
    for rec in records:
        groups.setdefault(rec.get("product_type") or "Unknown", []).append(rec)
    out = {}
    for ptype, recs in groups.items():
        summ = lag_summary(recs)
        if summ["count"]:
            out[ptype] = summ
    return out


def slowest_reported(records: list[dict], n: int = 5) -> list[dict]:
    """The n recalls with the longest initiation-to-report lag (same date
    rules as reporting_lag_days: missing, unparseable or negative lags are
    skipped). Ties break by firm then recall number."""
    out = []
    for rec in records:
        try:
            lag = (parse_report_date(rec.get("report_date") or "")
                   - parse_report_date(rec.get("recall_initiation_date") or "")).days
        except ValueError:
            continue
        if lag < 0:
            continue
        out.append({"recall_number": rec.get("recall_number") or "(none)",
                    "firm": rec.get("recalling_firm") or "Unknown",
                    "classification": rec.get("classification") or "Unknown",
                    "lag_days": lag})
    out.sort(key=lambda r: (-r["lag_days"], r["firm"], r["recall_number"]))
    return out[:n]


LAG_BUCKETS = [("0-14 days", 0, 14), ("15-30 days", 15, 30), ("31-60 days", 31, 60),
               ("61-90 days", 61, 90), ("over 90 days", 91, None)]


def lag_distribution(records: list[dict]) -> list[dict]:
    """Recalls per initiation-to-report lag bucket with share of recalls that
    have a usable lag (same date rules as reporting_lag_days). Buckets are
    fixed so reports stay comparable; empty buckets are kept at 0."""
    lags = reporting_lag_days(records)
    out = []
    for label, lo, hi in LAG_BUCKETS:
        n = sum(1 for lag in lags if lag >= lo and (hi is None or lag <= hi))
        out.append({"bucket": label, "recalls": n, "share": round(n / len(lags), 4) if lags else 0.0})
    return out


def class_mix_by_firm(records: list[dict], min_recalls: int = 3, n: int = 5) -> list[dict]:
    """Firms with at least min_recalls recalls, ranked by Class I share (ties
    by recall count, then name): recalls, Class I count and share. Small
    counts make shares noisy, hence the floor; informational only."""
    agg: dict[str, dict] = {}
    for rec in records:
        a = agg.setdefault(rec.get("recalling_firm") or "Unknown", {"recalls": 0, "class_i": 0})
        a["recalls"] += 1
        a["class_i"] += rec.get("classification") == "Class I"
    out = [{"firm": f, "recalls": a["recalls"], "class_i": a["class_i"],
            "class_i_share": round(a["class_i"] / a["recalls"], 4)}
           for f, a in agg.items() if a["recalls"] >= min_recalls and a["class_i"]]
    out.sort(key=lambda r: (-r["class_i_share"], -r["recalls"], r["firm"]))
    return out[:n]


def report_date_gaps(records: list[dict], n: int = 3) -> dict:
    """Report-date gaps and peak date concentration in the retrieved records.

    One report date can carry many records, which are not distinct events.
    This describes the sample, not openFDA's publication schedule.
    """
    counts = Counter()
    for rec in records:
        try:
            counts[parse_report_date(rec.get("report_date") or "")] += 1
        except ValueError:
            pass
    days = sorted(counts)
    gaps = [{"from": a.isoformat(), "to": b.isoformat(), "days": (b - a).days}
            for a, b in zip(days, days[1:])]
    sizes = sorted(g["days"] for g in gaps)
    median = None
    if sizes:
        mid = len(sizes) // 2
        median = sizes[mid] if len(sizes) % 2 else (sizes[mid - 1] + sizes[mid]) / 2
    longest = sorted(gaps, key=lambda g: (-g["days"], g["from"]))[:n]
    total = sum(counts.values())
    peak = min(days, key=lambda day: (-counts[day], day)) if days else None
    span = (days[-1] - days[0]).days + 1 if days else 0
    return {"report_dates": len(days), "days_without_retrieved_records_within_span": span - len(days),
            "median_gap_days": median, "longest": longest,
            "dated_records": total, "peak_date": peak.isoformat() if peak else None,
            "peak_records": counts[peak] if peak else 0}


def lag_by_report_month(records: list[dict], min_recalls: int = 10) -> list[dict]:
    """Median reporting lag (days from initiation to enforcement report) per
    report month, oldest first. Months with fewer than min_recalls usable
    lags are skipped. records in this limited sample appear to arrive in batches (not confirmed as openFDA practice), so a month's lag mostly
    reflects what was published when; informational only."""
    by_month: dict[str, list[int]] = {}
    dated_by_month: Counter = Counter()
    for rec in records:
        try:
            rep = parse_report_date(rec.get("report_date") or "")
        except ValueError:
            continue
        month = rep.strftime("%Y-%m")
        dated_by_month[month] += 1
        try:
            lag = (rep - parse_report_date(rec.get("recall_initiation_date") or "")).days
        except ValueError:
            continue
        if lag >= 0:
            by_month.setdefault(month, []).append(lag)
    out = []
    for month in sorted(by_month):
        lags = sorted(by_month[month])
        if len(lags) < min_recalls:
            continue
        mid = len(lags) // 2
        median = lags[mid] if len(lags) % 2 else (lags[mid - 1] + lags[mid]) / 2
        out.append({"month": month, "recalls": len(lags), "all_dated_records": dated_by_month[month], "median_lag": median})
    return out


def archive_by_report_month(history: list[dict]) -> list[dict]:
    """Archived recalls per report month (whole archive, not the rolling
    window), with Class I counts and shares, oldest first. The archive only
    holds what this project has fetched since it started, so early months are
    partial: read it as coverage, not a historical series."""
    months: dict[str, dict] = {}
    for rec in history:
        try:
            m = parse_report_date(rec.get("report_date") or "").strftime("%Y-%m")
        except ValueError:
            continue
        a = months.setdefault(m, {"recalls": 0, "class_i": 0})
        a["recalls"] += 1
        a["class_i"] += rec.get("classification") == "Class I"
    return [{"month": m, "recalls": a["recalls"], "class_i": a["class_i"],
             "class_i_share": round(a["class_i"] / a["recalls"], 4)} for m, a in sorted(months.items())]


def older_closure_by_class(history: list[dict], before: dt.date) -> list[dict]:
    """Archived records reported before `before`, per classification: how many
    are no longer marked Ongoing, with a 95% Wilson interval. Status is the
    last one seen. Records are not recall events, so many can close together."""
    cells: dict[str, list[int]] = {}
    for rec in history:
        try:
            reported = parse_report_date(rec.get("report_date"))
        except ValueError:
            continue
        status = (rec.get("status") or "").strip()
        if reported >= before or not status:
            continue
        cell = cells.setdefault(rec.get("classification") or "Unknown", [0, 0])
        cell[0] += 1
        cell[1] += status != "Ongoing"
    out = []
    for name in sorted(cells, key=lambda c: (-severity_rank(c), c)):
        total, closed = cells[name]
        low, high = wilson_interval(closed, total)
        out.append({"classification": name, "records": total, "closed": closed,
                    "share": closed / total, "low": low, "high": high})
    return out


def status_by_classification(records: list[dict]) -> list[dict]:
    """Per classification: recalls, how many are still Ongoing and the ongoing
    share among all records. Count missing status explicitly. Missing classifications
    are grouped as "Unknown". Ordered
    Class I, II, III, then others alphabetically."""
    tally: dict[str, list[int]] = {}
    for rec in records:
        cls = rec.get("classification") or "Unknown"
        row = tally.setdefault(cls, [0, 0, 0])
        row[0] += 1
        status = (rec.get("status") or "").strip().casefold()
        row[1] += status == "ongoing"
        row[2] += not status or status == "unknown"
    order = {"Class I": 0, "Class II": 1, "Class III": 2}
    return [{"classification": c, "recalls": n, "ongoing": o, "unknown_status": u, "ongoing_share": round(o / n, 4)}
            for c, (n, o, u) in sorted(tally.items(), key=lambda kv: (order.get(kv[0], 3), kv[0]))]


def firm_month_recurrence(history: list[dict], n: int = 5) -> dict:
    """Firms appearing in the archive in two or more distinct report months.
    Returns how many firms recalled at all, how many recurred, and the top n
    recurring firms by months then recalls. Firm names are matched after
    trimming and upper-casing only (no fuzzy matching), and the archive only
    spans the period since this project started, so recurrence is a lower bound."""
    firms: dict[str, dict] = {}
    for rec in history:
        name = (rec.get("recalling_firm") or "").strip().upper()
        month = str(rec.get("report_date") or "")[:6]
        if not name or len(month) != 6 or not month.isdigit():
            continue
        f = firms.setdefault(name, {"recalls": 0, "months": set()})
        f["recalls"] += 1
        f["months"].add(month)
    repeat = [(k, v) for k, v in firms.items() if len(v["months"]) >= 2]
    repeat.sort(key=lambda kv: (-len(kv[1]["months"]), -kv[1]["recalls"], kv[0]))
    return {"firms": len(firms), "repeat_firms": len(repeat),
            "top": [{"firm": k, "months": len(v["months"]), "recalls": v["recalls"]} for k, v in repeat[:n]]}


def wilson_interval(successes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Wilson score interval for a proportion; (0.0, 0.0) when n is 0."""
    if n <= 0:
        return (0.0, 0.0)
    p = successes / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / denom
    return (round(max(0.0, centre - half), 4), round(min(1.0, centre + half), 4))


def theme_class_i_intervals(records: list[dict], min_recalls: int = 10) -> list[dict]:
    """Class I share per reason theme with a 95% Wilson interval. Themes with
    fewer than min_recalls recalls are skipped (an interval on a handful of
    recalls says little). Sorted by share, then recalls, then name."""
    out = []
    for row in reason_theme_counts(records):
        if row["recalls"] < min_recalls:
            continue
        lo, hi = wilson_interval(row["class_i"], row["recalls"])
        out.append({"theme": row["theme"], "recalls": row["recalls"], "class_i": row["class_i"],
                    "share": round(row["class_i"] / row["recalls"], 4), "low": lo, "high": hi})
    return sorted(out, key=lambda r: (-r["share"], -r["recalls"], r["theme"]))


def open_age_by_product_type(records: list[dict], today: dt.date, long_open_days: int = 90) -> list[dict]:
    """Still-open (Ongoing) recalls per product type: count, median age in days
    since initiation, oldest, and how many are open longer than long_open_days.
    Same date rules as open_recall_age (missing, unparseable or future initiation
    dates are skipped). Largest total ongoing count first, ties by name. Open means FDA
    has not terminated the recall, not that product is still on shelves."""
    ages: dict[str, list[int]] = {}
    totals: Counter = Counter()
    for rec in records:
        if (rec.get("status") or "").strip().casefold() != "ongoing":
            continue
        ptype = rec.get("product_type") or "Unknown"
        totals[ptype] += 1
        try:
            age = (today - parse_report_date(rec.get("recall_initiation_date") or "")).days
        except ValueError:
            continue
        if age >= 0:
            ages.setdefault(ptype, []).append(age)
    out = []
    for ptype, total in totals.items():
        a = sorted(ages.get(ptype, []))
        mid = len(a) // 2
        median = (a[mid] if len(a) % 2 else (a[mid - 1] + a[mid]) / 2) if a else None
        out.append({"product_type": ptype, "open": len(a), "all_open_records": total,
                    "median_age_days": median, "oldest_days": a[-1] if a else None,
                    "long_open": sum(n > long_open_days for n in a) if a else None})
    return sorted(out, key=lambda r: (-r["all_open_records"], r["product_type"]))


OPEN_AGE_BUCKETS = (("0-30 days", 0, 30), ("31-60 days", 31, 60), ("61-90 days", 61, 90),
                    ("91-180 days", 91, 180), ("over 180 days", 181, None))


def open_age_buckets(records: list[dict], today: dt.date) -> dict:
    """Ongoing recall records per age bucket (days since initiation) for each
    product type, with the number left out for a missing, bad or future date."""
    groups: dict[str, list[int]] = {}
    skipped = 0
    for rec in records:
        if (rec.get("status") or "").strip().casefold() != "ongoing":
            continue
        try:
            age = (today - parse_report_date(rec.get("recall_initiation_date") or "")).days
        except ValueError:
            age = -1
        if age < 0:
            skipped += 1
            continue
        counts = groups.setdefault(rec.get("product_type") or "Unknown", [0] * len(OPEN_AGE_BUCKETS))
        counts[next(i for i, (_, _lo, hi) in enumerate(OPEN_AGE_BUCKETS) if hi is None or age <= hi)] += 1
    return {"buckets": [b[0] for b in OPEN_AGE_BUCKETS], "groups": groups, "skipped": skipped}


def initiated_vs_reported_by_month(records: list[dict], min_month_recalls: int = 1) -> list[dict]:
    """Recalls per month by initiation date next to the same recalls by report
    date. Initiation can precede the report by weeks or months, so the two
    views differ: the report-month view reflects publication timing, the
    initiation view reflects when firms acted. Records need both dates to be
    parseable; others are skipped. Months sorted ascending; only months seen in
    either view. Recent initiation months are incomplete (late reports)."""
    init: dict[str, int] = {}
    rep: dict[str, int] = {}
    for rec in records:
        try:
            d_init = parse_report_date(rec.get("recall_initiation_date") or "")
            d_rep = parse_report_date(rec.get("report_date") or "")
        except ValueError:
            continue
        init[d_init.strftime("%Y-%m")] = init.get(d_init.strftime("%Y-%m"), 0) + 1
        rep[d_rep.strftime("%Y-%m")] = rep.get(d_rep.strftime("%Y-%m"), 0) + 1
    months = sorted(set(init) | set(rep))
    return [{"month": m, "initiated": init.get(m, 0), "reported": rep.get(m, 0)}
            for m in months if init.get(m, 0) + rep.get(m, 0) >= min_month_recalls]


def class_i_firm_concentration(records: list[dict], top: int = 3) -> dict:
    """How concentrated Class I recalls are among firms: total Class I recalls,
    firms with any, and the share held by the top `top` firms (ties by name).
    Same firm-name handling as the other firm views: exact name, blank grouped
    as Unknown."""
    counts: dict[str, int] = {}
    for rec in records:
        if rec.get("classification") == "Class I":
            name = rec.get("recalling_firm") or "Unknown"
            counts[name] = counts.get(name, 0) + 1
    total = sum(counts.values())
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:top]
    return {"class_i": total, "firms": len(counts),
            "top_share": round(sum(n for _f, n in ranked) / total, 4) if total else 0.0,
            "top": [{"firm": f, "class_i": n} for f, n in ranked]}


def product_class_i_intervals(records: list[dict], min_recalls: int = 10) -> list[dict]:
    """Class I share per product type with a 95% Wilson interval. Product types
    under min_recalls are skipped. Sorted by share, recalls, name."""
    tally: dict[str, list[int]] = {}
    for rec in records:
        t = tally.setdefault(rec.get("product_type") or "Unknown", [0, 0])
        t[0] += 1
        t[1] += rec.get("classification") == "Class I"
    out = []
    for ptype, (n, k) in tally.items():
        if n < min_recalls:
            continue
        lo, hi = wilson_interval(k, n)
        out.append({"product_type": ptype, "recalls": n, "class_i": k, "share": round(k / n, 4), "low": lo, "high": hi})
    return sorted(out, key=lambda r: (-r["share"], -r["recalls"], r["product_type"]))


def ongoing_share_with_interval(records: list[dict], min_recalls: int = 10) -> list[dict]:
    """Ongoing share per product type with a 95% Wilson interval; types under
    min_recalls are skipped. Ongoing means FDA has not terminated the recall.
    Sorted by share, recalls, name."""
    tally: dict[str, list[int]] = {}
    for rec in records:
        t = tally.setdefault(rec.get("product_type") or "Unknown", [0, 0, 0])
        t[0] += 1
        status = (rec.get("status") or "").strip().casefold()
        t[1] += status == "ongoing"
        t[2] += not status or status == "unknown"
    out = []
    for ptype, (n, k, unknown) in tally.items():
        if n < min_recalls:
            continue
        lo, hi = wilson_interval(k, n)
        out.append({"product_type": ptype, "recalls": n, "ongoing": k, "unknown_status": unknown, "share": round(k / n, 4), "low": lo, "high": hi})
    return sorted(out, key=lambda r: (-r["share"], -r["recalls"], r["product_type"]))


def ongoing_share_by_theme(records: list[dict], min_recalls: int = 10) -> list[dict]:
    """Ongoing share per keyword reason theme with a 95% Wilson interval, plus
    the share of the theme's records held by its largest single firm name, so a
    theme driven by one firm's batch is visible. Themes under min_recalls are
    skipped. Records are not recall events. Sorted by ongoing share, then size."""
    groups: dict[str, list[dict]] = {}
    for rec in records:
        groups.setdefault(reason_theme(rec.get("reason_for_recall") or ""), []).append(rec)
    out = []
    for theme, recs in groups.items():
        n = len(recs)
        if n < min_recalls:
            continue
        k = sum((r.get("status") or "").strip().casefold() == "ongoing" for r in recs)
        firms = Counter(firm_key(r.get("recalling_firm") or "") or "unknown" for r in recs)
        lo, hi = wilson_interval(k, n)
        out.append({"theme": theme, "records": n, "ongoing": k, "share": round(k / n, 4), "low": lo, "high": hi,
                    "largest_firm_share": round(max(firms.values()) / n, 4)})
    return sorted(out, key=lambda r: (-r["share"], -r["records"], r["theme"]))


def report_weekday_counts(records: list[dict]) -> list[dict]:
    """Recalls per weekday of report_date (Monday first, all seven days listed,
    unparseable dates skipped). records in this limited sample appear to arrive in batches (not confirmed as openFDA practice), so a concentration
    on one weekday is a publication pattern, not when recalls happen."""
    names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    counts = [0] * 7
    dates = [set() for _ in names]
    for rec in records:
        try:
            day = parse_report_date(rec.get("report_date") or "")
            counts[day.weekday()] += 1
            dates[day.weekday()].add(day)
        except ValueError:
            continue
    total = sum(counts)
    return [{"weekday": n, "recalls": c, "distinct_dates": len(days), "share": round(c / total, 4) if total else 0.0}
            for n, c, days in zip(names, counts, dates)]


def multi_record_events(records: list[dict], n: int = 5) -> dict:
    """Recall numbers that look like one event: same firm (trimmed, upper-cased),
    same reason text (trimmed, lower-cased), same report date and same
    classification. Returns total events, how many hold two or more recall
    numbers, the share of recalls inside those, and the n largest. This is a
    heuristic grouping on exact text, not an FDA event id, so it undercounts
    events whose wording differs."""
    events: dict[tuple, int] = {}
    for rec in records:
        key = ((rec.get("recalling_firm") or "").strip().upper(),
               (rec.get("reason_for_recall") or "").strip().lower(),
               rec.get("report_date") or "", rec.get("classification") or "")
        if not key[0] or not key[1]:
            continue
        events[key] = events.get(key, 0) + 1
    multi = {k: v for k, v in events.items() if v >= 2}
    total = sum(events.values())
    top = sorted(multi.items(), key=lambda kv: (-kv[1], kv[0]))[:n]
    by_class: dict[str, list] = {}
    for key, count in events.items():
        row = by_class.setdefault(key[3] or "Unknown", [0, 0])
        row[0] += count
        row[1] += 1
    order = {"Class I": 0, "Class II": 1, "Class III": 2}
    return {"by_class": [{"classification": c, "records": r, "groups": g}
                         for c, (r, g) in sorted(by_class.items(), key=lambda kv: (order.get(kv[0], 3), kv[0]))],
            "events": len(events), "multi_events": len(multi),
            "recalls_in_multi": sum(multi.values()),
            "share_in_multi": round(sum(multi.values()) / total, 4) if total else 0.0,
            "top": [{"firm": k[0], "classification": k[3], "recalls": v, "reason": k[1][:80]} for k, v in top]}


def slow_reported_share_by_class(records: list[dict], slow_days: int = 60) -> list[dict]:
    """Per classification: recalls with a usable lag (same date rules as
    reporting_lag_days) and how many took more than slow_days to be reported,
    with the share. slow_days is an illustrative cut-off, not an FDA standard.
    Classes with no usable lag are omitted; sorted by share, recalls, class."""
    groups: dict[str, list[int]] = {}
    for rec in records:
        try:
            lag = (parse_report_date(rec.get("report_date") or "")
                   - parse_report_date(rec.get("recall_initiation_date") or "")).days
        except ValueError:
            continue
        if lag < 0:
            continue
        g = groups.setdefault(rec.get("classification") or "Unknown", [0, 0])
        g[0] += 1
        g[1] += lag > slow_days
    return sorted(({"classification": c, "recalls": n, "slow": k, "share": round(k / n, 4), "slow_days": slow_days}
                   for c, (n, k) in groups.items()), key=lambda r: (-r["share"], -r["recalls"], r["classification"]))


def slow_record_clusters(records: list[dict], slow_days: int = 60) -> list[dict]:
    """Per classification: among records reported more than slow_days after
    their initiation date (same date rules as slow_reported_share_by_class),
    how many distinct (firm, initiation date) groups they fall into and the
    size of the largest group. Records from one firm with one initiation date
    are probably one recall action, so a class with many slow records but few
    groups is closer to a few events than to a slow process. This is a
    heuristic grouping on two record fields, not an FDA event identifier.
    Classes with no slow record are omitted; sorted by slow records, class."""
    groups: dict[str, dict[tuple, int]] = {}
    for rec in records:
        try:
            lag = (parse_report_date(rec.get("report_date") or "")
                   - parse_report_date(rec.get("recall_initiation_date") or "")).days
        except ValueError:
            continue
        if lag <= slow_days:
            continue
        key = ((rec.get("recalling_firm") or "").strip().upper(), (rec.get("recall_initiation_date") or "").strip())
        g = groups.setdefault(rec.get("classification") or "Unknown", {})
        g[key] = g.get(key, 0) + 1
    return sorted(({"classification": c, "slow_records": sum(g.values()), "groups": len(g), "largest_group": max(g.values())}
                   for c, g in groups.items()), key=lambda r: (-r["slow_records"], r["classification"]))


def lag_by_reason_theme(records: list[dict], min_recalls: int = 10) -> list[dict]:
    """Reporting-lag summary per reason theme (same keyword heuristic as
    reason_theme_counts, so it is a triage grouping, not an FDA taxonomy).
    Themes with fewer than min_recalls usable lags are omitted. Slowest median
    first, ties by recalls then theme."""
    groups: dict[str, list[dict]] = {}
    for rec in records:
        groups.setdefault(reason_theme(rec.get("reason_for_recall") or ""), []).append(rec)
    out = []
    for theme, recs in groups.items():
        summ = lag_summary(recs)
        if summ["count"] >= min_recalls:
            out.append({"theme": theme, "recalls": summ["count"], "median": summ["median"], "p90": summ["p90"]})
    return sorted(out, key=lambda r: (-r["median"], -r["recalls"], r["theme"]))


def lag_by_type_ranked(records: list[dict], min_recalls: int = 10) -> list[dict]:
    """Reporting-lag summary per product type (Drugs, Devices, Food and so on,
    as the record's product_type field gives it; blank is 'Unknown'). Types with
    fewer than min_recalls usable lags are omitted. Slowest median first, ties
    by recalls then type. Records, not events: one event can produce many."""
    groups: dict[str, list[dict]] = {}
    for rec in records:
        groups.setdefault((rec.get("product_type") or "").strip() or "Unknown", []).append(rec)
    out = []
    for ptype, recs in groups.items():
        summ = lag_summary(recs)
        if summ["count"] >= min_recalls:
            out.append({"product_type": ptype, "recalls": summ["count"], "median": summ["median"], "p90": summ["p90"]})
    return sorted(out, key=lambda r: (-r["median"], -r["recalls"], r["product_type"]))


def new_firms(records: list[dict], days: int = 30, n: int = 5) -> dict:
    """Firms whose first appearance in the archive falls within the last `days`
    days of it (measured back from the newest report date, so the answer does not
    depend on today's date). Each firm shows its recall count and Class I count.
    "New" means new to this archive, which only starts when tracking began, so
    early on most firms look new; it does not mean the firm is new to FDA.
    Top `n` by recalls, then Class I, then name. Records without a usable
    report_date or firm are skipped."""
    first: dict[str, dt.date] = {}
    stats: dict[str, list[int]] = {}
    newest = None
    for rec in records:
        firm = (rec.get("recalling_firm") or "").strip()
        try:
            day = parse_report_date(rec.get("report_date") or "")
        except ValueError:
            continue
        if not firm:
            continue
        newest = day if newest is None or day > newest else newest
        if firm not in first or day < first[firm]:
            first[firm] = day
        c = stats.setdefault(firm, [0, 0])
        c[0] += 1
        c[1] += rec.get("classification") == "Class I"
    if newest is None:
        return {"window_days": days, "firms_in_archive": 0, "new_firms": 0, "top": []}
    cutoff = newest - dt.timedelta(days=days)
    fresh = [f for f, d in first.items() if d > cutoff]
    ranked = sorted(fresh, key=lambda f: (-stats[f][0], -stats[f][1], f))[:n]
    return {"window_days": days, "newest_report_date": newest.isoformat(), "firms_in_archive": len(first),
            "new_firms": len(fresh),
            "top": [{"firm": f, "first_seen": first[f].isoformat(), "recalls": stats[f][0], "class_i": stats[f][1]} for f in ranked]}


def firm_theme_focus(records: list[dict], min_recalls: int = 5, n: int = 5) -> list[dict]:
    """For firms with at least `min_recalls` recalls: the reason theme they recall
    for most often and how much of their recalls it covers. A high share means
    repeated recalls for the same kind of problem. Themes come from the same
    keyword heuristic as reason_theme, so this is a triage view, not an FDA
    finding and not a judgment about the firm. Ties break by theme name. Sorted
    by share, then recalls, then firm; top `n`."""
    per: dict[str, dict[str, int]] = {}
    for rec in records:
        firm = (rec.get("recalling_firm") or "").strip()
        if not firm:
            continue
        t = reason_theme(rec.get("reason_for_recall") or "")
        d = per.setdefault(firm, {})
        d[t] = d.get(t, 0) + 1
    out = []
    for firm, themes in per.items():
        total = sum(themes.values())
        if total < min_recalls:
            continue
        theme, k = sorted(themes.items(), key=lambda kv: (-kv[1], kv[0]))[0]
        out.append({"firm": firm, "recalls": total, "top_theme": theme, "theme_recalls": k, "share": round(k / total, 4)})
    return sorted(out, key=lambda r: (-r["share"], -r["recalls"], r["firm"]))[:n]
