# FDA Recall Radar - daily report

Window: 2026-11-21 to 2026-12-21 (by report date). openFDA last_updated by endpoint: device 2026-12-09, drug 2026-12-09, food 2026-12-09. Generated 2026-12-21 20:06 UTC.

**205 recall records** across 3 report dates with records. Multiple records can belong to the same recall event.

Latest report date with a retrieved record: 2026-12-09. That date describes this sample, not the completeness of the source.

> **Stale upstream data:** openFDA metadata dates are over 7 days old (device 12 days, drug 12 days, food 12 days). Recent report dates may be underrepresented.

## Retrieved records by source endpoint

Counts after record deduplication. A zero means no records in this sample for that endpoint, not proof of no recall events. Latest retrieved dates describe the sample, not endpoint freshness.

| Source endpoint | Recall records | Distinct valid report dates | Latest retrieved report date |
| --- | ---: | ---: | --- |
| device | 144 | 3 | 2026-12-09 |
| drug | 15 | 3 | 2026-12-09 |
| food | 46 | 3 | 2026-12-09 |

## By severity

| Classification | Recall records |
| --- | ---: |
| Class I | 55 |
| Class II | 146 |
| Class III | 2 |
| Other or unclassified | 2 |

## By product area

| Product type | Recall records |
| --- | ---: |
| Devices | 144 |
| Food | 46 |
| Drugs | 15 |

## Reporting lag

Days from recall initiation to the enforcement report, over the 205 recall records in the window with both dates: median **48**, p90 74, longest 1070.

| Classification | Recall records | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Class I | 55 | 33 | 65 |
| Class II | 146 | 49.0 | 75 |
| Class III | 2 | 36.5 | 47 |

Lag distribution (records with both dates):

| Lag | Recall records | Share |
| --- | ---: | ---: |
| 0-14 days | 1 | 0.5% |
| 15-30 days | 52 | 25.4% |
| 31-60 days | 121 | 59.0% |
| 61-90 days | 20 | 9.8% |
| over 90 days | 11 | 5.4% |

Firms with the highest Class I share (3+ recall records in the window; small counts are noisy):

| Firm | Recall records | Class I | Class I share |
| --- | ---: | ---: | ---: |
| ONCE UPON A FARM PBC | 8 | 8 | 100.0% |
| ARROW INTERNATIONAL, LLC | 6 | 6 | 100.0% |
| Abbott Diabetes Care, Inc. | 3 | 3 | 100.0% |
| Frutas y Hortalizas del Sur S.A. | 3 | 3 | 100.0% |
| Pulmodyne Inc. | 3 | 3 | 100.0% |

Report-date concentration: 205 dated records in the sample across 3 report dates. The busiest date, 2026-12-02, accounts for 93/205 (45.4%). Records are not distinct recall events, and this does not establish openFDA's publication schedule.

12 calendar days between the first and last report dates have no retrieved records. This does not establish days without events.

Median gap between report dates: 7 days. Longest gaps:

| From | To | Days |
| --- | --- | ---: |
| 2026-11-25 | 2026-12-02 | 7 |
| 2026-12-02 | 2026-12-09 | 7 |

Median lag by report month (months with 10+ usable lags; timing can reflect collection and posting):

| Report month | Records with usable lag | All dated records | Median lag (days) |
| --- | ---: | ---: | ---: |
| 2026-11 | 72 | 72 | 49 |
| 2026-12 | 133 | 133 | 42 |

Recall status by classification (current window; Ongoing means FDA has not yet terminated the recall, not that products remain on shelves):

| Classification | Recall records | Ongoing | Ongoing share |
| --- | ---: | ---: | ---: |
| Class I | 55 | 54 | 98.2% |
| Class II | 146 | 144 | 98.6% |
| Class III | 2 | 2 | 100.0% |
| Not Yet Classified | 2 | 2 | 100.0% |

Ongoing share by product type with 95% Wilson intervals (types under 10 recall records skipped; Ongoing means FDA has not terminated the recall; recent records are more likely to be open, so this mixes status with recall age):

| Product type | Recall records | Ongoing | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Devices | 144 | 144 | 100.0% | 97.4% to 100.0% |
| Drugs | 15 | 15 | 100.0% | 79.6% to 100.0% |
| Food | 46 | 43 | 93.5% | 82.5% to 97.8% |

Class I share by product type with 95% Wilson intervals (types under 10 recall records skipped; overlapping intervals are weak evidence of a real difference):

| Product type | Recall records | Class I | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Food | 46 | 28 | 60.9% | 46.5% to 73.6% |
| Devices | 144 | 25 | 17.4% | 12.0% to 24.4% |
| Drugs | 15 | 2 | 13.3% | 3.7% to 37.9% |

Class I concentration: 55 Class I records from 27 firms; the top 3 firms hold 38.2% (window only, exact firm names):

| Firm | Class I records |
| --- | ---: |
| ONCE UPON A FARM PBC | 8 |
| Medline Industries, LP | 7 |
| ARROW INTERNATIONAL, LLC | 6 |

Recall records by initiation month vs report month (window records with both dates; the latest initiation months are incomplete because reports arrive late, and old initiations appear only once reported):

| Month | Initiated | Reported |
| --- | ---: | ---: |
| 2023-12 | 1 | 0 |
| 2025-01 | 1 | 0 |
| 2026-03 | 2 | 0 |
| 2026-08 | 7 | 0 |
| 2026-09 | 17 | 0 |
| 2026-10 | 120 | 0 |
| 2026-11 | 57 | 72 |
| 2026-12 | 0 | 133 |

Ongoing recall records by product type (Ongoing status, age since initiation; open means FDA has not terminated the recall, not that product is still on shelves):

| Product type | Open | Median age (days) | Oldest (days) | Open over 90 days |
| --- | ---: | ---: | ---: | ---: |
| Devices | 144 | 70 | 1096 | 18 |
| Food | 43 | 52 | 277 | 3 |
| Drugs | 15 | 48 | 89 | 0 |

Class I share by reason theme with 95% Wilson intervals (themes under 10 recall records skipped; themes come from a keyword heuristic, not an FDA taxonomy; heavily overlapping intervals are weak evidence of a real difference):

| Theme | Recall records | Class I | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Labeling / undeclared allergen | 29 | 17 | 58.6% | 40.7% to 74.5% |
| Device defect / performance | 29 | 12 | 41.4% | 25.5% to 59.3% |
| Contamination / particulate | 24 | 9 | 37.5% | 21.2% to 57.3% |
| Software / cybersecurity | 16 | 3 | 18.8% | 6.6% to 43.0% |
| Other | 85 | 14 | 16.5% | 10.1% to 25.8% |
| Sterility | 16 | 0 | 0.0% | 0.0% to 19.4% |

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

| Weekday | Recall records | Distinct report dates | Share of dated records |
| --- | ---: | ---: | ---: |
| Monday | 0 | 0 | 0.0% |
| Tuesday | 0 | 0 | 0.0% |
| Wednesday | 205 | 3 | 100.0% |
| Thursday | 0 | 0 | 0.0% |
| Friday | 0 | 0 | 0.0% |
| Saturday | 0 | 0 | 0.0% |
| Sunday | 0 | 0 | 0.0% |

## Recalls that look like one event

Grouping on exact firm, reason text, report date and class (a heuristic, not an FDA event id): 31 of 113 groups hold two or more recall numbers, covering 60.0% of recall records.

| Firm | Class | Recall numbers | Reason (start) |
| --- | --- | ---: | --- |
| CARDINAL HEALTH 200, LLC | Class II | 18 | kits include extension tubing sets recalled by supplier welmed. affected tubing  |
| RAYSEARCH LABORATORIES AB | Class II | 9 | potential for dose deformation after using a deformable registration that expand |
| ONCE UPON A FARM PBC | Class I | 8 | potential choking hazard due to product formulation. |
| MEDLINE INDUSTRIES, LP | Class I | 7 | all beds and their associated pendants, accessories, replacement parts, and bed- |
| ARROW INTERNATIONAL, LLC | Class I | 6 | intravascular, peripheral, central catheters and guidewires have hydrophilic coa |

Archive coverage by report month (whole archive; early months are partial because the archive only holds records fetched since this project started):

| Report month | Archived | Class I | Class I share |
| --- | ---: | ---: | ---: |
| 2026-10 | 266 | 29 | 10.9% |
| 2026-11 | 383 | 58 | 15.1% |
| 2026-12 | 132 | 40 | 30.3% |

Lag by product type (days, slowest first):

| Product type | Recall records | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Devices | 144 | 49 | 75 |
| Food | 46 | 33 | 55 |
| Drugs | 15 | 26 | 43 |

Reporting lag by reason theme (days, slowest median first; themes come from a keyword heuristic, not an FDA taxonomy, and long lags can reflect date errors):

| Theme | Recalls with lag | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Other | 85 | 49 | 65 |
| Device defect / performance | 29 | 47 | 120 |
| Labeling / undeclared allergen | 29 | 43 | 75 |
| Software / cybersecurity | 16 | 43 | 77 |
| Sterility | 16 | 37 | 71 |
| Contamination / particulate | 24 | 28.5 | 55 |

Recalls reported more than 60 days after initiation, by class (the cut-off is illustrative, not an FDA standard; long lags can also reflect date errors):

| Class | Recalls with lag | Slow | Share |
| --- | ---: | ---: | ---: |
| Not Yet Classified | 2 | 1 | 50.0% |
| Class II | 146 | 23 | 15.8% |
| Class I | 55 | 7 | 12.7% |
| Class III | 2 | 0 | 0.0% |

Slowest to reach the enforcement report (dates as published by openFDA; very long lags may be old recalls newly classified or source date errors):

| Recall number | Firm | Class | Lag (days) |
| --- | --- | --- | ---: |
| Z-0473-2027 | Philips Ultrasound, LLC | Class II | 1070 |
| H-0211-2027 | Ever Fresh Fruit Company LLC | Class I | 664 |
| Z-0547-2027 | LUMIBIRD INC | Class II | 268 |
| H-0226-2027 | Gear Isle | Class I | 258 |
| Z-0563-2027 | Agilent Technologies Singapore (International) Pte Ltd | Class II | 120 |

## Top recalling firms

- Cardinal Health 200, LLC (18)
- Medline Industries, LP (17)
- RAYSEARCH LABORATORIES AB (9)
- ONCE UPON A FARM PBC (8)
- ARROW INTERNATIONAL, LLC (6)
- Boston Scientific Corporation (6)
- Beaver-Visitec International, Inc. (6)
- Maquet Cardiopulmonary Gmbh (5)
- AVID Medical, Inc. (5)
- Smith Teamaker, LLC (4)

## Severity by product area

Class I share uses all retrieved records in that product type, including other or unclassified records.

| Product type | Class I | Class II | Class III | Other or unclassified | All records | Class I share |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Devices | 25 | 118 | 1 | 0 | 144 | 17% |
| Drugs | 2 | 11 | 0 | 2 | 15 | 13% |
| Food | 28 | 17 | 1 | 0 | 46 | 61% |

## Recall records by week

| Week of | Recall records | Class I |
| --- | ---: | ---: |
| 2026-11-23 | 72 | 15 |
| 2026-11-30 | 93 | 30 |
| 2026-12-07 | 40 | 10 |

## Recall reason themes

Keyword grouping of the free-text reason (illustrative heuristic, not an FDA taxonomy).

![Recalls by reason theme](recall_themes.png)

| Theme | Recall records | Class I |
| --- | ---: | ---: |
| Other | 85 | 14 |
| Device defect / performance | 29 | 12 |
| Labeling / undeclared allergen | 29 | 17 |
| Contamination / particulate | 24 | 9 |
| Software / cybersecurity | 16 | 3 |
| Sterility | 16 | 0 |
| Potency / dissolution / stability | 4 | 0 |
| Manufacturing practice (CGMP) | 2 | 0 |

## Top reason theme by product area

| Product area | Recall records | Top theme | Share of area |
| --- | ---: | --- | ---: |
| Devices | 144 | Other | 44% |
| Drugs | 15 | Contamination / particulate | 33% |
| Food | 46 | Other | 39% |

## Top recalling firms by product area

| Product area | Firm | Recall records | Class I |
| --- | --- | ---: | ---: |
| Devices | Cardinal Health 200, LLC | 18 | 0 |
| Devices | Medline Industries, LP | 17 | 7 |
| Devices | RAYSEARCH LABORATORIES AB | 9 | 0 |
| Drugs | SUN PHARMACEUTICAL INDUSTRIES INC | 2 | 0 |
| Drugs | Eugia US LLC | 1 | 1 |
| Drugs | Game Changer Products, LLC | 1 | 1 |
| Food | ONCE UPON A FARM PBC | 8 | 8 |
| Food | Smith Teamaker, LLC | 4 | 0 |
| Food | Frutas y Hortalizas del Sur S.A. | 3 | 3 |

## Recall status

| Status | Recall records | Share |
| --- | ---: | ---: |
| Ongoing | 202 | 99% |
| Completed | 2 | 1% |
| Terminated | 1 | 0% |

## Age of ongoing recall records

Days since initiation for records marked Ongoing.

| Class | Open | Median age (days) | Oldest (days) | Open > 90 days |
| --- | ---: | ---: | ---: | ---: |
| Class I | 54 | 52 | 277 | 3 |
| Class II | 144 | 70 | 1096 | 18 |
| Class III | 2 | 52 | 66 | 0 |
| Not Yet Classified | 2 | 63.5 | 89 | 0 |

## Reason themes by month

Top reason themes overall (keyword heuristic, not an FDA taxonomy), by report month.

| Month | Other | Device defect / performance | Labeling / undeclared allergen | Contamination / particulate | Other themes |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2026-11 | 38 | 3 | 10 | 12 | 9 |
| 2026-12 | 47 | 26 | 19 | 12 | 29 |

## Class I share by month

Share of recall records classed as Class I (most serious) by report month. Recent months can be partial because records in this limited sample appear to arrive in batches (not confirmed as openFDA practice).

| Month | Recall records | Class I | Share |
| --- | ---: | ---: | ---: |
| 2026-11 | 72 | 15 | 21% |
| 2026-12 | 133 | 40 | 30% |

![Top recalling firms](top_firms.png)

## Firm concentration

103 distinct firms have 205 recall records in the window. The top 5 firms account for 28% of recall records and 38% of Class I records.

- Cardinal Health 200, LLC: 18
- Medline Industries, LP: 17
- RAYSEARCH LABORATORIES AB: 9
- ONCE UPON A FARM PBC: 8
- ARROW INTERNATIONAL, LLC: 6

## Oldest ongoing recall records

Longest-open records marked Ongoing, by days since initiation.

| Recall number | Firm | Class | Initiated | Age (days) |
| --- | --- | --- | --- | ---: |
| Z-0473-2027 | Philips Ultrasound, LLC | Class II | 2023-12-21 | 1096 |
| Z-0547-2027 | LUMIBIRD INC | Class II | 2026-03-09 | 287 |
| H-0226-2027 | Gear Isle | Class I | 2026-03-19 | 277 |
| Z-0563-2027 | Agilent Technologies Singapore (International) Pte Ltd | Class II | 2026-08-11 | 132 |
| Z-0564-2027 | Agilent Technologies Singapore (International) Pte Ltd | Class II | 2026-08-11 | 132 |

## Source data notes

Scope: the 205 recall records with a report date in the rolling window 2026-11-21 to 2026-12-21, not the whole archive (781 records keyed by recall_number; the archive keeps records after they leave the window); 2 of the window records have no recall_number and are not in the archive. Of the 205: 0 lack an initiation date, 0 have an unparseable date, 0 are reported before their initiation date, 0 lack a classification. Reporting lag requires both dates and a report date on or after initiation. Open-record age requires Ongoing status and an initiation date no later than the window end. Missing classification alone does not exclude a record from either calculation.

_Window total includes 2 recall records with no recall_number; they are reported here but cannot be keyed into the archive._

## Repeat recallers

Named firms with 3+ recall records in the window. Records without a firm name are excluded. Record counts are a review screen, not a finding about a firm.

| Firm | Recall records | Class I |
| --- | ---: | ---: |
| Cardinal Health 200, LLC | 18 | 0 |
| Medline Industries, LP | 17 | 7 |
| RAYSEARCH LABORATORIES AB | 9 | 0 |
| ONCE UPON A FARM PBC | 8 | 8 |
| ARROW INTERNATIONAL, LLC | 6 | 6 |

## Highest-severity recall records in the window

- **Class I** (20261209): Game Changer Products, LLC - Marketed Without an Approved NDA/ANDA: Tainted with sildenafil and acetaminophen.
- **Class I** (20261209): SK Food Group - Product contains biscuits that were recalled by the supplier due to potential Listeria monocytogenes contamination
- **Class I** (20261209): Pioneer Frozen Foods, LLC - Potential to be contaminated with Listeria monocytogenes
- **Class I** (20261209): Armanino Foods of Distinction, Inc. - Undeclared tree nuts (pine nuts).
- **Class I** (20261209): Buddy's Kitchen Inc - Potential Listeria monocytogenes contamination.

![Recall records per report date](recalls_last_30d.png)

![Recall records by severity class](recalls_by_class.png)

Data: [openFDA](https://open.fda.gov/) enforcement reports. Not medical advice.
