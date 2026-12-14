# FDA Recall Radar - daily report

Window: 2026-11-14 to 2026-12-14 (by report date). openFDA last_updated by endpoint: device 2026-12-02, drug 2026-12-02, food 2026-12-02. Generated 2026-12-14 20:07 UTC.

**272 recall records** across 3 report dates with records. Multiple records can belong to the same recall event.

> **Stale upstream data:** openFDA metadata dates are over 7 days old (device 12 days, drug 12 days, food 12 days). Recent report dates may be underrepresented.

## Retrieved records by source endpoint

Counts after record deduplication. A zero means no records in this sample for that endpoint, not proof of no recall events.

| Source endpoint | Records |
| --- | ---: |
| device | 203 |
| drug | 20 |
| food | 49 |

## By severity

| Classification | Recalls |
| --- | ---: |
| Class I | 53 |
| Class II | 216 |
| Class III | 2 |

## By product area

| Product type | Recalls |
| --- | ---: |
| Devices | 203 |
| Food | 49 |
| Drugs | 20 |

## Reporting lag

Days from recall initiation to the enforcement report, over the 272 recalls in the window with both dates: median **49.0**, p90 82, longest 1713.

| Classification | Recalls | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Class I | 53 | 33 | 65 |
| Class II | 216 | 49.0 | 83 |
| Class III | 2 | 44.0 | 47 |

Lag distribution (recalls with both dates):

| Lag | Recalls | Share |
| --- | ---: | ---: |
| 0-14 days | 2 | 0.7% |
| 15-30 days | 52 | 19.1% |
| 31-60 days | 174 | 64.0% |
| 61-90 days | 22 | 8.1% |
| over 90 days | 22 | 8.1% |

Firms with the highest Class I share (3+ recalls in the window; small counts are noisy):

| Firm | Recalls | Class I | Class I share |
| --- | ---: | ---: | ---: |
| ONCE UPON A FARM PBC | 8 | 8 | 100.0% |
| ARROW INTERNATIONAL, LLC | 6 | 6 | 100.0% |
| Abbott Diabetes Care, Inc. | 3 | 3 | 100.0% |
| Frutas y Hortalizas del Sur S.A. | 3 | 3 | 100.0% |
| Pulmodyne Inc. | 3 | 3 | 100.0% |

Report-date concentration: 272 dated records in the sample across 3 report dates. The busiest date, 2026-11-18, accounts for 107/272 (39.3%). Records are not distinct recall events, and this does not establish openFDA's publication schedule.

Median gap between report dates: 7 days. Longest gaps:

| From | To | Days |
| --- | --- | ---: |
| 2026-11-18 | 2026-11-25 | 7 |
| 2026-11-25 | 2026-12-02 | 7 |

Median lag by report month (months with 10+ recalls; reflects openFDA batch timing):

| Report month | Recalls | Median lag (days) |
| --- | ---: | ---: |
| 2026-11 | 179 | 49 |
| 2026-12 | 93 | 42 |

Recall status by classification (current window; Ongoing means FDA has not yet terminated the recall, not that products remain on shelves):

| Classification | Recalls | Ongoing | Ongoing share |
| --- | ---: | ---: | ---: |
| Class I | 53 | 51 | 96.2% |
| Class II | 216 | 215 | 99.5% |
| Class III | 2 | 2 | 100.0% |
| Not Yet Classified | 1 | 1 | 100.0% |

Ongoing share by product type with 95% Wilson intervals (types under 10 recalls skipped; Ongoing means FDA has not terminated the recall; recent recalls are more likely to be open, so this mixes status with recall age):

| Product type | Recalls | Ongoing | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Devices | 203 | 203 | 100.0% | 98.1% to 100.0% |
| Drugs | 20 | 20 | 100.0% | 83.9% to 100.0% |
| Food | 49 | 46 | 93.9% | 83.5% to 97.9% |

Class I share by product type with 95% Wilson intervals (types under 10 recalls skipped; overlapping intervals are weak evidence of a real difference):

| Product type | Recalls | Class I | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Food | 49 | 28 | 57.1% | 43.3% to 70.0% |
| Devices | 203 | 23 | 11.3% | 7.7% to 16.4% |
| Drugs | 20 | 2 | 10.0% | 2.8% to 30.1% |

Class I concentration: 53 Class I recalls from 26 firms; the top 3 firms hold 39.6% (window only, exact firm names):

| Firm | Class I recalls |
| --- | ---: |
| ONCE UPON A FARM PBC | 8 |
| Medline Industries, LP | 7 |
| ARROW INTERNATIONAL, LLC | 6 |

Recalls by initiation month vs report month (window recalls with both dates; the latest initiation months are incomplete because reports arrive late, and old initiations appear only once reported):

| Month | Initiated | Reported |
| --- | ---: | ---: |
| 2026-03 | 2 | 0 |
| 2026-04 | 1 | 0 |
| 2026-05 | 3 | 0 |
| 2026-08 | 7 | 0 |
| 2026-09 | 55 | 0 |
| 2026-10 | 155 | 0 |
| 2026-11 | 38 | 179 |
| 2026-12 | 0 | 93 |

Open recalls by product type (Ongoing status, age since initiation; open means FDA has not terminated the recall, not that product is still on shelves):

| Product type | Open | Median age (days) | Oldest (days) | Open over 90 days |
| --- | ---: | ---: | ---: | ---: |
| Devices | 203 | 70 | 1739 | 30 |
| Food | 46 | 45 | 270 | 2 |
| Drugs | 20 | 50 | 236 | 1 |

Class I share by reason theme with 95% Wilson intervals (themes under 10 recalls skipped; themes come from a keyword heuristic, not an FDA taxonomy; heavily overlapping intervals are weak evidence of a real difference):

| Theme | Recalls | Class I | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Labeling / undeclared allergen | 37 | 17 | 46.0% | 31.0% to 61.6% |
| Device defect / performance | 30 | 12 | 40.0% | 24.6% to 57.7% |
| Contamination / particulate | 41 | 10 | 24.4% | 13.8% to 39.3% |
| Software / cybersecurity | 26 | 3 | 11.5% | 4.0% to 29.0% |
| Other | 120 | 11 | 9.2% | 5.2% to 15.7% |
| Sterility | 10 | 0 | 0.0% | 0.0% to 27.8% |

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
| Wednesday | 272 | 100.0% |
| Thursday | 0 | 0.0% |
| Friday | 0 | 0.0% |
| Saturday | 0 | 0.0% |
| Sunday | 0 | 0.0% |

## Recalls that look like one event

Grouping on exact firm, reason text, report date and class (a heuristic, not an FDA event id): 42 of 133 groups hold two or more recall numbers, covering 66.5% of recalls.

| Firm | Class | Recall numbers | Reason (start) |
| --- | --- | ---: | --- |
| CARDINAL HEALTH 200, LLC | Class II | 18 | kits include extension tubing sets recalled by supplier welmed. affected tubing  |
| MEDLINE INDUSTRIES, LP | Class II | 10 | convenience kits contain additional product codes and lots of recalled cliniclea |
| PHYSITEMP INSTRUMENTS, LLC | Class II | 10 | temperature monitors and associated probes have not been reviewed for safety and |
| RAYSEARCH LABORATORIES AB | Class II | 9 | potential for dose deformation after using a deformable registration that expand |
| ONCE UPON A FARM PBC | Class I | 8 | potential choking hazard due to product formulation. |

Archive coverage by report month (whole archive; early months are partial because the archive only holds recalls fetched since this project started):

| Report month | Archived | Class I | Class I share |
| --- | ---: | ---: | ---: |
| 2026-10 | 266 | 29 | 10.9% |
| 2026-11 | 383 | 58 | 15.1% |
| 2026-12 | 92 | 30 | 32.6% |

Lag by product type (days, slowest first):

| Product type | Recalls | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Devices | 203 | 51 | 84 |
| Food | 49 | 33 | 65 |
| Drugs | 20 | 29 | 63 |

Reporting lag by reason theme (days, slowest median first; themes come from a keyword heuristic, not an FDA taxonomy, and long lags can reflect date errors):

| Theme | Recalls with lag | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Device defect / performance | 30 | 55 | 363 |
| Other | 120 | 49 | 93 |
| Software / cybersecurity | 26 | 48 | 77 |
| Sterility | 10 | 45 | 84 |
| Contamination / particulate | 41 | 44 | 55 |
| Labeling / undeclared allergen | 37 | 41 | 75 |

Recalls reported more than 60 days after initiation, by class (the cut-off is illustrative, not an FDA standard; long lags can also reflect date errors):

| Class | Recalls with lag | Slow | Share |
| --- | ---: | ---: | ---: |
| Not Yet Classified | 1 | 1 | 100.0% |
| Class II | 216 | 37 | 17.1% |
| Class I | 53 | 6 | 11.3% |
| Class III | 2 | 0 | 0.0% |

Slowest to reach the enforcement report (dates as published by openFDA; very long lags may be old recalls newly classified or source date errors):

| Recall | Firm | Class | Lag (days) |
| --- | --- | --- | ---: |
| Z-0428-2027 | Philips Ultrasound, LLC | Class II | 1713 |
| Z-0473-2027 | Philips Ultrasound, LLC | Class II | 1070 |
| H-0211-2027 | Ever Fresh Fruit Company LLC | Class I | 664 |
| Z-0384-2027 | TransMedics, Inc. | Class II | 579 |
| Z-0385-2027 | TransMedics, Inc. | Class II | 579 |

## Top recalling firms

- Medline Industries, LP (27)
- Cardinal Health 200, LLC (20)
- Physitemp Instruments, LLC (10)
- TransMedics, Inc. (10)
- RAYSEARCH LABORATORIES AB (9)
- ONCE UPON A FARM PBC (8)
- Siemens Medical Solutions USA, Inc (8)
- Boston Scientific Corporation (7)
- Vesco Medical Llc (7)
- ORL Labs LLC (6)

## Severity by product area

| Product type | Class I | Class II | Class III | Class I share |
| --- | ---: | ---: | ---: | ---: |
| Devices | 23 | 178 | 2 | 11% |
| Drugs | 2 | 17 | 0 | 11% |
| Food | 28 | 21 | 0 | 57% |

## Recalls by week

| Week of | Recalls | Class I |
| --- | ---: | ---: |
| 2026-11-16 | 107 | 8 |
| 2026-11-23 | 72 | 15 |
| 2026-11-30 | 93 | 30 |

## Recall reason themes

Keyword grouping of the free-text reason (illustrative heuristic, not an FDA taxonomy).

![Recalls by reason theme](recall_themes.png)

| Theme | Recalls | Class I |
| --- | ---: | ---: |
| Other | 120 | 11 |
| Contamination / particulate | 41 | 10 |
| Labeling / undeclared allergen | 37 | 17 |
| Device defect / performance | 30 | 12 |
| Software / cybersecurity | 26 | 3 |
| Sterility | 10 | 0 |
| Potency / dissolution / stability | 5 | 0 |
| Manufacturing practice (CGMP) | 2 | 0 |
| Regulatory clearance | 1 | 0 |

## Top reason theme by product area

| Product area | Recalls | Top theme | Share of area |
| --- | ---: | --- | ---: |
| Devices | 203 | Other | 48% |
| Drugs | 20 | Contamination / particulate | 50% |
| Food | 49 | Other | 43% |

## Top recalling firms by product area

| Product area | Firm | Recalls | Class I |
| --- | --- | ---: | ---: |
| Devices | Medline Industries, LP | 27 | 7 |
| Devices | Cardinal Health 200, LLC | 20 | 2 |
| Devices | Physitemp Instruments, LLC | 10 | 0 |
| Drugs | ORL Labs LLC | 6 | 0 |
| Drugs | SUN PHARMACEUTICAL INDUSTRIES INC | 3 | 0 |
| Drugs | Eugia US LLC | 1 | 1 |
| Food | ONCE UPON A FARM PBC | 8 | 8 |
| Food | Smith Teamaker, LLC | 4 | 0 |
| Food | Snack Right Super Foods, Inc. | 4 | 0 |

## Recall status

| Status | Recalls | Share |
| --- | ---: | ---: |
| Ongoing | 269 | 99% |
| Terminated | 2 | 1% |
| Completed | 1 | 0% |

## Age of open recalls

Days since initiation for recalls still marked Ongoing.

| Class | Open | Median age (days) | Oldest (days) | Open > 90 days |
| --- | ---: | ---: | ---: | ---: |
| Class I | 51 | 45 | 270 | 3 |
| Class II | 215 | 69 | 1739 | 30 |
| Class III | 2 | 63 | 67 | 0 |
| Not Yet Classified | 1 | 82 | 82 | 0 |

## Reason themes by month

Top reason themes overall (keyword heuristic, not an FDA taxonomy), by report month.

| Month | Other | Contamination / particulate | Labeling / undeclared allergen | Device defect / performance | Other themes |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2026-11 | 89 | 37 | 21 | 9 | 23 |
| 2026-12 | 31 | 4 | 16 | 21 | 21 |

## Class I share by month

Share of recalls classed as Class I (most serious) by report month. Recent months can be partial because records in this limited sample appear to arrive in batches (not confirmed as openFDA practice).

| Month | Recalls | Class I | Share |
| --- | ---: | ---: | ---: |
| 2026-11 | 179 | 23 | 13% |
| 2026-12 | 93 | 30 | 32% |

![Top recalling firms](top_firms.png)

## Firm concentration

114 distinct firms have 272 recall records in the window. The top 5 firms account for 28% of recalls and 17% of Class I recalls.

- Medline Industries, LP: 27
- Cardinal Health 200, LLC: 20
- Physitemp Instruments, LLC: 10
- TransMedics, Inc.: 10
- RAYSEARCH LABORATORIES AB: 9

## Oldest open recalls

Longest-open recalls still marked Ongoing, by days since initiation.

| Recall | Firm | Class | Initiated | Age (days) |
| --- | --- | --- | --- | ---: |
| Z-0428-2027 | Philips Ultrasound, LLC | Class II | 2022-03-11 | 1739 |
| Z-0473-2027 | Philips Ultrasound, LLC | Class II | 2023-12-21 | 1089 |
| Z-0386-2027 | TransMedics, Inc. | Class II | 2025-04-18 | 605 |
| Z-0385-2027 | TransMedics, Inc. | Class II | 2025-04-18 | 605 |
| Z-0384-2027 | TransMedics, Inc. | Class II | 2025-04-18 | 605 |

## Source data notes

Scope: the 272 recalls with a report date in the rolling window 2026-11-14 to 2026-12-14, not the whole archive (741 recalls keyed by recall_number, which keeps recalls after they leave the window); 2 of the window recalls have no recall_number and are not in the archive. Of the 272: 0 lack an initiation date, 0 have an unparseable date, 0 are reported before their initiation date, 0 lack a classification. Lag and age sections skip those records.

_Window total includes 2 recalls with no recall_number; they are reported here but cannot be keyed into the archive._

## Repeat recallers

Firms with 3+ recalls in the window (a supplier-risk signal).

| Firm | Recalls | Class I |
| --- | ---: | ---: |
| Medline Industries, LP | 27 | 7 |
| Cardinal Health 200, LLC | 20 | 2 |
| Physitemp Instruments, LLC | 10 | 0 |
| TransMedics, Inc. | 10 | 0 |
| RAYSEARCH LABORATORIES AB | 9 | 0 |

## Highest-severity recalls in the window

- **Class I** (20261202): NATURAL FOOD INGREDIENTS INC - Organic Date Powder positive for Salmonella
- **Class I** (20261202): Ana Salazar Modela Tu Cuerpo - Lipofit Extreme 2.0 Fat Burner contains fluoxetine in the daytime (am) tablets and 2,4-dinitrophenol in the nighttime (pm) tablets not listed on the product label.
- **Class I** (20261202): ONCE UPON A FARM PBC - Potential choking hazard due to product formulation.
- **Class I** (20261202): ONCE UPON A FARM PBC - Potential choking hazard due to product formulation.
- **Class I** (20261202): ONCE UPON A FARM PBC - Potential choking hazard due to product formulation.

![Recalls per day](recalls_last_30d.png)

![Recalls by severity class](recalls_by_class.png)

Data: [openFDA](https://open.fda.gov/) enforcement reports. Not medical advice.
