# FDA Recall Radar

![tests](https://github.com/vinithaappanna/fda-recall-radar/actions/workflows/tests.yml/badge.svg)

![FDA recalls per day](reports/recalls_last_30d.png)

![Reporting lag by classification](reports/lag_distribution.png)

![Age of ongoing recall records](reports/open_age.png)

[Class I records that say nationwide or name New Jersey](reports/class_i_reaching_nj.csv) is a follow-up list from the current window. It is a text match, so a record left off may still have reached the state.

Lag is the days from recall initiation to the enforcement report, for records in the window with both dates. Records are not distinct recall events.

A self-updating data project that tracks U.S. FDA enforcement reports (recalls)
across drugs, food and medical devices. Every day it pulls the last 30 days of
reports from the [openFDA](https://open.fda.gov/) API, archives new recalls into
a growing history file, and regenerates a markdown report with a trend chart.

Data source: openFDA enforcement endpoints. No API key needed.

## What it does

- Fetches recall enforcement reports for `drug`, `food` and `device` product areas
- Dedupes on `recall_number` and archives every new recall into `data/recalls_history.csv`
- Summarizes severity (Class I/II/III), product areas and top recalling firms
- Highlights the most severe recent recalls
- Writes `reports/daily_report.md` plus a recalls-per-day chart

## Layout

```
src/recallradar/    library code: api client, analysis, report rendering
scripts/            daily_update.py - the one-command daily refresh
tests/              pytest suite (runs fully offline; API client uses a fake session)
data/               recalls_history.csv, the growing archive
reports/            generated daily report and chart
```

## Quickstart

```bash
pip install -r requirements.txt
python scripts/daily_update.py   # fetch, archive, regenerate report
python scripts/query.py since 2026-12-09 --csv   # weekly review list: Class I first; not a complete recall feed
python scripts/query.py integrity  # data checks on the archive, exit 2 if any fails
python scripts/query.py years      # records per report year held; partial years show their date range
python scripts/query.py month 2026-11      # one report month at a glance
python scripts/query.py watchlist "sterility" "par health"   # your own terms against firm names and reasons (--csv); no match does not mean no recall
python scripts/query.py firm "par health"   # read-only archive lookups: recall, firm, theme, month, ptype (product type), classi (recent Class I), classiqueue [--csv] [--n N] (ongoing Class I groups from the archive, longest open first, as JSON or a CSV worklist; statuses can be out of date), compare (month vs month), topfirms, themefocus (repeat reason themes), newfirms (firms first seen recently), unusualweeks (weeks outside a rough median band), batches (how recalls cluster on report dates), reasonsearch (keyword search over recall reasons), idcheck (recall-number format vs report year and product type), changes (status or classification changes FDA made after the first report, from the daily log), themekeywords (which keyword matched each record into its reason theme, with an example), thememonth (recall records per keyword reason theme per report month), firmmonth (distinct firms and records per firm per report month), statusmonth (status mix and ongoing share per report month), typemonth (recall records per product type per report month), classmonth (Class I records and share per report month), initlag (days between the recorded initiation and report dates on each record), slowshare [--days N] (share of records per classification reported more than N days after initiation, default 60, illustrative), themelag [--min N] (median and 90th-percentile of that lag per keyword reason theme; records not events), typelag [--min N] (the same lag per product type; records not events), classiintervals [--min N] (Class I share per product type with a 95% interval; records not events), ongoingintervals [--min N] (ongoing share per product type with a 95% interval; recency affects it; records not events), firmstatus (status mix for the firms with the most recalls), typeclass (classification mix for every product type), classifirms (firms with the most Class I records), coverage (period, valid report dates, gaps, age of the newest one and rows without valid dates), firmvariants (firm names split by case, punctuation or legal suffix)
python -m pytest                 # run the test suite
```

## Daily updates

`scripts/daily_update.py` is idempotent: re-running it only archives recalls it
has not seen before. It runs once a day and each run is merged back to `main`,
so the history file and report grow day by day. New analysis features and tests
are added on a daily cadence too. The latest generated report lives at
[reports/daily_report.md](reports/daily_report.md); days openFDA has not
published yet are shaded on the chart.

## Notes

openFDA data is not validated for medical decisions. This project is for
learning and portfolio purposes.

## Committing

`scripts/safe_commit.sh "message"` runs the test suite and commits only if it passes (fail-closed: a failing test, a collection error or no passing tests blocks the commit). It does not push.

**Status refresh.** FDA changes a recall's status (for example Ongoing to Completed) after it is first reported. Each daily update now refreshes `status` and `classification` on archived recalls that appear again in the 30-day fetch window and logs every change in `data/field_changes.csv` (date seen, recall number, field, old, new). Older archived recalls still marked Ongoing are also asked for again by recall number on each run. openFDA itself can lag, and a record it does not return keeps its last seen values, so the archive-wide views describe the last known status, not necessarily FDA's current one. The daily report's own open-recall tables cover the window only.

The report shows the ongoing share for each recall reason theme, with the share held by the theme's largest firm.

The latest-date comparison also shows how many records in each row come from a single firm.

The report also shows how many reasons fit more than one keyword theme, so the theme counts are not read as exact.

The daily report also groups records seen closing by firm name, so one firm closing a batch of related records is not read as many separate closures.
