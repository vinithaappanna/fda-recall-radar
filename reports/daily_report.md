# FDA Recall Radar - daily report

Window: 2026-11-18 to 2026-12-18 (by report date). openFDA last_updated by endpoint: device 2026-12-09, drug 2026-12-09, food 2026-12-09. Generated 2026-12-18 20:05 UTC.

**312 recall records** across 4 report dates with records. Multiple records can belong to the same recall event.

Latest report date with a retrieved record: 2026-12-09. That date describes this sample, not the completeness of the source.

> **Stale upstream data:** openFDA metadata dates are over 7 days old (device 9 days, drug 9 days, food 9 days). Recent report dates may be underrepresented.

## Retrieved records by source endpoint

Counts after record deduplication. A zero means no records in this sample for that endpoint, not proof of no recall events.

| Source endpoint | Records |
| --- | ---: |
| device | 232 |
| drug | 23 |
| food | 57 |

## By severity

| Classification | Recall records |
| --- | ---: |
| Class I | 63 |
| Class II | 244 |
| Class III | 3 |
| Other or unclassified | 2 |

## By product area

| Product type | Recall records |
| --- | ---: |
| Devices | 232 |
| Food | 57 |
| Drugs | 23 |

## Reporting lag

Days from recall initiation to the enforcement report, over the 312 recall records in the window with both dates: median **48.0**, p90 82, longest 1713.

| Classification | Recall records | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Class I | 63 | 33 | 74 |
| Class II | 244 | 49.0 | 83 |
| Class III | 3 | 41 | 47 |

Lag distribution (records with both dates):

| Lag | Recall records | Share |
| --- | ---: | ---: |
| 0-14 days | 2 | 0.6% |
| 15-30 days | 60 | 19.2% |
| 31-60 days | 198 | 63.5% |
| 61-90 days | 27 | 8.6% |
| over 90 days | 25 | 8.0% |

Firms with the highest Class I share (3+ recall records in the window; small counts are noisy):

| Firm | Recall records | Class I | Class I share |
| --- | ---: | ---: | ---: |
| ONCE UPON A FARM PBC | 8 | 8 | 100.0% |
| ARROW INTERNATIONAL, LLC | 6 | 6 | 100.0% |
| Abbott Diabetes Care, Inc. | 3 | 3 | 100.0% |
| Frutas y Hortalizas del Sur S.A. | 3 | 3 | 100.0% |
| Pulmodyne Inc. | 3 | 3 | 100.0% |

Report-date concentration: 312 dated records in the sample across 4 report dates. The busiest date, 2026-11-18, accounts for 107/312 (34.3%). Records are not distinct recall events, and this does not establish openFDA's publication schedule.

Median gap between report dates: 7 days. Longest gaps:

| From | To | Days |
| --- | --- | ---: |
| 2026-11-18 | 2026-11-25 | 7 |
| 2026-11-25 | 2026-12-02 | 7 |
| 2026-12-02 | 2026-12-09 | 7 |

Median lag by report month (months with 10+ recall records; timing can reflect collection and posting):

| Report month | Recall records | Median lag (days) |
| --- | ---: | ---: |
| 2026-11 | 179 | 49 |
| 2026-12 | 133 | 42 |

Recall status by classification (current window; Ongoing means FDA has not yet terminated the recall, not that products remain on shelves):

| Classification | Recall records | Ongoing | Ongoing share |
| --- | ---: | ---: | ---: |
| Class I | 63 | 61 | 96.8% |
| Class II | 244 | 242 | 99.2% |
| Class III | 3 | 3 | 100.0% |
| Not Yet Classified | 2 | 2 | 100.0% |

Ongoing share by product type with 95% Wilson intervals (types under 10 recall records skipped; Ongoing means FDA has not terminated the recall; recent records are more likely to be open, so this mixes status with recall age):

| Product type | Recall records | Ongoing | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Devices | 232 | 232 | 100.0% | 98.4% to 100.0% |
| Drugs | 23 | 23 | 100.0% | 85.7% to 100.0% |
| Food | 57 | 53 | 93.0% | 83.3% to 97.2% |

Class I share by product type with 95% Wilson intervals (types under 10 recall records skipped; overlapping intervals are weak evidence of a real difference):

| Product type | Recall records | Class I | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Food | 57 | 32 | 56.1% | 43.3% to 68.2% |
| Drugs | 23 | 3 | 13.0% | 4.5% to 32.1% |
| Devices | 232 | 28 | 12.1% | 8.5% to 16.9% |

Class I concentration: 63 Class I records from 34 firms; the top 3 firms hold 33.3% (window only, exact firm names):

| Firm | Class I records |
| --- | ---: |
| ONCE UPON A FARM PBC | 8 |
| Medline Industries, LP | 7 |
| ARROW INTERNATIONAL, LLC | 6 |

Recall records by initiation month vs report month (window records with both dates; the latest initiation months are incomplete because reports arrive late, and old initiations appear only once reported):

| Month | Initiated | Reported |
| --- | ---: | ---: |
| 2026-03 | 2 | 0 |
| 2026-04 | 1 | 0 |
| 2026-05 | 3 | 0 |
| 2026-08 | 10 | 0 |
| 2026-09 | 57 | 0 |
| 2026-10 | 170 | 0 |
| 2026-11 | 58 | 179 |
| 2026-12 | 0 | 133 |

Ongoing recall records by product type (Ongoing status, age since initiation; open means FDA has not terminated the recall, not that product is still on shelves):

| Product type | Open | Median age (days) | Oldest (days) | Open over 90 days |
| --- | ---: | ---: | ---: | ---: |
| Devices | 232 | 72.5 | 1743 | 35 |
| Food | 53 | 49 | 274 | 3 |
| Drugs | 23 | 52 | 240 | 1 |

Class I share by reason theme with 95% Wilson intervals (themes under 10 recall records skipped; themes come from a keyword heuristic, not an FDA taxonomy; heavily overlapping intervals are weak evidence of a real difference):

| Theme | Recall records | Class I | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Labeling / undeclared allergen | 40 | 18 | 45.0% | 30.7% to 60.2% |
| Device defect / performance | 35 | 14 | 40.0% | 25.6% to 56.4% |
| Contamination / particulate | 49 | 13 | 26.5% | 16.2% to 40.3% |
| Software / cybersecurity | 26 | 3 | 11.5% | 4.0% to 29.0% |
| Other | 136 | 15 | 11.0% | 6.8% to 17.4% |
| Sterility | 18 | 0 | 0.0% | 0.0% to 17.6% |

Firms recurring across report months in the archive: 20 of 258 firms appear in two or more report months (exact name match after trimming, archive period only, so a lower bound):

| Firm | Report months | Recall records |
| --- | ---: | ---: |
| MEDLINE INDUSTRIES, LP | 3 | 59 |
| AVID MEDICAL, INC. | 3 | 9 |
| BOSTON SCIENTIFIC CORPORATION | 3 | 8 |
| INTELERAD MEDICAL SYSTEMS INCORPORATED | 3 | 4 |
| AMERICAN HEALTH PACKAGING | 3 | 3 |

## Report date by weekday

records in this limited sample appear to arrive in batches (not confirmed as openFDA practice), so a concentration on one weekday may describe publication or collection timing, not when recalls happen. Current window only.

| Weekday | Recall records | Share |
| --- | ---: | ---: |
| Monday | 0 | 0.0% |
| Tuesday | 0 | 0.0% |
| Wednesday | 312 | 100.0% |
| Thursday | 0 | 0.0% |
| Friday | 0 | 0.0% |
| Saturday | 0 | 0.0% |
| Sunday | 0 | 0.0% |

## Recalls that look like one event

Grouping on exact firm, reason text, report date and class (a heuristic, not an FDA event id): 51 of 158 groups hold two or more recall numbers, covering 65.7% of recall records.

| Firm | Class | Recall numbers | Reason (start) |
| --- | --- | ---: | --- |
| CARDINAL HEALTH 200, LLC | Class II | 18 | kits include extension tubing sets recalled by supplier welmed. affected tubing  |
| MEDLINE INDUSTRIES, LP | Class II | 10 | convenience kits contain additional product codes and lots of recalled cliniclea |
| PHYSITEMP INSTRUMENTS, LLC | Class II | 10 | temperature monitors and associated probes have not been reviewed for safety and |
| RAYSEARCH LABORATORIES AB | Class II | 9 | potential for dose deformation after using a deformable registration that expand |
| ONCE UPON A FARM PBC | Class I | 8 | potential choking hazard due to product formulation. |

Archive coverage by report month (whole archive; early months are partial because the archive only holds records fetched since this project started):

| Report month | Archived | Class I | Class I share |
| --- | ---: | ---: | ---: |
| 2026-10 | 266 | 29 | 10.9% |
| 2026-11 | 383 | 58 | 15.1% |
| 2026-12 | 132 | 40 | 30.3% |

Lag by product type (days, slowest first):

| Product type | Recall records | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Devices | 232 | 50.5 | 84 |
| Food | 57 | 33 | 63 |
| Drugs | 23 | 29 | 43 |

Reporting lag by reason theme (days, slowest median first; themes come from a keyword heuristic, not an FDA taxonomy, and long lags can reflect date errors):

| Theme | Recalls with lag | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Device defect / performance | 35 | 55 | 120 |
| Other | 136 | 49 | 90 |
| Software / cybersecurity | 26 | 48 | 77 |
| Labeling / undeclared allergen | 40 | 41 | 75 |
| Contamination / particulate | 49 | 37 | 55 |
| Sterility | 18 | 37 | 71 |

Recalls reported more than 60 days after initiation, by class (the cut-off is illustrative, not an FDA standard; long lags can also reflect date errors):

| Class | Recalls with lag | Slow | Share |
| --- | ---: | ---: | ---: |
| Not Yet Classified | 2 | 1 | 50.0% |
| Class II | 244 | 42 | 17.2% |
| Class I | 63 | 9 | 14.3% |
| Class III | 3 | 0 | 0.0% |

Slowest to reach the enforcement report (dates as published by openFDA; very long lags may be old recalls newly classified or source date errors):

| Recall number | Firm | Class | Lag (days) |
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
| Devices | 28 | 202 | 2 | 12% |
| Drugs | 3 | 18 | 0 | 14% |
| Food | 32 | 24 | 1 | 56% |

## Recall records by week

| Week of | Recall records | Class I |
| --- | ---: | ---: |
| 2026-11-16 | 107 | 8 |
| 2026-11-23 | 72 | 15 |
| 2026-11-30 | 93 | 30 |
| 2026-12-07 | 40 | 10 |

## Recall reason themes

Keyword grouping of the free-text reason (illustrative heuristic, not an FDA taxonomy).

![Recalls by reason theme](recall_themes.png)

| Theme | Recall records | Class I |
| --- | ---: | ---: |
| Other | 136 | 15 |
| Contamination / particulate | 49 | 13 |
| Labeling / undeclared allergen | 40 | 18 |
| Device defect / performance | 35 | 14 |
| Software / cybersecurity | 26 | 3 |
| Sterility | 18 | 0 |
| Potency / dissolution / stability | 5 | 0 |
| Manufacturing practice (CGMP) | 2 | 0 |
| Regulatory clearance | 1 | 0 |

## Top reason theme by product area

| Product area | Recall records | Top theme | Share of area |
| --- | ---: | --- | ---: |
| Devices | 232 | Other | 48% |
| Drugs | 23 | Contamination / particulate | 48% |
| Food | 57 | Other | 39% |

## Top recalling firms by product area

| Product area | Firm | Recall records | Class I |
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

| Status | Recall records | Share |
| --- | ---: | ---: |
| Ongoing | 308 | 99% |
| Completed | 2 | 1% |
| Terminated | 2 | 1% |

## Age of ongoing recall records

Days since initiation for records marked Ongoing.

| Class | Open | Median age (days) | Oldest (days) | Open > 90 days |
| --- | ---: | ---: | ---: | ---: |
| Class I | 61 | 49 | 274 | 3 |
| Class II | 242 | 72 | 1743 | 36 |
| Class III | 3 | 63 | 71 | 0 |
| Not Yet Classified | 2 | 60.5 | 86 | 0 |

## Reason themes by month

Top reason themes overall (keyword heuristic, not an FDA taxonomy), by report month.

| Month | Other | Contamination / particulate | Labeling / undeclared allergen | Device defect / performance | Other themes |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2026-11 | 89 | 37 | 21 | 9 | 23 |
| 2026-12 | 47 | 12 | 19 | 26 | 29 |

## Class I share by month

Share of recall records classed as Class I (most serious) by report month. Recent months can be partial because records in this limited sample appear to arrive in batches (not confirmed as openFDA practice).

| Month | Recall records | Class I | Share |
| --- | ---: | ---: | ---: |
| 2026-11 | 179 | 23 | 13% |
| 2026-12 | 133 | 40 | 30% |

![Top recalling firms](top_firms.png)

## Firm concentration

137 distinct firms have 312 recall records in the window. The top 5 firms account for 24% of recall records and 14% of Class I records.

- Medline Industries, LP: 27
- Cardinal Health 200, LLC: 20
- Physitemp Instruments, LLC: 10
- TransMedics, Inc.: 10
- RAYSEARCH LABORATORIES AB: 9

## Oldest ongoing recall records

Longest-open records marked Ongoing, by days since initiation.

| Recall number | Firm | Class | Initiated | Age (days) |
| --- | --- | --- | --- | ---: |
| Z-0428-2027 | Philips Ultrasound, LLC | Class II | 2022-03-11 | 1743 |
| Z-0473-2027 | Philips Ultrasound, LLC | Class II | 2023-12-21 | 1093 |
| Z-0386-2027 | TransMedics, Inc. | Class II | 2025-04-18 | 609 |
| Z-0385-2027 | TransMedics, Inc. | Class II | 2025-04-18 | 609 |
| Z-0384-2027 | TransMedics, Inc. | Class II | 2025-04-18 | 609 |

## Source data notes

Scope: the 312 recall records with a report date in the rolling window 2026-11-18 to 2026-12-18, not the whole archive (781 records keyed by recall_number; the archive keeps records after they leave the window); 2 of the window records have no recall_number and are not in the archive. Of the 312: 0 lack an initiation date, 0 have an unparseable date, 0 are reported before their initiation date, 0 lack a classification. Reporting lag requires both dates and a report date on or after initiation. Open-record age requires Ongoing status and an initiation date no later than the window end. Missing classification alone does not exclude a record from either calculation.

_Window total includes 2 recall records with no recall_number; they are reported here but cannot be keyed into the archive._

## Repeat recallers

Firms with 3+ recall records in the window. Record counts are a review screen, not a finding about a firm.

| Firm | Recall records | Class I |
| --- | ---: | ---: |
| Medline Industries, LP | 27 | 7 |
| Cardinal Health 200, LLC | 20 | 2 |
| Physitemp Instruments, LLC | 10 | 0 |
| TransMedics, Inc. | 10 | 0 |
| RAYSEARCH LABORATORIES AB | 9 | 0 |

## Highest-severity recall records in the window

- **Class I** (20261209): Game Changer Products, LLC - Marketed Without an Approved NDA/ANDA: Tainted with sildenafil and acetaminophen.
- **Class I** (20261209): SK Food Group - Product contains biscuits that were recalled by the supplier due to potential Listeria monocytogenes contamination
- **Class I** (20261209): Pioneer Frozen Foods, LLC - Potential to be contaminated with Listeria monocytogenes
- **Class I** (20261209): Armanino Foods of Distinction, Inc. - Undeclared tree nuts (pine nuts).
- **Class I** (20261209): Buddy's Kitchen Inc - Potential Listeria monocytogenes contamination.

![Recall records per report date](recalls_last_30d.png)

![Recall records by severity class](recalls_by_class.png)

Data: [openFDA](https://open.fda.gov/) enforcement reports. Not medical advice.
