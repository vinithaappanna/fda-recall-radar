# FDA Recall Radar - daily report

Window: 2026-11-04 to 2026-12-04 (by report date). openFDA last_updated by endpoint: device 2026-11-25, drug 2026-11-25, food 2026-11-25. Generated 2026-12-04 15:04 UTC.

**379 recalls** across 4 active days.

> **Stale upstream data:** openFDA has not published for over 7 days (device 9 days, drug 9 days, food 9 days). Recent days may be missing here until it does.

## By severity

| Classification | Recalls |
| --- | ---: |
| Class I | 55 |
| Class II | 316 |
| Class III | 6 |

## By product area

| Product type | Recalls |
| --- | ---: |
| Devices | 213 |
| Drugs | 110 |
| Food | 56 |

## Reporting lag

Days from recall initiation to the enforcement report, over the 379 recalls in the window with both dates: median **43**, p90 68, longest 1713.

| Classification | Recalls | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Class I | 55 | 47 | 87 |
| Class II | 316 | 43.0 | 68 |
| Class III | 6 | 24.0 | 41 |

Lag distribution (recalls with both dates):

| Lag | Recalls | Share |
| --- | ---: | ---: |
| 0-14 days | 4 | 1.1% |
| 15-30 days | 117 | 30.9% |
| 31-60 days | 208 | 54.9% |
| 61-90 days | 24 | 6.3% |
| over 90 days | 26 | 6.9% |

Firms with the highest Class I share (3+ recalls in the window; small counts are noisy):

| Firm | Recalls | Class I | Class I share |
| --- | ---: | ---: | ---: |
| Abiomed, Inc. | 3 | 3 | 100.0% |
| Frutas y Hortalizas del Sur S.A. | 3 | 3 | 100.0% |
| GF Blends Inc | 3 | 3 | 100.0% |
| Oliva on Main | 3 | 3 | 100.0% |
| Cardinal Health 200, LLC | 31 | 13 | 41.9% |

Publication rhythm: recalls in the window carry 4 distinct report dates, median gap 7 days. records in this limited sample appear to arrive in batches (not confirmed as openFDA practice). Longest gaps:

| From | To | Days |
| --- | --- | ---: |
| 2026-11-04 | 2026-11-11 | 7 |
| 2026-11-11 | 2026-11-18 | 7 |
| 2026-11-18 | 2026-11-25 | 7 |

Median lag by report month (months with 10+ recalls; reflects openFDA batch timing):

| Report month | Recalls | Median lag (days) |
| --- | ---: | ---: |
| 2026-11 | 379 | 43 |

Recall status by classification (current window; Ongoing means FDA has not yet terminated the recall, not that products remain on shelves):

| Classification | Recalls | Ongoing | Ongoing share |
| --- | ---: | ---: | ---: |
| Class I | 55 | 52 | 94.5% |
| Class II | 316 | 316 | 100.0% |
| Class III | 6 | 6 | 100.0% |
| Not Yet Classified | 2 | 2 | 100.0% |

Ongoing share by product type with 95% Wilson intervals (types under 10 recalls skipped; Ongoing means FDA has not terminated the recall; recent recalls are more likely to be open, so this mixes status with recall age):

| Product type | Recalls | Ongoing | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Devices | 213 | 213 | 100.0% | 98.2% to 100.0% |
| Drugs | 110 | 110 | 100.0% | 96.6% to 100.0% |
| Food | 56 | 53 | 94.6% | 85.4% to 98.2% |

Class I share by product type with 95% Wilson intervals (types under 10 recalls skipped; overlapping intervals are weak evidence of a real difference):

| Product type | Recalls | Class I | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Food | 56 | 34 | 60.7% | 47.6% to 72.4% |
| Devices | 213 | 20 | 9.4% | 6.2% to 14.1% |
| Drugs | 110 | 1 | 0.9% | 0.2% to 5.0% |

Class I concentration: 55 Class I recalls from 33 firms; the top 3 firms hold 34.5% (window only, exact firm names):

| Firm | Class I recalls |
| --- | ---: |
| Cardinal Health 200, LLC | 13 |
| Abiomed, Inc. | 3 |
| Frutas y Hortalizas del Sur S.A. | 3 |

Recalls by initiation month vs report month (window recalls with both dates; the latest initiation months are incomplete because reports arrive late, and old initiations appear only once reported):

| Month | Initiated | Reported |
| --- | ---: | ---: |
| 2026-01 | 1 | 0 |
| 2026-02 | 1 | 0 |
| 2026-04 | 2 | 0 |
| 2026-05 | 4 | 0 |
| 2026-08 | 9 | 0 |
| 2026-09 | 132 | 0 |
| 2026-10 | 204 | 0 |
| 2026-11 | 10 | 379 |

Open recalls by product type (Ongoing status, age since initiation; open means FDA has not terminated the recall, not that product is still on shelves):

| Product type | Open | Median age (days) | Oldest (days) | Open over 90 days |
| --- | ---: | ---: | ---: | ---: |
| Devices | 213 | 71 | 1729 | 28 |
| Drugs | 110 | 46 | 226 | 1 |
| Food | 53 | 52 | 282 | 5 |

Class I share by reason theme with 95% Wilson intervals (themes under 10 recalls skipped; themes come from a keyword heuristic, not an FDA taxonomy; heavily overlapping intervals are weak evidence of a real difference):

| Theme | Recalls | Class I | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Labeling / undeclared allergen | 41 | 19 | 46.3% | 32.1% to 61.3% |
| Device defect / performance | 34 | 14 | 41.2% | 26.4% to 57.8% |
| Contamination / particulate | 47 | 15 | 31.9% | 20.4% to 46.2% |
| Potency / dissolution / stability | 16 | 3 | 18.8% | 6.6% to 43.0% |
| Other | 104 | 4 | 3.9% | 1.5% to 9.5% |
| Manufacturing practice (CGMP) | 68 | 0 | 0.0% | 0.0% to 5.3% |
| Software / cybersecurity | 35 | 0 | 0.0% | 0.0% to 9.9% |
| Sterility | 20 | 0 | 0.0% | 0.0% to 16.1% |
| Regulatory clearance | 14 | 0 | 0.0% | 0.0% to 21.5% |

Firms recurring across report months in the archive: 14 of 200 firms appear in two or more report months (exact name match after trimming, archive period only, so a lower bound):

| Firm | Report months | Recalls |
| --- | ---: | ---: |
| MEDLINE INDUSTRIES, LP | 2 | 42 |
| BAXTER HEALTHCARE CORPORATION | 2 | 9 |
| AVID MEDICAL, INC. | 2 | 4 |
| PHILIPS ULTRASOUND, LLC | 2 | 4 |
| B BRAUN MEDICAL INC | 2 | 3 |

## Report date by weekday

records in this limited sample appear to arrive in batches (not confirmed as openFDA practice), so a concentration on one weekday may describe publication or collection timing, not when recalls happen. Current window only.

| Weekday | Recalls | Share |
| --- | ---: | ---: |
| Monday | 0 | 0.0% |
| Tuesday | 0 | 0.0% |
| Wednesday | 379 | 100.0% |
| Thursday | 0 | 0.0% |
| Friday | 0 | 0.0% |
| Saturday | 0 | 0.0% |
| Sunday | 0 | 0.0% |

## Recalls that look like one event

Grouping on exact firm, reason text, report date and class (a heuristic, not an FDA event id): 48 of 161 groups hold two or more recall numbers, covering 70.2% of recalls.

| Firm | Class | Recall numbers | Reason (start) |
| --- | --- | ---: | --- |
| VICTORY MEDICAL CENTER PHARMACY | Class II | 42 | lack of processing controls |
| ABC COMPOUNDING CO., INC. | Class II | 19 | cgmp deviations |
| CARDINAL HEALTH 200, LLC | Class II | 18 | kits include extension tubing sets recalled by supplier welmed. affected tubing  |
| HENRY SCHEIN INC. | Class II | 13 | products lack 510(k) clearance. |
| CARDINAL HEALTH 200, LLC | Class I | 11 | kits contain infusion sets which were recalled for performance issues. |

Archive coverage by report month (whole archive; early months are partial because the archive only holds recalls fetched since this project started):

| Report month | Archived | Class I | Class I share |
| --- | ---: | ---: | ---: |
| 2026-10 | 266 | 29 | 10.9% |
| 2026-11 | 377 | 55 | 14.6% |

Lag by product type (days, slowest first):

| Product type | Recalls | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Devices | 213 | 51 | 90 |
| Food | 56 | 36 | 79 |
| Drugs | 110 | 23 | 43 |

Reporting lag by reason theme (days, slowest median first; themes come from a keyword heuristic, not an FDA taxonomy, and long lags can reflect date errors):

| Theme | Recalls with lag | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Sterility | 20 | 55 | 64 |
| Regulatory clearance | 14 | 55 | 55 |
| Other | 104 | 49.5 | 92 |
| Device defect / performance | 34 | 48 | 75 |
| Software / cybersecurity | 35 | 41 | 917 |
| Labeling / undeclared allergen | 41 | 40 | 167 |
| Contamination / particulate | 47 | 37 | 55 |
| Potency / dissolution / stability | 16 | 31 | 47 |
| Manufacturing practice (CGMP) | 68 | 23 | 43 |

Recalls reported more than 60 days after initiation, by class (the cut-off is illustrative, not an FDA standard; long lags can also reflect date errors):

| Class | Recalls with lag | Slow | Share |
| --- | ---: | ---: | ---: |
| Not Yet Classified | 2 | 1 | 50.0% |
| Class II | 316 | 42 | 13.3% |
| Class I | 55 | 7 | 12.7% |
| Class III | 6 | 0 | 0.0% |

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
- ABC Compounding Co., Inc. (19)
- Henry Schein Inc. (13)
- PHILIPS MEDICAL SYSTEMS NEDERLAND B.V. (11)
- Physitemp Instruments, LLC (10)
- TransMedics, Inc. (10)
- Medline Industries, LP (10)
- RAYSEARCH LABORATORIES AB (9)
- Baxter Healthcare Corporation (8)

## Severity by product area

| Product type | Class I | Class II | Class III | Class I share |
| --- | ---: | ---: | ---: | ---: |
| Devices | 20 | 192 | 1 | 9% |
| Drugs | 1 | 104 | 4 | 1% |
| Food | 34 | 20 | 1 | 62% |

## Recalls by week

| Week of | Recalls | Class I |
| --- | ---: | ---: |
| 2026-11-02 | 79 | 12 |
| 2026-11-09 | 126 | 23 |
| 2026-11-16 | 107 | 8 |
| 2026-11-23 | 67 | 12 |

## Recall reason themes

Keyword grouping of the free-text reason (illustrative heuristic, not an FDA taxonomy).

![Recalls by reason theme](recall_themes.png)

| Theme | Recalls | Class I |
| --- | ---: | ---: |
| Other | 104 | 4 |
| Manufacturing practice (CGMP) | 68 | 0 |
| Contamination / particulate | 47 | 15 |
| Labeling / undeclared allergen | 41 | 19 |
| Software / cybersecurity | 35 | 0 |
| Device defect / performance | 34 | 14 |
| Sterility | 20 | 0 |
| Potency / dissolution / stability | 16 | 3 |
| Regulatory clearance | 14 | 0 |

## Top reason theme by product area

| Product area | Recalls | Top theme | Share of area |
| --- | ---: | --- | ---: |
| Devices | 213 | Other | 42% |
| Drugs | 110 | Manufacturing practice (CGMP) | 62% |
| Food | 56 | Labeling / undeclared allergen | 43% |

## Top recalling firms by product area

| Product area | Firm | Recalls | Class I |
| --- | --- | ---: | ---: |
| Devices | Cardinal Health 200, LLC | 31 | 13 |
| Devices | Henry Schein Inc. | 13 | 0 |
| Devices | PHILIPS MEDICAL SYSTEMS NEDERLAND B.V. | 11 | 0 |
| Drugs | Victory Medical Center Pharmacy | 42 | 0 |
| Drugs | ABC Compounding Co., Inc. | 19 | 0 |
| Drugs | ORL Labs LLC | 6 | 0 |
| Food | Smith Teamaker, LLC | 4 | 0 |
| Food | Snack Right Super Foods, Inc. | 4 | 0 |
| Food | Frutas y Hortalizas del Sur S.A. | 3 | 3 |

## Recall status

| Status | Recalls | Share |
| --- | ---: | ---: |
| Ongoing | 376 | 99% |
| Terminated | 3 | 1% |

## Age of open recalls

Days since initiation for recalls still marked Ongoing.

| Class | Open | Median age (days) | Oldest (days) | Open > 90 days |
| --- | ---: | ---: | ---: | ---: |
| Class I | 52 | 65 | 282 | 4 |
| Class II | 316 | 63 | 1729 | 30 |
| Class III | 6 | 54 | 57 | 0 |
| Not Yet Classified | 2 | 49.5 | 72 | 0 |

## Reason themes by month

Top reason themes overall (keyword heuristic, not an FDA taxonomy), by report month.

| Month | Other | Manufacturing practice (CGMP) | Contamination / particulate | Labeling / undeclared allergen | Other themes |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2026-11 | 104 | 68 | 47 | 41 | 119 |

## Class I share by month

Share of recalls classed as Class I (most serious) by report month. Recent months can be partial because records in this limited sample appear to arrive in batches (not confirmed as openFDA practice).

| Month | Recalls | Class I | Share |
| --- | ---: | ---: | ---: |
| 2026-11 | 379 | 55 | 15% |

![Top recalling firms](top_firms.png)

## Firm concentration

139 distinct firms have 379 recall records in the window. The top 5 firms account for 31% of recalls and 24% of Class I recalls.

- Victory Medical Center Pharmacy: 42
- Cardinal Health 200, LLC: 31
- ABC Compounding Co., Inc.: 19
- Henry Schein Inc.: 13
- PHILIPS MEDICAL SYSTEMS NEDERLAND B.V.: 11

## Oldest open recalls

Longest-open recalls still marked Ongoing, by days since initiation.

| Recall | Firm | Class | Initiated | Age (days) |
| --- | --- | --- | --- | ---: |
| Z-0428-2027 | Philips Ultrasound, LLC | Class II | 2022-03-11 | 1729 |
| Z-0473-2027 | Philips Ultrasound, LLC | Class II | 2023-12-21 | 1079 |
| Z-0321-2027 | Illumina, Inc. | Class II | 2024-05-08 | 940 |
| Z-0324-2027 | Illumina, Inc. | Class II | 2024-05-08 | 940 |
| Z-0323-2027 | Illumina, Inc. | Class II | 2024-05-08 | 940 |

## Source data notes

Scope: the 379 recalls with a report date in the rolling window 2026-11-04 to 2026-12-04, not the whole archive (643 recalls keyed by recall_number, which keeps recalls after they leave the window); 2 of the window recalls have no recall_number and are not in the archive. Of the 379: 0 lack an initiation date, 0 have an unparseable date, 0 are reported before their initiation date, 0 lack a classification. Lag and age sections skip those records.

_Window total includes 2 recalls with no recall_number; they are reported here but cannot be keyed into the archive._

## Repeat recallers

Firms with 3+ recalls in the window (a supplier-risk signal).

| Firm | Recalls | Class I |
| --- | ---: | ---: |
| Victory Medical Center Pharmacy | 42 | 0 |
| Cardinal Health 200, LLC | 31 | 13 |
| ABC Compounding Co., Inc. | 19 | 0 |
| Henry Schein Inc. | 13 | 0 |
| PHILIPS MEDICAL SYSTEMS NEDERLAND B.V. | 11 | 0 |

## Highest-severity recalls in the window

- **Class I** (20261125): Frutas y Hortalizas del Sur S.A. - Potential E. coli O145:H28 Contamination
- **Class I** (20261125): Eros Apothecary - Undeclared tadalafil
- **Class I** (20261125): Frutas y Hortalizas del Sur S.A. - Potential E. coli O145:H28 Contamination
- **Class I** (20261125): Ever Fresh Fruit Company LLC - undeclared sesame.
- **Class I** (20261125): BioQuad LLC - Dietary supplement contains undeclared Milk

![Recalls per day](recalls_last_30d.png)

![Recalls by severity class](recalls_by_class.png)

Data: [openFDA](https://open.fda.gov/) enforcement reports. Not medical advice.
