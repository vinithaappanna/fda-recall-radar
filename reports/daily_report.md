# FDA Recall Radar - daily report

Window: 2026-12-03 to 2027-01-02 (by report date). openFDA last_updated by endpoint: device 2026-12-16, drug 2026-12-16, food 2026-12-16. Generated 2027-01-02 12:02 UTC.

**159 recall records** across 2 report dates with records. Multiple records can belong to the same recall event.

Latest report date with a retrieved record: 2026-12-16. That date describes this sample, not the completeness of the source.

> **Stale upstream data:** openFDA metadata dates are over 7 days old (device 17 days, drug 17 days, food 17 days). Recent report dates may be underrepresented.

## Retrieved records by source endpoint

Counts after record deduplication. A zero means no records in this sample for that endpoint, not proof of no recall events. Latest retrieved dates describe the sample, not endpoint freshness.

| Source endpoint | Recall records | Distinct valid report dates | Latest retrieved report date |
| --- | ---: | ---: | --- |
| device | 81 | 2 | 2026-12-16 |
| drug | 33 | 2 | 2026-12-16 |
| food | 45 | 2 | 2026-12-16 |

## By severity

| Classification | Recall records |
| --- | ---: |
| Class I | 15 |
| Class II | 135 |
| Class III | 7 |
| Other or unclassified | 2 |

## By product area

| Product type | Recall records |
| --- | ---: |
| Devices | 81 |
| Food | 45 |
| Drugs | 33 |

## Reporting lag

Days from recall initiation to the enforcement report, over the 159 recall records in the window with both dates: median **41**, p90 63, longest 300.

| Classification | Recall records | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Class I | 15 | 33 | 74 |
| Class II | 135 | 41 | 58 |
| Class III | 7 | 50 | 50 |

Lag distribution (records with both dates):

![Lag by classification](lag_distribution.png)

| Lag | Recall records | Share |
| --- | ---: | ---: |
| 0-14 days | 1 | 0.6% |
| 15-30 days | 30 | 18.9% |
| 31-60 days | 112 | 70.4% |
| 61-90 days | 11 | 6.9% |
| over 90 days | 5 | 3.1% |

Firms with the highest Class I share (3+ recall records in the window; small counts are noisy):

| Firm | Recall records | Class I | Class I share |
| --- | ---: | ---: | ---: |
| FRESHPOINT CENTRAL FLORIDA, INC. | 4 | 4 | 100.0% |

Report-date concentration: 159 dated records in the sample across 2 report dates. The busiest date, 2026-12-16, accounts for 113/159 (71.1%). Records are not distinct recall events, and this does not establish openFDA's publication schedule.

6 calendar days between the first and last report dates have no retrieved records. This does not establish days without events.

Median gap between report dates: 7 days. Longest gaps:

| From | To | Days |
| --- | --- | ---: |
| 2026-12-09 | 2026-12-16 | 7 |

Median lag by report month (months with 10+ usable lags; timing can reflect collection and posting):

| Report month | Records with usable lag | All dated records | Median lag (days) |
| --- | ---: | ---: | ---: |
| 2026-12 | 159 | 159 | 41 |

Recall status by classification (current window; Ongoing means FDA has not yet terminated the recall, not that products remain on shelves). Ongoing share uses all records, including records with unknown status:

| Classification | Recall records | Ongoing | Unknown status | Ongoing share |
| --- | ---: | ---: | ---: | ---: |
| Class I | 15 | 14 | 0 | 93.3% |
| Class II | 135 | 130 | 0 | 96.3% |
| Class III | 7 | 3 | 0 | 42.9% |
| Not Yet Classified | 2 | 2 | 0 | 100.0% |

Ongoing share by product type with 95% Wilson intervals (types under 10 recall records skipped; Ongoing means FDA has not terminated the recall; recent records are more likely to be open, so this mixes status with recall age). The share includes unknown statuses in the denominator. Intervals treat records as independent, but one event can contribute multiple records:

| Product type | Recall records | Ongoing | Unknown status | Share | 95% interval |
| --- | ---: | ---: | ---: | ---: | --- |
| Devices | 81 | 81 | 0 | 100.0% | 95.5% to 100.0% |
| Drugs | 33 | 33 | 0 | 100.0% | 89.6% to 100.0% |
| Food | 45 | 35 | 0 | 77.8% | 63.7% to 87.5% |

Class I share by product type with 95% Wilson intervals (types under 10 recall records skipped). The denominator includes all records, even if their class is unknown. The intervals assume independent records; a single event can contribute more than one record. This is not a test of differences between product types:

| Product type | Recall records | Class I | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Food | 45 | 9 | 20.0% | 10.9% to 33.8% |
| Devices | 81 | 5 | 6.2% | 2.7% to 13.7% |
| Drugs | 33 | 1 | 3.0% | 0.5% to 15.3% |

Class I concentration: 15 Class I records from 10 firms; the top 3 firms hold 53.3% (window only, exact firm names):

| Firm | Class I records |
| --- | ---: |
| FRESHPOINT CENTRAL FLORIDA, INC. | 4 |
| COMPACT MEDICAL INC. | 2 |
| Datascope Corp. | 2 |

Recall records by initiation month vs report month (window records with both dates; the latest initiation months are incomplete because reports arrive late, and old initiations appear only once reported):

| Month | Initiated | Reported |
| --- | ---: | ---: |
| 2026-02 | 1 | 0 |
| 2026-08 | 3 | 0 |
| 2026-09 | 5 | 0 |
| 2026-10 | 56 | 0 |
| 2026-11 | 93 | 0 |
| 2026-12 | 1 | 159 |

![Age of ongoing recall records](open_age.png)

Ongoing recall records by product type (age since initiation). Ongoing does not mean product is still on shelves. Missing, invalid or future initiation dates do not enter the age figures.

| Product type | All ongoing records | Records with usable age | Median age (days) | Oldest (days) | Records over 90 days |
| --- | ---: | ---: | ---: | ---: | ---: |
| Devices | 81 | 81 | 67 | 144 | 8 |
| Food | 35 | 35 | 44 | 317 | 1 |
| Drugs | 33 | 33 | 53 | 67 | 0 |

Class I share by reason theme with 95% Wilson intervals (themes under 10 recall records skipped; themes come from a keyword heuristic, not an FDA taxonomy; heavily overlapping intervals are weak evidence of a real difference):

| Theme | Recall records | Class I | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Contamination / particulate | 44 | 7 | 15.9% | 7.9% to 29.4% |
| Other | 20 | 3 | 15.0% | 5.2% to 36.0% |
| Labeling / undeclared allergen | 21 | 2 | 9.5% | 2.6% to 28.9% |
| Sterility | 32 | 0 | 0.0% | 0.0% to 10.7% |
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
| Wednesday | 159 | 2 | 100.0% |
| Thursday | 0 | 0 | 0.0% |
| Friday | 0 | 0 | 0.0% |
| Saturday | 0 | 0 | 0.0% |
| Sunday | 0 | 0 | 0.0% |

## Recalls that look like one event

Grouping on exact firm, reason text, report date and class (a heuristic, not an FDA event id): 25 of 69 groups hold two or more recall numbers, covering 72.3% of recall records.

Records and groups by class (records without a firm or reason text are left out). The two shares differ when one class comes in larger batches:

| Class | Recall records | Share of records | Groups | Share of groups |
| --- | ---: | ---: | ---: | ---: |
| Class I | 15 | 9.4% | 10 | 14.5% |
| Class II | 135 | 84.9% | 52 | 75.4% |
| Class III | 7 | 4.4% | 5 | 7.2% |
| Not Yet Classified | 2 | 1.3% | 2 | 2.9% |

| Firm | Class | Recall numbers | Reason (start) |
| --- | --- | ---: | --- |
| EPM PACKAGING, INC. | Class II | 22 | cgmp deviations |
| INTEGRA LIFESCIENCES CORP. (NEUROSCIENCES) | Class II | 14 | the devices do not meet the endotoxin limits required by ansi/aami st72 and iso  |
| HUEL INC | Class II | 12 | wheat cross-contact contamination |
| ISOTIS ORTHOBIOLOGICS, INC. | Class II | 11 | plastic particulates may be present in bone putty. |
| BEAVER-VISITEC INTERNATIONAL, INC. | Class II | 6 | ophthalmic blades may contain an open seal  compromising sterility assurance. |

Archive coverage by report month (whole archive; early months are partial because the archive only holds records fetched since this project started):

| Report month | Archived | Class I | Class I share |
| --- | ---: | ---: | ---: |
| 2026-10 | 266 | 29 | 10.9% |
| 2026-11 | 383 | 58 | 15.1% |
| 2026-12 | 249 | 45 | 18.1% |

Lag by product type (days, slowest first):

| Product type | Recall records | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Devices | 81 | 49 | 72 |
| Drugs | 33 | 36 | 36 |
| Food | 45 | 28 | 50 |

Reporting lag by reason theme (days, slowest median first; themes come from a keyword heuristic, not an FDA taxonomy, and long lags can reflect date errors):

| Theme | Recalls with lag | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Other | 20 | 55 | 74 |
| Labeling / undeclared allergen | 21 | 50 | 50 |
| Sterility | 32 | 41 | 55 |
| Manufacturing practice (CGMP) | 25 | 36 | 36 |
| Contamination / particulate | 44 | 28.5 | 54 |

Recalls reported more than 60 days after initiation, by class (the cut-off is illustrative, not an FDA standard; long lags can also reflect date errors):

| Class | Recalls with lag | Slow | Share |
| --- | ---: | ---: | ---: |
| Class I | 15 | 4 | 26.7% |
| Class II | 135 | 12 | 8.9% |
| Class III | 7 | 0 | 0.0% |
| Not Yet Classified | 2 | 0 | 0.0% |

Slowest to reach the enforcement report (dates as published by openFDA; very long lags may be old recalls newly classified or source date errors):

| Recall number | Firm | Class | Lag (days) |
| --- | --- | --- | ---: |
| H-0276-2027 | USA LESS Inc. | Class I | 300 |
| Z-0563-2027 | Agilent Technologies Singapore (International) Pte Ltd | Class II | 120 |
| Z-0564-2027 | Agilent Technologies Singapore (International) Pte Ltd | Class II | 120 |
| Z-0565-2027 | Agilent Technologies Singapore (International) Pte Ltd | Class II | 120 |
| Z-0573-2027 | Focus Medical, LLC | Class II | 105 |

## Top recalling firms

- EPM Packaging, Inc. (22)
- Integra LifeSciences Corp. (NeuroSciences) (14)
- HUEL INC (12)
- IsoTis OrthoBiologics, Inc. (11)
- Joonsung Trading, Inc. (8)
- SEASPINE ORTHOPEDICS CORPORATION (6)
- Beaver-Visitec International, Inc. (6)
- FRESHPOINT CENTRAL FLORIDA, INC. (4)
- AVID Medical, Inc. (4)
- YEHUDA DISTRIBUTION LLC (3)

## Severity by product area

Class I share uses all retrieved records in that product type, including other or unclassified records.

| Product type | Class I | Class II | Class III | Other or unclassified | All records | Class I share |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Devices | 5 | 76 | 0 | 0 | 81 | 6% |
| Drugs | 1 | 30 | 1 | 1 | 33 | 3% |
| Food | 9 | 29 | 6 | 1 | 45 | 20% |

## Recall records by week

A week with a note is not comparable with a full week. No note does not prove a week is complete.

| Week of | Recall records | Class I | Coverage note |
| --- | ---: | ---: | --- |
| 2026-11-30 | 0 | 0 | starts before the window |
| 2026-12-07 | 46 | 10 |  |
| 2026-12-14 | 113 | 5 | runs past the openFDA update date |
| 2026-12-21 | 0 | 0 | runs past the openFDA update date |
| 2026-12-28 | 0 | 0 | runs past the window end; runs past the openFDA update date |

## Recall reason themes

Keyword grouping of the free-text reason (illustrative heuristic, not an FDA taxonomy).

![Recalls by reason theme](recall_themes.png)

| Theme | Recall records | Class I |
| --- | ---: | ---: |
| Contamination / particulate | 44 | 7 |
| Sterility | 32 | 0 |
| Manufacturing practice (CGMP) | 25 | 0 |
| Labeling / undeclared allergen | 21 | 2 |
| Other | 20 | 3 |
| Device defect / performance | 8 | 2 |
| Regulatory clearance | 5 | 1 |
| Potency / dissolution / stability | 2 | 0 |
| Software / cybersecurity | 2 | 0 |

No keyword matched 20 of 159 records (13%), including 3 Class I. They are counted as Other, so a named theme's count can be too low.

## Top reason theme by product area

| Product area | Recall records | Top theme | Share of area |
| --- | ---: | --- | ---: |
| Devices | 81 | Sterility | 37% |
| Drugs | 33 | Manufacturing practice (CGMP) | 76% |
| Food | 45 | Contamination / particulate | 51% |

## Top recalling firms by product area

| Product area | Firm | Recall records | Class I |
| --- | --- | ---: | ---: |
| Devices | Integra LifeSciences Corp. (NeuroSciences) | 14 | 0 |
| Devices | IsoTis OrthoBiologics, Inc. | 11 | 0 |
| Devices | Beaver-Visitec International, Inc. | 6 | 0 |
| Drugs | EPM Packaging, Inc. | 22 | 0 |
| Drugs | Granules Pharmaceuticals Inc. | 2 | 0 |
| Drugs | NxStage Medical | 2 | 0 |
| Food | HUEL INC | 12 | 0 |
| Food | Joonsung Trading, Inc. | 8 | 0 |
| Food | FRESHPOINT CENTRAL FLORIDA, INC. | 4 | 4 |

## Recall status

| Status | Recall records | Share |
| --- | ---: | ---: |
| Ongoing | 149 | 94% |
| Completed | 10 | 6% |

## Age of ongoing recall records

Days since initiation for records marked Ongoing. Missing, invalid or future initiation dates do not enter the age figures.

| Class | All ongoing records | Records with usable age | Median age (days) | Oldest (days) | Records over 90 days |
| --- | ---: | ---: | ---: | ---: | ---: |
| Class I | 14 | 14 | 58.5 | 317 | 3 |
| Class II | 130 | 130 | 60 | 144 | 6 |
| Class III | 3 | 3 | 57 | 61 | 0 |
| Not Yet Classified | 2 | 2 | 44.5 | 50 | 0 |

## Reason themes by month

Top reason themes overall (keyword heuristic, not an FDA taxonomy), by report month.

| Month | Contamination / particulate | Sterility | Manufacturing practice (CGMP) | Labeling / undeclared allergen | Other themes |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2026-12 | 44 | 32 | 25 | 21 | 37 |

## Class I share by month

Share of recall records classed as Class I (most serious) by report month. Recent months can be partial because records in this limited sample appear to arrive in batches (not confirmed as openFDA practice).

| Month | Recall records | Class I | Share |
| --- | ---: | ---: | ---: |
| 2026-12 | 159 | 15 | 9% |

![Top recalling firms](top_firms.png)

## Firm concentration

59 distinct firms have 159 recall records in the window. The top 5 firms account for 42% of recall records and 0% of Class I records.

- EPM Packaging, Inc.: 22
- Integra LifeSciences Corp. (NeuroSciences): 14
- HUEL INC: 12
- IsoTis OrthoBiologics, Inc.: 11
- Joonsung Trading, Inc.: 8

## Oldest ongoing recall records

Longest-open records marked Ongoing, by days since initiation.

| Recall number | Firm | Class | Initiated | Age (days) |
| --- | --- | --- | --- | ---: |
| H-0276-2027 | USA LESS Inc. | Class I | 2026-02-19 | 317 |
| Z-0563-2027 | Agilent Technologies Singapore (International) Pte Ltd | Class II | 2026-08-11 | 144 |
| Z-0564-2027 | Agilent Technologies Singapore (International) Pte Ltd | Class II | 2026-08-11 | 144 |
| Z-0565-2027 | Agilent Technologies Singapore (International) Pte Ltd | Class II | 2026-08-11 | 144 |
| Z-0573-2027 | Focus Medical, LLC | Class II | 2026-09-02 | 122 |

## Ongoing Class I notices, longest open first

14 ongoing Class I records in 9 groups (same firm, reason text, report date and product type; not an FDA event id). Showing 9. Window records only. Ongoing does not mean product is still on shelves. Not medical advice.

| Firm | Product type | Records | Days since initiation | Reason (start) |
| --- | --- | ---: | ---: | --- |
| USA LESS Inc. | Food | 1 | 317 | Presence of undeclared drug ingredient Tadalafil. |
| COMPACT MEDICAL INC. | Devices | 2 | 98 | A hole may develop in the bellows. If this happens, tidal volume can leak from the device  |
| Merit Medical Systems, Inc. | Devices | 1 | 87 | A quality issue may result in the radiopaque tip separating from catheter tip. |
| Datascope Corp. | Devices | 2 | 61 | Potential issue that may cause an Autofill Failure Alarm and may prevent therapy from star |
| Pioneer Frozen Foods, LLC | Food | 1 | 60 | Potential to be contaminated with Listeria monocytogenes |
| Armanino Foods of Distinction, Inc. | Food | 1 | 57 | Undeclared tree nuts (pine nuts). |
| Game Changer Products, LLC | Drugs | 1 | 53 | Marketed Without an Approved NDA/ANDA: Tainted with sildenafil and acetaminophen. |
| Buddy's Kitchen Inc | Food | 1 | 52 | Potential Listeria monocytogenes contamination. |
| FRESHPOINT CENTRAL FLORIDA, INC. | Food | 4 | 44 | Breakfast Sandwiches were produced using recalled biscuits from biscuits recalled due to p |

## Source data notes

Scope: the 159 recall records with a report date in the rolling window 2026-12-03 to 2027-01-02, not the whole archive (898 records keyed by recall_number; the archive keeps records after they leave the window); 2 of the window records have no recall_number and are not in the archive. Of the 159: 0 lack an initiation date, 0 have an unparseable date, 0 are reported before their initiation date, 0 lack a classification. Reporting lag requires both dates and a report date on or after initiation. Open-record age requires Ongoing status and an initiation date no later than the window end. Missing classification alone does not exclude a record from either calculation.

_Window total includes 2 recall records with no recall_number; they are reported here but cannot be keyed into the archive._

## Records without a recall number

Not in the archive, so lookups and change tracking do not cover them.

| Firm | Product type | Classification | Report date | Reason (cut to 90 characters) |
| --- | --- | --- | --- | --- |
| GLENMARK PHARMACEUTICALS INC | Drugs | Not Yet Classified | 20261209 | Defective Container: Glass ampul shatters when being opened. |
| Advanced Nutritional Supplements LLC | Food | Not Yet Classified | 20261209 | Product  contains 1,4-dimethylamylamine, or DMAA, not listed on the product label |

## Repeat recallers

Named firms with 3+ recall records in the window. Records without a firm name are excluded. Record counts are a review screen, not a finding about a firm.

| Firm | Recall records | Class I |
| --- | ---: | ---: |
| EPM Packaging, Inc. | 22 | 0 |
| Integra LifeSciences Corp. (NeuroSciences) | 14 | 0 |
| HUEL INC | 12 | 0 |
| IsoTis OrthoBiologics, Inc. | 11 | 0 |
| Joonsung Trading, Inc. | 8 | 0 |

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

This run asked openFDA again about 668 archived records reported before the window and still marked Ongoing: 668 were returned and 0 had a new status or classification. No change can also mean openFDA has not published an update yet; the endpoint dates are at the top.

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
| Class I | 117 | 12 | 10% (6% to 17%) |
| Class II | 584 | 31 | 5% (4% to 7%) |
| Class III | 40 | 30 | 75% (60% to 86%) |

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
| Class I | 15 | 3 | 12 | 0 |
| Class II | 135 | 92 | 43 | 0 |
| Class III | 7 | 2 | 5 | 0 |
| Not Yet Classified | 2 | 2 | 0 | 0 |

## Distribution text that names New Jersey

A text match on each record's distribution wording. "Names New Jersey" counts records that list it without saying "nationwide". "Neither" does not show a product stayed out of the state. Check the FDA record before acting on it. Counts are records, not recall events.

| Classification | Recall records | Says nationwide | Names New Jersey | Neither | Blank |
| --- | ---: | ---: | ---: | ---: | ---: |
| Class I | 15 | 3 | 1 | 11 | 0 |
| Class II | 135 | 92 | 2 | 41 | 0 |
| Class III | 7 | 2 | 0 | 5 | 0 |
| Not Yet Classified | 2 | 2 | 0 | 0 | 0 |

Class I records that name New Jersey (1 of 1 shown, by firm):

| Recall number | Firm | Product type |
| --- | --- | --- |
| Z-0495-2027 | Merit Medical Systems, Inc. | Devices |

## Highest-severity recall records in the window

- **Class I** (20261216): FRESHPOINT CENTRAL FLORIDA, INC. - Breakfast Sandwiches were produced using recalled biscuits from biscuits recalled due to possible contamination with Listeria monocytogenes) (4 recall records with the same firm, date and reason text)
- **Class I** (20261216): USA LESS Inc. - Presence of undeclared drug ingredient Tadalafil.
- **Class I** (20261209): Game Changer Products, LLC - Marketed Without an Approved NDA/ANDA: Tainted with sildenafil and acetaminophen.
- **Class I** (20261209): SK Food Group - Product contains biscuits that were recalled by the supplier due to potential Listeria monocytogenes contamination
- **Class I** (20261209): Pioneer Frozen Foods, LLC - Potential to be contaminated with Listeria monocytogenes

![Recall records per report date](recalls_last_30d.png)

![Recall records by severity class](recalls_by_class.png)

Data: [openFDA](https://open.fda.gov/) enforcement reports. Not medical advice.
