# FDA Recall Radar - daily report

Window: 2026-12-02 to 2027-01-01 (by report date). openFDA last_updated by endpoint: device 2026-12-16, drug 2026-12-16, food 2026-12-16. Generated 2027-01-01 20:03 UTC.

**252 recall records** across 3 report dates with records. Multiple records can belong to the same recall event.

Latest report date with a retrieved record: 2026-12-16. That date describes this sample, not the completeness of the source.

> **Stale upstream data:** openFDA metadata dates are over 7 days old (device 16 days, drug 16 days, food 16 days). Recent report dates may be underrepresented.

## Retrieved records by source endpoint

Counts after record deduplication. A zero means no records in this sample for that endpoint, not proof of no recall events. Latest retrieved dates describe the sample, not endpoint freshness.

| Source endpoint | Recall records | Distinct valid report dates | Latest retrieved report date |
| --- | ---: | ---: | --- |
| device | 156 | 3 | 2026-12-16 |
| drug | 35 | 3 | 2026-12-16 |
| food | 61 | 3 | 2026-12-16 |

## By severity

| Classification | Recall records |
| --- | ---: |
| Class I | 45 |
| Class II | 197 |
| Class III | 8 |
| Other or unclassified | 2 |

## By product area

| Product type | Recall records |
| --- | ---: |
| Devices | 156 |
| Food | 61 |
| Drugs | 35 |

## Reporting lag

Days from recall initiation to the enforcement report, over the 252 recall records in the window with both dates: median **41.0**, p90 68, longest 300.

| Classification | Recall records | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Class I | 45 | 33 | 74 |
| Class II | 197 | 41 | 69 |
| Class III | 8 | 48.5 | 50 |

Lag distribution (records with both dates):

![Lag by classification](lag_distribution.png)

| Lag | Recall records | Share |
| --- | ---: | ---: |
| 0-14 days | 1 | 0.4% |
| 15-30 days | 56 | 22.2% |
| 31-60 days | 166 | 65.9% |
| 61-90 days | 19 | 7.5% |
| over 90 days | 10 | 4.0% |

Firms with the highest Class I share (3+ recall records in the window; small counts are noisy):

| Firm | Recall records | Class I | Class I share |
| --- | ---: | ---: | ---: |
| ONCE UPON A FARM PBC | 8 | 8 | 100.0% |
| ARROW INTERNATIONAL, LLC | 6 | 6 | 100.0% |
| FRESHPOINT CENTRAL FLORIDA, INC. | 4 | 4 | 100.0% |
| Abbott Diabetes Care, Inc. | 3 | 3 | 100.0% |
| Pulmodyne Inc. | 3 | 3 | 100.0% |

Report-date concentration: 252 dated records in the sample across 3 report dates. The busiest date, 2026-12-16, accounts for 113/252 (44.8%). Records are not distinct recall events, and this does not establish openFDA's publication schedule.

12 calendar days between the first and last report dates have no retrieved records. This does not establish days without events.

Median gap between report dates: 7 days. Longest gaps:

| From | To | Days |
| --- | --- | ---: |
| 2026-12-02 | 2026-12-09 | 7 |
| 2026-12-09 | 2026-12-16 | 7 |

Median lag by report month (months with 10+ usable lags; timing can reflect collection and posting):

| Report month | Records with usable lag | All dated records | Median lag (days) |
| --- | ---: | ---: | ---: |
| 2026-12 | 252 | 252 | 41 |

Recall status by classification (current window; Ongoing means FDA has not yet terminated the recall, not that products remain on shelves). Ongoing share uses all records, including records with unknown status:

| Classification | Recall records | Ongoing | Unknown status | Ongoing share |
| --- | ---: | ---: | ---: | ---: |
| Class I | 45 | 44 | 0 | 97.8% |
| Class II | 197 | 191 | 0 | 97.0% |
| Class III | 8 | 4 | 0 | 50.0% |
| Not Yet Classified | 2 | 2 | 0 | 100.0% |

Ongoing share by product type with 95% Wilson intervals (types under 10 recall records skipped; Ongoing means FDA has not terminated the recall; recent records are more likely to be open, so this mixes status with recall age). The share includes unknown statuses in the denominator. Intervals treat records as independent, but one event can contribute multiple records:

| Product type | Recall records | Ongoing | Unknown status | Share | 95% interval |
| --- | ---: | ---: | ---: | ---: | --- |
| Devices | 156 | 156 | 0 | 100.0% | 97.6% to 100.0% |
| Drugs | 35 | 35 | 0 | 100.0% | 90.1% to 100.0% |
| Food | 61 | 50 | 0 | 82.0% | 70.5% to 89.6% |

Class I share by product type with 95% Wilson intervals (types under 10 recall records skipped). The denominator includes all records, even if their class is unknown. The intervals assume independent records; a single event can contribute more than one record. This is not a test of differences between product types:

| Product type | Recall records | Class I | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Food | 61 | 20 | 32.8% | 22.3% to 45.3% |
| Devices | 156 | 24 | 15.4% | 10.6% to 21.9% |
| Drugs | 35 | 1 | 2.9% | 0.5% to 14.5% |

Class I concentration: 45 Class I records from 18 firms; the top 3 firms hold 46.7% (window only, exact firm names):

| Firm | Class I records |
| --- | ---: |
| ONCE UPON A FARM PBC | 8 |
| Medline Industries, LP | 7 |
| ARROW INTERNATIONAL, LLC | 6 |

Recall records by initiation month vs report month (window records with both dates; the latest initiation months are incomplete because reports arrive late, and old initiations appear only once reported):

| Month | Initiated | Reported |
| --- | ---: | ---: |
| 2026-02 | 1 | 0 |
| 2026-03 | 2 | 0 |
| 2026-08 | 5 | 0 |
| 2026-09 | 14 | 0 |
| 2026-10 | 110 | 0 |
| 2026-11 | 119 | 0 |
| 2026-12 | 1 | 252 |

![Age of ongoing recall records](open_age.png)

Ongoing recall records by product type (age since initiation). Ongoing does not mean product is still on shelves. Missing, invalid or future initiation dates do not enter the age figures.

| Product type | All ongoing records | Records with usable age | Median age (days) | Oldest (days) | Records over 90 days |
| --- | ---: | ---: | ---: | ---: | ---: |
| Devices | 156 | 156 | 71 | 298 | 19 |
| Food | 50 | 50 | 49.5 | 316 | 3 |
| Drugs | 35 | 35 | 52 | 66 | 0 |

Class I share by reason theme with 95% Wilson intervals (themes under 10 recall records skipped; themes come from a keyword heuristic, not an FDA taxonomy; heavily overlapping intervals are weak evidence of a real difference):

| Theme | Recall records | Class I | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Device defect / performance | 29 | 11 | 37.9% | 22.7% to 56.0% |
| Labeling / undeclared allergen | 37 | 10 | 27.0% | 15.4% to 43.0% |
| Other | 50 | 12 | 24.0% | 14.3% to 37.4% |
| Software / cybersecurity | 16 | 3 | 18.8% | 6.6% to 43.0% |
| Contamination / particulate | 50 | 8 | 16.0% | 8.3% to 28.5% |
| Sterility | 37 | 0 | 0.0% | 0.0% to 9.4% |
| Manufacturing practice (CGMP) | 25 | 0 | 0.0% | 0.0% to 13.3% |

Firms recurring across report months in the archive: 27 of 280 firms appear in two or more report months (exact name match after trimming, archive period only, so a lower bound):

| Firm | Report months | Recall records |
| --- | ---: | ---: |
| MEDLINE INDUSTRIES, LP | 3 | 59 |
| AVID MEDICAL, INC. | 3 | 9 |
| BOSTON SCIENTIFIC CORPORATION | 3 | 9 |
| BECKMAN COULTER, INC. | 3 | 7 |
| INTELERAD MEDICAL SYSTEMS INCORPORATED | 3 | 4 |

## Report date by weekday

records in this limited sample appear to arrive in batches (not confirmed as openFDA practice), so a concentration on one weekday may describe publication or collection timing, not when recalls happen. Current window only.

| Weekday | Recall records | Distinct report dates | Share of dated records |
| --- | ---: | ---: | ---: |
| Monday | 0 | 0 | 0.0% |
| Tuesday | 0 | 0 | 0.0% |
| Wednesday | 252 | 3 | 100.0% |
| Thursday | 0 | 0 | 0.0% |
| Friday | 0 | 0 | 0.0% |
| Saturday | 0 | 0 | 0.0% |
| Sunday | 0 | 0 | 0.0% |

## Recalls that look like one event

Grouping on exact firm, reason text, report date and class (a heuristic, not an FDA event id): 39 of 119 groups hold two or more recall numbers, covering 68.2% of recall records.

Records and groups by class (records without a firm or reason text are left out). The two shares differ when one class comes in larger batches:

| Class | Recall records | Share of records | Groups | Share of groups |
| --- | ---: | ---: | ---: | ---: |
| Class I | 45 | 17.9% | 18 | 15.1% |
| Class II | 197 | 78.2% | 93 | 78.2% |
| Class III | 8 | 3.2% | 6 | 5.0% |
| Not Yet Classified | 2 | 0.8% | 2 | 1.7% |

| Firm | Class | Recall numbers | Reason (start) |
| --- | --- | ---: | --- |
| EPM PACKAGING, INC. | Class II | 22 | cgmp deviations |
| INTEGRA LIFESCIENCES CORP. (NEUROSCIENCES) | Class II | 14 | the devices do not meet the endotoxin limits required by ansi/aami st72 and iso  |
| HUEL INC | Class II | 12 | wheat cross-contact contamination |
| ISOTIS ORTHOBIOLOGICS, INC. | Class II | 11 | plastic particulates may be present in bone putty. |
| ONCE UPON A FARM PBC | Class I | 8 | potential choking hazard due to product formulation. |

Archive coverage by report month (whole archive; early months are partial because the archive only holds records fetched since this project started):

| Report month | Archived | Class I | Class I share |
| --- | ---: | ---: | ---: |
| 2026-10 | 266 | 29 | 10.9% |
| 2026-11 | 383 | 58 | 15.1% |
| 2026-12 | 249 | 45 | 18.1% |

Lag by product type (days, slowest first):

| Product type | Recall records | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Devices | 156 | 48 | 74 |
| Drugs | 35 | 36 | 36 |
| Food | 61 | 33 | 50 |

Reporting lag by reason theme (days, slowest median first; themes come from a keyword heuristic, not an FDA taxonomy, and long lags can reflect date errors):

| Theme | Recalls with lag | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Labeling / undeclared allergen | 37 | 49 | 75 |
| Device defect / performance | 29 | 47 | 120 |
| Other | 50 | 43.5 | 74 |
| Software / cybersecurity | 16 | 41.5 | 77 |
| Sterility | 37 | 41 | 56 |
| Manufacturing practice (CGMP) | 25 | 36 | 36 |
| Contamination / particulate | 50 | 28.5 | 54 |

Recalls reported more than 60 days after initiation, by class (the cut-off is illustrative, not an FDA standard; long lags can also reflect date errors):

| Class | Recalls with lag | Slow | Share |
| --- | ---: | ---: | ---: |
| Class I | 45 | 6 | 13.3% |
| Class II | 197 | 23 | 11.7% |
| Class III | 8 | 0 | 0.0% |
| Not Yet Classified | 2 | 0 | 0.0% |

Slowest to reach the enforcement report (dates as published by openFDA; very long lags may be old recalls newly classified or source date errors):

| Recall number | Firm | Class | Lag (days) |
| --- | --- | --- | ---: |
| H-0276-2027 | USA LESS Inc. | Class I | 300 |
| Z-0547-2027 | LUMIBIRD INC | Class II | 268 |
| H-0226-2027 | Gear Isle | Class I | 258 |
| Z-0563-2027 | Agilent Technologies Singapore (International) Pte Ltd | Class II | 120 |
| Z-0564-2027 | Agilent Technologies Singapore (International) Pte Ltd | Class II | 120 |

## Top recalling firms

- EPM Packaging, Inc. (22)
- Medline Industries, LP (17)
- Integra LifeSciences Corp. (NeuroSciences) (14)
- HUEL INC (12)
- IsoTis OrthoBiologics, Inc. (11)
- Joonsung Trading, Inc. (8)
- ONCE UPON A FARM PBC (8)
- Boston Scientific Corporation (7)
- SEASPINE ORTHOPEDICS CORPORATION (6)
- ARROW INTERNATIONAL, LLC (6)

## Severity by product area

Class I share uses all retrieved records in that product type, including other or unclassified records.

| Product type | Class I | Class II | Class III | Other or unclassified | All records | Class I share |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Devices | 24 | 131 | 1 | 0 | 156 | 15% |
| Drugs | 1 | 32 | 1 | 1 | 35 | 3% |
| Food | 20 | 34 | 6 | 1 | 61 | 33% |

## Recall records by week

A week with a note is not comparable with a full week. No note does not prove a week is complete.

| Week of | Recall records | Class I | Coverage note |
| --- | ---: | ---: | --- |
| 2026-11-30 | 93 | 30 | starts before the window |
| 2026-12-07 | 46 | 10 |  |
| 2026-12-14 | 113 | 5 | runs past the openFDA update date |
| 2026-12-21 | 0 | 0 | runs past the openFDA update date |
| 2026-12-28 | 0 | 0 | runs past the window end; runs past the openFDA update date |

## Recall reason themes

Keyword grouping of the free-text reason (illustrative heuristic, not an FDA taxonomy).

![Recalls by reason theme](recall_themes.png)

| Theme | Recall records | Class I |
| --- | ---: | ---: |
| Contamination / particulate | 50 | 8 |
| Other | 50 | 12 |
| Labeling / undeclared allergen | 37 | 10 |
| Sterility | 37 | 0 |
| Device defect / performance | 29 | 11 |
| Manufacturing practice (CGMP) | 25 | 0 |
| Software / cybersecurity | 16 | 3 |
| Regulatory clearance | 5 | 1 |
| Potency / dissolution / stability | 3 | 0 |

No keyword matched 50 of 252 records (20%), including 12 Class I. They are counted as Other, so a named theme's count can be too low.

## Top reason theme by product area

| Product area | Recall records | Top theme | Share of area |
| --- | ---: | --- | ---: |
| Devices | 156 | Other | 22% |
| Drugs | 35 | Manufacturing practice (CGMP) | 71% |
| Food | 61 | Contamination / particulate | 43% |

## Top recalling firms by product area

| Product area | Firm | Recall records | Class I |
| --- | --- | ---: | ---: |
| Devices | Medline Industries, LP | 17 | 7 |
| Devices | Integra LifeSciences Corp. (NeuroSciences) | 14 | 0 |
| Devices | IsoTis OrthoBiologics, Inc. | 11 | 0 |
| Drugs | EPM Packaging, Inc. | 22 | 0 |
| Drugs | Granules Pharmaceuticals Inc. | 2 | 0 |
| Drugs | NxStage Medical | 2 | 0 |
| Food | HUEL INC | 12 | 0 |
| Food | ONCE UPON A FARM PBC | 8 | 8 |
| Food | Joonsung Trading, Inc. | 8 | 0 |

## Recall status

| Status | Recall records | Share |
| --- | ---: | ---: |
| Ongoing | 241 | 96% |
| Completed | 11 | 4% |

## Age of ongoing recall records

Days since initiation for records marked Ongoing. Missing, invalid or future initiation dates do not enter the age figures.

| Class | All ongoing records | Records with usable age | Median age (days) | Oldest (days) | Records over 90 days |
| --- | ---: | ---: | ---: | ---: | ---: |
| Class I | 44 | 44 | 63 | 316 | 5 |
| Class II | 191 | 191 | 63 | 298 | 17 |
| Class III | 4 | 4 | 58 | 77 | 0 |
| Not Yet Classified | 2 | 2 | 43.5 | 49 | 0 |

## Reason themes by month

Top reason themes overall (keyword heuristic, not an FDA taxonomy), by report month.

| Month | Contamination / particulate | Other | Labeling / undeclared allergen | Sterility | Other themes |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2026-12 | 50 | 50 | 37 | 37 | 78 |

## Class I share by month

Share of recall records classed as Class I (most serious) by report month. Recent months can be partial because records in this limited sample appear to arrive in batches (not confirmed as openFDA practice).

| Month | Recall records | Class I | Share |
| --- | ---: | ---: | ---: |
| 2026-12 | 252 | 45 | 18% |

![Top recalling firms](top_firms.png)

## Firm concentration

101 distinct firms have 252 recall records in the window. The top 5 firms account for 30% of recall records and 16% of Class I records.

- EPM Packaging, Inc.: 22
- Medline Industries, LP: 17
- Integra LifeSciences Corp. (NeuroSciences): 14
- HUEL INC: 12
- IsoTis OrthoBiologics, Inc.: 11

## Oldest ongoing recall records

Longest-open records marked Ongoing, by days since initiation.

| Recall number | Firm | Class | Initiated | Age (days) |
| --- | --- | --- | --- | ---: |
| H-0276-2027 | USA LESS Inc. | Class I | 2026-02-19 | 316 |
| Z-0547-2027 | LUMIBIRD INC | Class II | 2026-03-09 | 298 |
| H-0226-2027 | Gear Isle | Class I | 2026-03-19 | 288 |
| Z-0563-2027 | Agilent Technologies Singapore (International) Pte Ltd | Class II | 2026-08-11 | 143 |
| Z-0564-2027 | Agilent Technologies Singapore (International) Pte Ltd | Class II | 2026-08-11 | 143 |

## Ongoing Class I notices, longest open first

44 ongoing Class I records in 17 groups (same firm, reason text, report date and product type; not an FDA event id). Showing 10. Window records only. Ongoing does not mean product is still on shelves. Not medical advice.

| Firm | Product type | Records | Days since initiation | Reason (start) |
| --- | --- | ---: | ---: | --- |
| USA LESS Inc. | Food | 1 | 316 | Presence of undeclared drug ingredient Tadalafil. |
| Gear Isle | Food | 1 | 288 | FDA analysis has found the product to be tainted with tadalafil. |
| Ana Salazar Modela Tu Cuerpo | Food | 1 | 127 | Lipofit Extreme 2.0 Fat Burner contains fluoxetine in the daytime (am) tablets and 2,4-din |
| COMPACT MEDICAL INC. | Devices | 2 | 97 | A hole may develop in the bellows. If this happens, tidal volume can leak from the device  |
| Merit Medical Systems, Inc. | Devices | 1 | 86 | A quality issue may result in the radiopaque tip separating from catheter tip. |
| NATURAL FOOD INGREDIENTS INC | Food | 1 | 83 | Organic Date Powder positive for Salmonella |
| Medline Industries, LP | Devices | 7 | 79 | All beds and their associated pendants, accessories, replacement parts, and bed-containing |
| Abbott Diabetes Care, Inc. | Devices | 3 | 78 | Due to two issues: 1. Security vulnerability issue. 2. Extended Signal Loss - users may ex |
| ONCE UPON A FARM PBC | Food | 8 | 63 | Potential choking hazard due to product formulation. |
| Datascope Corp. | Devices | 2 | 60 | Potential issue that may cause an Autofill Failure Alarm and may prevent therapy from star |

_Firm names: 1 recall records in this window used a spelling that differs only in case, commas, periods or spacing from the most common one, and are grouped under that one. Different legal suffixes or subsidiaries are not merged; the archive keeps FDA's original text._

## Source data notes

Scope: the 252 recall records with a report date in the rolling window 2026-12-02 to 2027-01-01, not the whole archive (898 records keyed by recall_number; the archive keeps records after they leave the window); 3 of the window records have no recall_number and are not in the archive. Of the 252: 0 lack an initiation date, 0 have an unparseable date, 0 are reported before their initiation date, 0 lack a classification. Reporting lag requires both dates and a report date on or after initiation. Open-record age requires Ongoing status and an initiation date no later than the window end. Missing classification alone does not exclude a record from either calculation.

_Window total includes 3 recall records with no recall_number; they are reported here but cannot be keyed into the archive._

## Repeat recallers

Named firms with 3+ recall records in the window. Records without a firm name are excluded. Record counts are a review screen, not a finding about a firm.

| Firm | Recall records | Class I |
| --- | ---: | ---: |
| EPM Packaging, Inc. | 22 | 0 |
| Medline Industries, LP | 17 | 7 |
| Integra LifeSciences Corp. (NeuroSciences) | 14 | 0 |
| HUEL INC | 12 | 0 |
| IsoTis OrthoBiologics, Inc. | 11 | 0 |

## Changes FDA made to archived records

72 status or classification changes on 72 recall records, all changes logged since tracking began. A lower bound: older records are rechecked only while marked Ongoing, and only since that check was added. Seen on is the run that noticed the change, not the date FDA made it.

| Field | From | To | Changes |
| --- | --- | --- | ---: |
| status | Ongoing | Terminated | 66 |
| status | Ongoing | Completed | 4 |
| status | Completed | Terminated | 2 |

Records seen moving from Ongoing to Completed or Terminated: 70, from 9 firm name(s) in the archive. When a few firms hold most of them, the count reflects batches of related records more than separate closures. Firm names are as FDA wrote them.

| Firm | Records seen closing |
| --- | ---: |
| El Ruisenor De Mexico, Inc. | 61 |
| Stewart's Shops Corp. | 2 |
| DEANO'S PASTA | 1 |
| Gardeners Basics | 1 |
| Gearharts Fine Chocolates, Inc. | 1 |

Most recently noticed (up to 5):

| Seen on | Recall number | Product type | Field | From | To |
| --- | --- | --- | --- | --- | --- |
| 2026-12-27 | H-0196-2027 | Food | status | Ongoing | Terminated |
| 2026-12-27 | H-0173-2027 | Food | status | Ongoing | Terminated |
| 2026-12-27 | H-0171-2027 | Food | status | Ongoing | Completed |
| 2026-12-27 | H-0163-2027 | Food | status | Ongoing | Terminated |
| 2026-12-27 | H-0162-2027 | Food | status | Ongoing | Terminated |

## Older open records rechecked

This run asked openFDA again about 577 archived records reported before the window and still marked Ongoing: 577 were returned and 0 had a new status or classification. No change can also mean openFDA has not published an update yet; the endpoint dates are at the top.

## Reasons that fit more than one theme

In the whole archive, 90 of 756 records with a theme (12%) also match another theme's keywords. The first theme in the list wins, so theme counts depend on that order. Most common pairs (a record can be in several):

| Counted as | Also matches | Records |
| --- | --- | ---: |
| Software / cybersecurity | Device defect / performance | 20 |
| Potency / dissolution / stability | Device defect / performance | 16 |
| Contamination / particulate | Device defect / performance | 12 |
| Sterility | Labeling / undeclared allergen | 10 |
| Sterility | Device defect / performance | 9 |

## Ongoing share by reason theme

All archived records, grouped by a keyword theme of the recall reason, using the last status seen. The largest-firm column shows how much of a theme comes from one firm name; where it is high, the share mostly reflects that firm. openFDA status updates can lag, so a share near 100% does not show that none have closed. Newer records have had less time to close, records are not recall events, and the intervals are narrower than they should be.

| Reason theme | Records | Ongoing | Share (95% interval) | Largest firm's share of records |
| --- | ---: | ---: | ---: | ---: |
| Device defect / performance | 192 | 192 | 100% (98% to 100%) | 21% |
| Manufacturing practice (CGMP) | 113 | 113 | 100% (97% to 100%) | 37% |
| Sterility | 74 | 74 | 100% (95% to 100%) | 19% |
| Software / cybersecurity | 57 | 57 | 100% (94% to 100%) | 18% |
| Potency / dissolution / stability | 24 | 24 | 100% (86% to 100%) | 17% |
| Regulatory clearance | 19 | 19 | 100% (83% to 100%) | 68% |
| Other | 142 | 141 | 99% (96% to 100%) | 7% |
| Contamination / particulate | 122 | 113 | 93% (87% to 96%) | 10% |
| Labeling / undeclared allergen | 155 | 82 | 53% (45% to 61%) | 39% |

## Older records no longer marked Ongoing

Archived records reported before the window, by classification, using the last status seen (Completed or Terminated count as no longer Ongoing). Records are not recall events and many can close together, so the intervals are narrower than they should be. This is not a time-to-close measure, and openFDA can lag.

| Classification | Records | No longer Ongoing | Share (95% interval) |
| --- | ---: | ---: | ---: |
| Class I | 87 | 12 | 14% (8% to 23%) |
| Class II | 523 | 30 | 6% (4% to 8%) |
| Class III | 39 | 30 | 77% (62% to 87%) |

## Latest report date against the one before

Recall records dated 2026-12-16 and 2026-12-09. One week can differ a lot from the next, and records are not recall events, so this is not a trend. The last column shows how many of the latest date's records come from a single firm name, since one firm's batch can make most of a change.

| Product type | Classification | 2026-12-09 | 2026-12-16 | Change | Most from one firm on 2026-12-16 |
| --- | --- | ---: | ---: | ---: | ---: |
| Devices | Class I | 5 | 0 | -5 | 0 |
| Devices | Class II | 24 | 52 | +28 | 14 |
| Drugs | Class I | 1 | 0 | -1 | 0 |
| Drugs | Class II | 1 | 29 | +28 | 22 |
| Drugs | Class III | 1 | 0 | -1 | 0 |
| Drugs | Not Yet Classified | 1 | 0 | -1 | 0 |
| Food | Class I | 4 | 5 | +1 | 4 |
| Food | Class II | 7 | 22 | +15 | 12 |
| Food | Class III | 1 | 5 | +4 | 4 |
| Food | Not Yet Classified | 1 | 0 | -1 | 0 |

## Distribution wording

Whether each record's distribution text says "nationwide". A text match only: other wording can still list most states or describe online sales, so it does not mean distribution was limited. Check the record itself before deciding a recall cannot reach an area.

| Classification | Recall records | Says nationwide | Other wording | Blank |
| --- | ---: | ---: | ---: | ---: |
| Class I | 45 | 20 | 25 | 0 |
| Class II | 197 | 148 | 49 | 0 |
| Class III | 8 | 3 | 5 | 0 |
| Not Yet Classified | 2 | 2 | 0 | 0 |

## Distribution text that names New Jersey

A text match on each record's distribution wording. "Names New Jersey" counts records that list it without saying "nationwide". "Neither" does not show a product stayed out of the state. Check the FDA record before acting on it. Counts are records, not recall events.

| Classification | Recall records | Says nationwide | Names New Jersey | Neither | Blank |
| --- | ---: | ---: | ---: | ---: | ---: |
| Class I | 45 | 20 | 12 | 13 | 0 |
| Class II | 197 | 148 | 3 | 46 | 0 |
| Class III | 8 | 3 | 0 | 5 | 0 |
| Not Yet Classified | 2 | 2 | 0 | 0 | 0 |

Class I records that name New Jersey (10 of 12 shown, by firm):

| Recall number | Firm | Product type |
| --- | --- | --- |
| Z-0495-2027 | Merit Medical Systems, Inc. | Devices |
| H-0250-2027 | ONCE UPON A FARM PBC | Food |
| H-0251-2027 | ONCE UPON A FARM PBC | Food |
| H-0252-2027 | ONCE UPON A FARM PBC | Food |
| H-0253-2027 | ONCE UPON A FARM PBC | Food |
| H-0254-2027 | ONCE UPON A FARM PBC | Food |
| H-0255-2027 | ONCE UPON A FARM PBC | Food |
| H-0256-2027 | ONCE UPON A FARM PBC | Food |
| H-0257-2027 | ONCE UPON A FARM PBC | Food |
| Z-0492-2027 | Pulmodyne Inc. | Devices |

## Highest-severity recall records in the window

- **Class I** (20261216): FRESHPOINT CENTRAL FLORIDA, INC. - Breakfast Sandwiches were produced using recalled biscuits from biscuits recalled due to possible contamination with Listeria monocytogenes) (4 recall records with the same firm, date and reason text)
- **Class I** (20261216): USA LESS Inc. - Presence of undeclared drug ingredient Tadalafil.
- **Class I** (20261209): Game Changer Products, LLC - Marketed Without an Approved NDA/ANDA: Tainted with sildenafil and acetaminophen.
- **Class I** (20261209): SK Food Group - Product contains biscuits that were recalled by the supplier due to potential Listeria monocytogenes contamination
- **Class I** (20261209): Pioneer Frozen Foods, LLC - Potential to be contaminated with Listeria monocytogenes

![Recall records per report date](recalls_last_30d.png)

![Recall records by severity class](recalls_by_class.png)

Data: [openFDA](https://open.fda.gov/) enforcement reports. Not medical advice.
