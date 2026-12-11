# FDA Recall Radar - daily report

Window: 2026-11-11 to 2026-12-11 (by report date). openFDA last_updated by endpoint: device 2026-12-02, drug 2026-12-02, food 2026-12-02. Generated 2026-12-11 12:07 UTC.

**398 recalls** across 4 active days.

> **Stale upstream data:** openFDA has not published for over 7 days (device 9 days, drug 9 days, food 9 days). Recent days may be missing here until it does.

## By severity

| Classification | Recalls |
| --- | ---: |
| Class I | 76 |
| Class II | 318 |
| Class III | 3 |

## By product area

| Product type | Recalls |
| --- | ---: |
| Devices | 257 |
| Drugs | 77 |
| Food | 64 |

## Reporting lag

Days from recall initiation to the enforcement report, over the 398 recalls in the window with both dates: median **44.0**, p90 75, longest 1713.

| Classification | Recalls | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Class I | 76 | 39.0 | 65 |
| Class II | 318 | 45.5 | 77 |
| Class III | 3 | 41 | 47 |

Lag distribution (recalls with both dates):

| Lag | Recalls | Share |
| --- | ---: | ---: |
| 0-14 days | 2 | 0.5% |
| 15-30 days | 119 | 29.9% |
| 31-60 days | 217 | 54.5% |
| 61-90 days | 30 | 7.5% |
| over 90 days | 30 | 7.5% |

Firms with the highest Class I share (3+ recalls in the window; small counts are noisy):

| Firm | Recalls | Class I | Class I share |
| --- | ---: | ---: | ---: |
| ONCE UPON A FARM PBC | 8 | 8 | 100.0% |
| ARROW INTERNATIONAL, LLC | 6 | 6 | 100.0% |
| Abbott Diabetes Care, Inc. | 3 | 3 | 100.0% |
| Frutas y Hortalizas del Sur S.A. | 3 | 3 | 100.0% |
| Pulmodyne Inc. | 3 | 3 | 100.0% |

Report-date concentration: 398 dated records in the sample across 4 report dates. The busiest date, 2026-11-11, accounts for 126/398 (31.7%). Records are not distinct recall events, and this does not establish openFDA's publication schedule.

Median gap between report dates: 7 days. Longest gaps:

| From | To | Days |
| --- | --- | ---: |
| 2026-11-11 | 2026-11-18 | 7 |
| 2026-11-18 | 2026-11-25 | 7 |
| 2026-11-25 | 2026-12-02 | 7 |

Median lag by report month (months with 10+ recalls; reflects openFDA batch timing):

| Report month | Recalls | Median lag (days) |
| --- | ---: | ---: |
| 2026-11 | 305 | 47 |
| 2026-12 | 93 | 42 |

Recall status by classification (current window; Ongoing means FDA has not yet terminated the recall, not that products remain on shelves):

| Classification | Recalls | Ongoing | Ongoing share |
| --- | ---: | ---: | ---: |
| Class I | 76 | 73 | 96.0% |
| Class II | 318 | 317 | 99.7% |
| Class III | 3 | 3 | 100.0% |
| Not Yet Classified | 1 | 1 | 100.0% |

Ongoing share by product type with 95% Wilson intervals (types under 10 recalls skipped; Ongoing means FDA has not terminated the recall; recent recalls are more likely to be open, so this mixes status with recall age):

| Product type | Recalls | Ongoing | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Devices | 257 | 257 | 100.0% | 98.5% to 100.0% |
| Drugs | 77 | 77 | 100.0% | 95.2% to 100.0% |
| Food | 64 | 60 | 93.8% | 85.0% to 97.5% |

Class I share by product type with 95% Wilson intervals (types under 10 recalls skipped; overlapping intervals are weak evidence of a real difference):

| Product type | Recalls | Class I | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Food | 64 | 38 | 59.4% | 47.1% to 70.5% |
| Devices | 257 | 36 | 14.0% | 10.3% to 18.8% |
| Drugs | 77 | 2 | 2.6% | 0.7% to 9.0% |

Class I concentration: 76 Class I recalls from 37 firms; the top 3 firms hold 36.8% (window only, exact firm names):

| Firm | Class I recalls |
| --- | ---: |
| Cardinal Health 200, LLC | 13 |
| ONCE UPON A FARM PBC | 8 |
| Medline Industries, LP | 7 |

Recalls by initiation month vs report month (window recalls with both dates; the latest initiation months are incomplete because reports arrive late, and old initiations appear only once reported):

| Month | Initiated | Reported |
| --- | ---: | ---: |
| 2026-03 | 2 | 0 |
| 2026-04 | 2 | 0 |
| 2026-05 | 3 | 0 |
| 2026-08 | 11 | 0 |
| 2026-09 | 95 | 0 |
| 2026-10 | 229 | 0 |
| 2026-11 | 38 | 305 |
| 2026-12 | 0 | 93 |

Open recalls by product type (Ongoing status, age since initiation; open means FDA has not terminated the recall, not that product is still on shelves):

| Product type | Open | Median age (days) | Oldest (days) | Open over 90 days |
| --- | ---: | ---: | ---: | ---: |
| Devices | 257 | 71 | 1736 | 42 |
| Drugs | 77 | 53 | 233 | 1 |
| Food | 60 | 49.5 | 289 | 5 |

Class I share by reason theme with 95% Wilson intervals (themes under 10 recalls skipped; themes come from a keyword heuristic, not an FDA taxonomy; heavily overlapping intervals are weak evidence of a real difference):

| Theme | Recalls | Class I | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Labeling / undeclared allergen | 46 | 22 | 47.8% | 34.1% to 61.9% |
| Device defect / performance | 52 | 23 | 44.2% | 31.6% to 57.7% |
| Contamination / particulate | 49 | 15 | 30.6% | 19.5% to 44.5% |
| Other | 132 | 13 | 9.8% | 5.9% to 16.1% |
| Software / cybersecurity | 32 | 3 | 9.4% | 3.2% to 24.2% |
| Manufacturing practice (CGMP) | 46 | 0 | 0.0% | 0.0% to 7.7% |
| Sterility | 17 | 0 | 0.0% | 0.0% to 18.4% |
| Regulatory clearance | 14 | 0 | 0.0% | 0.0% to 21.5% |
| Potency / dissolution / stability | 10 | 0 | 0.0% | 0.0% to 27.8% |

Firms recurring across report months in the archive: 17 of 238 firms appear in two or more report months (exact name match after trimming, archive period only, so a lower bound):

| Firm | Report months | Recalls |
| --- | ---: | ---: |
| MEDLINE INDUSTRIES, LP | 3 | 59 |
| BOSTON SCIENTIFIC CORPORATION | 3 | 8 |
| AVID MEDICAL, INC. | 3 | 5 |
| INTELERAD MEDICAL SYSTEMS INCORPORATED | 3 | 4 |
| AMERICAN HEALTH PACKAGING | 3 | 3 |

## Report date by weekday

records in this limited sample appear to arrive in batches (not confirmed as openFDA practice), so a concentration on one weekday may describe publication or collection timing, not when recalls happen. Current window only.

| Weekday | Recalls | Share |
| --- | ---: | ---: |
| Monday | 0 | 0.0% |
| Tuesday | 0 | 0.0% |
| Wednesday | 398 | 100.0% |
| Thursday | 0 | 0.0% |
| Friday | 0 | 0.0% |
| Saturday | 0 | 0.0% |
| Sunday | 0 | 0.0% |

## Recalls that look like one event

Grouping on exact firm, reason text, report date and class (a heuristic, not an FDA event id): 53 of 177 groups hold two or more recall numbers, covering 68.8% of recalls.

| Firm | Class | Recall numbers | Reason (start) |
| --- | --- | ---: | --- |
| VICTORY MEDICAL CENTER PHARMACY | Class II | 42 | lack of processing controls |
| CARDINAL HEALTH 200, LLC | Class II | 18 | kits include extension tubing sets recalled by supplier welmed. affected tubing  |
| HENRY SCHEIN INC. | Class II | 13 | products lack 510(k) clearance. |
| CARDINAL HEALTH 200, LLC | Class I | 11 | kits contain infusion sets which were recalled for performance issues. |
| MEDLINE INDUSTRIES, LP | Class II | 10 | convenience kits contain additional product codes and lots of recalled cliniclea |

Archive coverage by report month (whole archive; early months are partial because the archive only holds recalls fetched since this project started):

| Report month | Archived | Class I | Class I share |
| --- | ---: | ---: | ---: |
| 2026-10 | 266 | 29 | 10.9% |
| 2026-11 | 383 | 58 | 15.1% |
| 2026-12 | 92 | 30 | 32.6% |

Lag by product type (days, slowest first):

| Product type | Recalls | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Devices | 257 | 51 | 86 |
| Food | 64 | 33 | 79 |
| Drugs | 77 | 23 | 37 |

Reporting lag by reason theme (days, slowest median first; themes come from a keyword heuristic, not an FDA taxonomy, and long lags can reflect date errors):

| Theme | Recalls with lag | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Software / cybersecurity | 32 | 55 | 917 |
| Regulatory clearance | 14 | 55 | 55 |
| Other | 132 | 49 | 90 |
| Device defect / performance | 52 | 48 | 75 |
| Labeling / undeclared allergen | 46 | 41 | 97 |
| Contamination / particulate | 49 | 37 | 55 |
| Potency / dissolution / stability | 10 | 29 | 407 |
| Sterility | 17 | 28 | 71 |
| Manufacturing practice (CGMP) | 46 | 23 | 23 |

Recalls reported more than 60 days after initiation, by class (the cut-off is illustrative, not an FDA standard; long lags can also reflect date errors):

| Class | Recalls with lag | Slow | Share |
| --- | ---: | ---: | ---: |
| Not Yet Classified | 1 | 1 | 100.0% |
| Class II | 318 | 51 | 16.0% |
| Class I | 76 | 8 | 10.5% |
| Class III | 3 | 0 | 0.0% |

Slowest to reach the enforcement report (dates as published by openFDA; very long lags may be old recalls newly classified or source date errors):

| Recall | Firm | Class | Lag (days) |
| --- | --- | --- | ---: |
| Z-0428-2027 | Philips Ultrasound, LLC | Class II | 1713 |
| Z-0473-2027 | Philips Ultrasound, LLC | Class II | 1070 |
| Z-0320-2027 | Illumina, Inc. | Class II | 917 |
| Z-0321-2027 | Illumina, Inc. | Class II | 917 |
| Z-0322-2027 | Illumina, Inc. | Class II | 917 |

## Top recalling firms

- Victory Medical Center Pharmacy (42)
- Cardinal Health 200, LLC (31)
- Medline Industries, LP (27)
- Henry Schein Inc. (13)
- Physitemp Instruments, LLC (10)
- TransMedics, Inc. (10)
- RAYSEARCH LABORATORIES AB (9)
- ONCE UPON A FARM PBC (8)
- Baxter Healthcare Corporation (8)
- Siemens Medical Solutions USA, Inc (8)

## Severity by product area

| Product type | Class I | Class II | Class III | Class I share |
| --- | ---: | ---: | ---: | ---: |
| Devices | 36 | 219 | 2 | 14% |
| Drugs | 2 | 74 | 0 | 3% |
| Food | 38 | 25 | 1 | 59% |

## Recalls by week

| Week of | Recalls | Class I |
| --- | ---: | ---: |
| 2026-11-09 | 126 | 23 |
| 2026-11-16 | 107 | 8 |
| 2026-11-23 | 72 | 15 |
| 2026-11-30 | 93 | 30 |

## Recall reason themes

Keyword grouping of the free-text reason (illustrative heuristic, not an FDA taxonomy).

![Recalls by reason theme](recall_themes.png)

| Theme | Recalls | Class I |
| --- | ---: | ---: |
| Other | 132 | 13 |
| Device defect / performance | 52 | 23 |
| Contamination / particulate | 49 | 15 |
| Labeling / undeclared allergen | 46 | 22 |
| Manufacturing practice (CGMP) | 46 | 0 |
| Software / cybersecurity | 32 | 3 |
| Sterility | 17 | 0 |
| Regulatory clearance | 14 | 0 |
| Potency / dissolution / stability | 10 | 0 |

## Top reason theme by product area

| Product area | Recalls | Top theme | Share of area |
| --- | ---: | --- | ---: |
| Devices | 257 | Other | 42% |
| Drugs | 77 | Manufacturing practice (CGMP) | 60% |
| Food | 64 | Other | 38% |

## Top recalling firms by product area

| Product area | Firm | Recalls | Class I |
| --- | --- | ---: | ---: |
| Devices | Cardinal Health 200, LLC | 31 | 13 |
| Devices | Medline Industries, LP | 27 | 7 |
| Devices | Henry Schein Inc. | 13 | 0 |
| Drugs | Victory Medical Center Pharmacy | 42 | 0 |
| Drugs | ORL Labs LLC | 6 | 0 |
| Drugs | Fresenius Medical Care Renal Therapies Group, LLC | 5 | 0 |
| Food | ONCE UPON A FARM PBC | 8 | 8 |
| Food | Smith Teamaker, LLC | 4 | 0 |
| Food | Snack Right Super Foods, Inc. | 4 | 0 |

## Recall status

| Status | Recalls | Share |
| --- | ---: | ---: |
| Ongoing | 394 | 99% |
| Terminated | 3 | 1% |
| Completed | 1 | 0% |

## Age of open recalls

Days since initiation for recalls still marked Ongoing.

| Class | Open | Median age (days) | Oldest (days) | Open > 90 days |
| --- | ---: | ---: | ---: | ---: |
| Class I | 73 | 58 | 289 | 5 |
| Class II | 317 | 65 | 1736 | 43 |
| Class III | 3 | 56 | 64 | 0 |
| Not Yet Classified | 1 | 79 | 79 | 0 |

## Reason themes by month

Top reason themes overall (keyword heuristic, not an FDA taxonomy), by report month.

| Month | Other | Device defect / performance | Contamination / particulate | Labeling / undeclared allergen | Other themes |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2026-11 | 101 | 31 | 45 | 30 | 98 |
| 2026-12 | 31 | 21 | 4 | 16 | 21 |

## Class I share by month

Share of recalls classed as Class I (most serious) by report month. Recent months can be partial because records in this limited sample appear to arrive in batches (not confirmed as openFDA practice).

| Month | Recalls | Class I | Share |
| --- | ---: | ---: | ---: |
| 2026-11 | 305 | 46 | 15% |
| 2026-12 | 93 | 30 | 32% |

![Top recalling firms](top_firms.png)

## Firm concentration

148 distinct firms have 398 recall records in the window. The top 5 firms account for 31% of recalls and 26% of Class I recalls.

- Victory Medical Center Pharmacy: 42
- Cardinal Health 200, LLC: 31
- Medline Industries, LP: 27
- Henry Schein Inc.: 13
- Physitemp Instruments, LLC: 10

## Oldest open recalls

Longest-open recalls still marked Ongoing, by days since initiation.

| Recall | Firm | Class | Initiated | Age (days) |
| --- | --- | --- | --- | ---: |
| Z-0428-2027 | Philips Ultrasound, LLC | Class II | 2022-03-11 | 1736 |
| Z-0473-2027 | Philips Ultrasound, LLC | Class II | 2023-12-21 | 1086 |
| Z-0321-2027 | Illumina, Inc. | Class II | 2024-05-08 | 947 |
| Z-0324-2027 | Illumina, Inc. | Class II | 2024-05-08 | 947 |
| Z-0323-2027 | Illumina, Inc. | Class II | 2024-05-08 | 947 |

## Source data notes

Scope: the 398 recalls with a report date in the rolling window 2026-11-11 to 2026-12-11, not the whole archive (741 recalls keyed by recall_number, which keeps recalls after they leave the window); 2 of the window recalls have no recall_number and are not in the archive. Of the 398: 0 lack an initiation date, 0 have an unparseable date, 0 are reported before their initiation date, 0 lack a classification. Lag and age sections skip those records.

_Window total includes 2 recalls with no recall_number; they are reported here but cannot be keyed into the archive._

## Repeat recallers

Firms with 3+ recalls in the window (a supplier-risk signal).

| Firm | Recalls | Class I |
| --- | ---: | ---: |
| Victory Medical Center Pharmacy | 42 | 0 |
| Cardinal Health 200, LLC | 31 | 13 |
| Medline Industries, LP | 27 | 7 |
| Henry Schein Inc. | 13 | 0 |
| Physitemp Instruments, LLC | 10 | 0 |

## Highest-severity recalls in the window

- **Class I** (20261202): NATURAL FOOD INGREDIENTS INC - Organic Date Powder positive for Salmonella
- **Class I** (20261202): Ana Salazar Modela Tu Cuerpo - Lipofit Extreme 2.0 Fat Burner contains fluoxetine in the daytime (am) tablets and 2,4-dinitrophenol in the nighttime (pm) tablets not listed on the product label.
- **Class I** (20261202): ONCE UPON A FARM PBC - Potential choking hazard due to product formulation.
- **Class I** (20261202): ONCE UPON A FARM PBC - Potential choking hazard due to product formulation.
- **Class I** (20261202): ONCE UPON A FARM PBC - Potential choking hazard due to product formulation.

![Recalls per day](recalls_last_30d.png)

![Recalls by severity class](recalls_by_class.png)

Data: [openFDA](https://open.fda.gov/) enforcement reports. Not medical advice.
