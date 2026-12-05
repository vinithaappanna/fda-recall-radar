# FDA Recall Radar - daily report

Window: 2026-11-05 to 2026-12-05 (by report date). openFDA last_updated by endpoint: device 2026-11-25, drug 2026-11-25, food 2026-11-25. Generated 2026-12-05 12:03 UTC.

**300 recalls** across 3 active days.

> **Stale upstream data:** openFDA has not published for over 7 days (device 10 days, drug 10 days, food 10 days). Recent days may be missing here until it does.

## By severity

| Classification | Recalls |
| --- | ---: |
| Class I | 43 |
| Class II | 253 |
| Class III | 2 |

## By product area

| Product type | Recalls |
| --- | ---: |
| Devices | 182 |
| Drugs | 74 |
| Food | 44 |

## Reporting lag

Days from recall initiation to the enforcement report, over the 300 recalls in the window with both dates: median **47.0**, p90 79, longest 1713.

| Classification | Recalls | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Class I | 43 | 48 | 87 |
| Class II | 253 | 47 | 75 |
| Class III | 2 | 28.5 | 41 |

Lag distribution (recalls with both dates):

| Lag | Recalls | Share |
| --- | ---: | ---: |
| 0-14 days | 2 | 0.7% |
| 15-30 days | 88 | 29.3% |
| 31-60 days | 163 | 54.3% |
| 61-90 days | 22 | 7.3% |
| over 90 days | 25 | 8.3% |

Firms with the highest Class I share (3+ recalls in the window; small counts are noisy):

| Firm | Recalls | Class I | Class I share |
| --- | ---: | ---: | ---: |
| Frutas y Hortalizas del Sur S.A. | 3 | 3 | 100.0% |
| Cardinal Health 200, LLC | 31 | 13 | 41.9% |

Publication rhythm: recalls in the window carry 3 distinct report dates, median gap 7 days. records in this limited sample appear to arrive in batches (not confirmed as openFDA practice). Longest gaps:

| From | To | Days |
| --- | --- | ---: |
| 2026-11-11 | 2026-11-18 | 7 |
| 2026-11-18 | 2026-11-25 | 7 |

Median lag by report month (months with 10+ recalls; reflects openFDA batch timing):

| Report month | Recalls | Median lag (days) |
| --- | ---: | ---: |
| 2026-11 | 300 | 47 |

Recall status by classification (current window; Ongoing means FDA has not yet terminated the recall, not that products remain on shelves):

| Classification | Recalls | Ongoing | Ongoing share |
| --- | ---: | ---: | ---: |
| Class I | 43 | 40 | 93.0% |
| Class II | 253 | 253 | 100.0% |
| Class III | 2 | 2 | 100.0% |
| Not Yet Classified | 2 | 2 | 100.0% |

Ongoing share by product type with 95% Wilson intervals (types under 10 recalls skipped; Ongoing means FDA has not terminated the recall; recent recalls are more likely to be open, so this mixes status with recall age):

| Product type | Recalls | Ongoing | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Devices | 182 | 182 | 100.0% | 97.9% to 100.0% |
| Drugs | 74 | 74 | 100.0% | 95.1% to 100.0% |
| Food | 44 | 41 | 93.2% | 81.8% to 97.7% |

Class I share by product type with 95% Wilson intervals (types under 10 recalls skipped; overlapping intervals are weak evidence of a real difference):

| Product type | Recalls | Class I | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Food | 44 | 25 | 56.8% | 42.2% to 70.3% |
| Devices | 182 | 17 | 9.3% | 5.9% to 14.4% |
| Drugs | 74 | 1 | 1.4% | 0.2% to 7.3% |

Class I concentration: 43 Class I recalls from 27 firms; the top 3 firms hold 41.9% (window only, exact firm names):

| Firm | Class I recalls |
| --- | ---: |
| Cardinal Health 200, LLC | 13 |
| Frutas y Hortalizas del Sur S.A. | 3 |
| Krasnyi Oktyabr Inc | 2 |

Recalls by initiation month vs report month (window recalls with both dates; the latest initiation months are incomplete because reports arrive late, and old initiations appear only once reported):

| Month | Initiated | Reported |
| --- | ---: | ---: |
| 2026-01 | 1 | 0 |
| 2026-02 | 1 | 0 |
| 2026-04 | 2 | 0 |
| 2026-05 | 3 | 0 |
| 2026-08 | 9 | 0 |
| 2026-09 | 86 | 0 |
| 2026-10 | 172 | 0 |
| 2026-11 | 10 | 300 |

Open recalls by product type (Ongoing status, age since initiation; open means FDA has not terminated the recall, not that product is still on shelves):

| Product type | Open | Median age (days) | Oldest (days) | Open over 90 days |
| --- | ---: | ---: | ---: | ---: |
| Devices | 182 | 68 | 1730 | 27 |
| Drugs | 74 | 47 | 227 | 1 |
| Food | 41 | 52 | 283 | 3 |

Class I share by reason theme with 95% Wilson intervals (themes under 10 recalls skipped; themes come from a keyword heuristic, not an FDA taxonomy; heavily overlapping intervals are weak evidence of a real difference):

| Theme | Recalls | Class I | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Device defect / performance | 31 | 14 | 45.2% | 29.2% to 62.2% |
| Labeling / undeclared allergen | 29 | 12 | 41.4% | 25.5% to 59.3% |
| Contamination / particulate | 41 | 13 | 31.7% | 19.6% to 47.0% |
| Other | 101 | 4 | 4.0% | 1.6% to 9.7% |
| Manufacturing practice (CGMP) | 46 | 0 | 0.0% | 0.0% to 7.7% |
| Software / cybersecurity | 18 | 0 | 0.0% | 0.0% to 17.6% |
| Regulatory clearance | 14 | 0 | 0.0% | 0.0% to 21.5% |
| Sterility | 12 | 0 | 0.0% | 0.0% to 24.2% |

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
| Wednesday | 300 | 100.0% |
| Thursday | 0 | 0.0% |
| Friday | 0 | 0.0% |
| Saturday | 0 | 0.0% |
| Sunday | 0 | 0.0% |

## Recalls that look like one event

Grouping on exact firm, reason text, report date and class (a heuristic, not an FDA event id): 37 of 125 groups hold two or more recall numbers, covering 70.7% of recalls.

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
| 2026-11 | 377 | 55 | 14.6% |

Lag by product type (days, slowest first):

| Product type | Recalls | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Devices | 182 | 55 | 187 |
| Food | 44 | 32.5 | 79 |
| Drugs | 74 | 23 | 37 |

Reporting lag by reason theme (days, slowest median first; themes come from a keyword heuristic, not an FDA taxonomy, and long lags can reflect date errors):

| Theme | Recalls with lag | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Software / cybersecurity | 18 | 68 | 917 |
| Regulatory clearance | 14 | 55 | 55 |
| Other | 101 | 51 | 92 |
| Device defect / performance | 31 | 48 | 75 |
| Labeling / undeclared allergen | 29 | 41 | 219 |
| Contamination / particulate | 41 | 37 | 55 |
| Sterility | 12 | 28 | 64 |
| Manufacturing practice (CGMP) | 46 | 23 | 23 |

Recalls reported more than 60 days after initiation, by class (the cut-off is illustrative, not an FDA standard; long lags can also reflect date errors):

| Class | Recalls with lag | Slow | Share |
| --- | ---: | ---: | ---: |
| Not Yet Classified | 2 | 1 | 50.0% |
| Class II | 253 | 40 | 15.8% |
| Class I | 43 | 6 | 14.0% |
| Class III | 2 | 0 | 0.0% |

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
- Henry Schein Inc. (13)
- Physitemp Instruments, LLC (10)
- TransMedics, Inc. (10)
- Medline Industries, LP (10)
- RAYSEARCH LABORATORIES AB (9)
- Baxter Healthcare Corporation (8)
- Siemens Medical Solutions USA, Inc (8)
- Vesco Medical Llc (7)

## Severity by product area

| Product type | Class I | Class II | Class III | Class I share |
| --- | ---: | ---: | ---: | ---: |
| Devices | 17 | 164 | 1 | 9% |
| Drugs | 1 | 72 | 0 | 1% |
| Food | 25 | 17 | 1 | 58% |

## Recalls by week

| Week of | Recalls | Class I |
| --- | ---: | ---: |
| 2026-11-09 | 126 | 23 |
| 2026-11-16 | 107 | 8 |
| 2026-11-23 | 67 | 12 |

## Recall reason themes

Keyword grouping of the free-text reason (illustrative heuristic, not an FDA taxonomy).

![Recalls by reason theme](recall_themes.png)

| Theme | Recalls | Class I |
| --- | ---: | ---: |
| Other | 101 | 4 |
| Manufacturing practice (CGMP) | 46 | 0 |
| Contamination / particulate | 41 | 13 |
| Device defect / performance | 31 | 14 |
| Labeling / undeclared allergen | 29 | 12 |
| Software / cybersecurity | 18 | 0 |
| Regulatory clearance | 14 | 0 |
| Sterility | 12 | 0 |
| Potency / dissolution / stability | 8 | 0 |

## Top reason theme by product area

| Product area | Recalls | Top theme | Share of area |
| --- | ---: | --- | ---: |
| Devices | 182 | Other | 48% |
| Drugs | 74 | Manufacturing practice (CGMP) | 62% |
| Food | 44 | Labeling / undeclared allergen | 39% |

## Top recalling firms by product area

| Product area | Firm | Recalls | Class I |
| --- | --- | ---: | ---: |
| Devices | Cardinal Health 200, LLC | 31 | 13 |
| Devices | Henry Schein Inc. | 13 | 0 |
| Devices | Medline Industries, LP | 10 | 0 |
| Drugs | Victory Medical Center Pharmacy | 42 | 0 |
| Drugs | ORL Labs LLC | 6 | 0 |
| Drugs | Fresenius Medical Care Renal Therapies Group, LLC | 5 | 0 |
| Food | Smith Teamaker, LLC | 4 | 0 |
| Food | Snack Right Super Foods, Inc. | 4 | 0 |
| Food | Frutas y Hortalizas del Sur S.A. | 3 | 3 |

## Recall status

| Status | Recalls | Share |
| --- | ---: | ---: |
| Ongoing | 297 | 99% |
| Terminated | 3 | 1% |

## Age of open recalls

Days since initiation for recalls still marked Ongoing.

| Class | Open | Median age (days) | Oldest (days) | Open > 90 days |
| --- | ---: | ---: | ---: | ---: |
| Class I | 40 | 65 | 283 | 3 |
| Class II | 253 | 61 | 1730 | 28 |
| Class III | 2 | 49 | 58 | 0 |
| Not Yet Classified | 2 | 50.5 | 73 | 0 |

## Reason themes by month

Top reason themes overall (keyword heuristic, not an FDA taxonomy), by report month.

| Month | Other | Manufacturing practice (CGMP) | Contamination / particulate | Device defect / performance | Other themes |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2026-11 | 101 | 46 | 41 | 31 | 81 |

## Class I share by month

Share of recalls classed as Class I (most serious) by report month. Recent months can be partial because records in this limited sample appear to arrive in batches (not confirmed as openFDA practice).

| Month | Recalls | Class I | Share |
| --- | ---: | ---: | ---: |
| 2026-11 | 300 | 43 | 14% |

![Top recalling firms](top_firms.png)

## Firm concentration

109 distinct firms have 300 recall records in the window. The top 5 firms account for 35% of recalls and 30% of Class I recalls.

- Victory Medical Center Pharmacy: 42
- Cardinal Health 200, LLC: 31
- Henry Schein Inc.: 13
- Medline Industries, LP: 10
- Physitemp Instruments, LLC: 10

## Oldest open recalls

Longest-open recalls still marked Ongoing, by days since initiation.

| Recall | Firm | Class | Initiated | Age (days) |
| --- | --- | --- | --- | ---: |
| Z-0428-2027 | Philips Ultrasound, LLC | Class II | 2022-03-11 | 1730 |
| Z-0473-2027 | Philips Ultrasound, LLC | Class II | 2023-12-21 | 1080 |
| Z-0321-2027 | Illumina, Inc. | Class II | 2024-05-08 | 941 |
| Z-0324-2027 | Illumina, Inc. | Class II | 2024-05-08 | 941 |
| Z-0323-2027 | Illumina, Inc. | Class II | 2024-05-08 | 941 |

## Source data notes

Scope: the 300 recalls with a report date in the rolling window 2026-11-05 to 2026-12-05, not the whole archive (643 recalls keyed by recall_number, which keeps recalls after they leave the window); 2 of the window recalls have no recall_number and are not in the archive. Of the 300: 0 lack an initiation date, 0 have an unparseable date, 0 are reported before their initiation date, 0 lack a classification. Lag and age sections skip those records.

_Window total includes 2 recalls with no recall_number; they are reported here but cannot be keyed into the archive._

## Repeat recallers

Firms with 3+ recalls in the window (a supplier-risk signal).

| Firm | Recalls | Class I |
| --- | ---: | ---: |
| Victory Medical Center Pharmacy | 42 | 0 |
| Cardinal Health 200, LLC | 31 | 13 |
| Henry Schein Inc. | 13 | 0 |
| Medline Industries, LP | 10 | 0 |
| Physitemp Instruments, LLC | 10 | 0 |

## Highest-severity recalls in the window

- **Class I** (20261125): Frutas y Hortalizas del Sur S.A. - Potential E. coli O145:H28 Contamination
- **Class I** (20261125): Eros Apothecary - Undeclared tadalafil
- **Class I** (20261125): Frutas y Hortalizas del Sur S.A. - Potential E. coli O145:H28 Contamination
- **Class I** (20261125): Ever Fresh Fruit Company LLC - undeclared sesame.
- **Class I** (20261125): BioQuad LLC - Dietary supplement contains undeclared Milk

![Recalls per day](recalls_last_30d.png)

![Recalls by severity class](recalls_by_class.png)

Data: [openFDA](https://open.fda.gov/) enforcement reports. Not medical advice.
