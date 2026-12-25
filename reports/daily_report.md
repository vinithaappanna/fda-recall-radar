# FDA Recall Radar - daily report

Window: 2026-11-25 to 2026-12-25 (by report date). openFDA last_updated by endpoint: device 2026-12-16, drug 2026-12-16, food 2026-12-16. Generated 2026-12-25 15:05 UTC.

**323 recall records** across 4 report dates with records. Multiple records can belong to the same recall event.

Latest report date with a retrieved record: 2026-12-16. That date describes this sample, not the completeness of the source.

> **Stale upstream data:** openFDA metadata dates are over 7 days old (device 9 days, drug 9 days, food 9 days). Recent report dates may be underrepresented.

## Retrieved records by source endpoint

Counts after record deduplication. A zero means no records in this sample for that endpoint, not proof of no recall events. Latest retrieved dates describe the sample, not endpoint freshness.

| Source endpoint | Recall records | Distinct valid report dates | Latest retrieved report date |
| --- | ---: | ---: | --- |
| device | 196 | 4 | 2026-12-16 |
| drug | 45 | 4 | 2026-12-16 |
| food | 82 | 4 | 2026-12-16 |

## By severity

| Classification | Recall records |
| --- | ---: |
| Class I | 60 |
| Class II | 253 |
| Class III | 8 |
| Other or unclassified | 2 |

## By product area

| Product type | Recall records |
| --- | ---: |
| Devices | 196 |
| Food | 82 |
| Drugs | 45 |

## Reporting lag

Days from recall initiation to the enforcement report, over the 323 recall records in the window with both dates: median **42**, p90 68, longest 1070.

| Classification | Recall records | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Class I | 60 | 33.0 | 74 |
| Class II | 253 | 43 | 69 |
| Class III | 8 | 48.5 | 50 |

Lag distribution (records with both dates):

| Lag | Recall records | Share |
| --- | ---: | ---: |
| 0-14 days | 2 | 0.6% |
| 15-30 days | 73 | 22.6% |
| 31-60 days | 209 | 64.7% |
| 61-90 days | 26 | 8.1% |
| over 90 days | 13 | 4.0% |

Firms with the highest Class I share (3+ recall records in the window; small counts are noisy):

| Firm | Recall records | Class I | Class I share |
| --- | ---: | ---: | ---: |
| ONCE UPON A FARM PBC | 8 | 8 | 100.0% |
| ARROW INTERNATIONAL, LLC | 6 | 6 | 100.0% |
| FRESHPOINT CENTRAL FLORIDA, INC. | 4 | 4 | 100.0% |
| Abbott Diabetes Care, Inc. | 3 | 3 | 100.0% |
| Frutas y Hortalizas del Sur S.A. | 3 | 3 | 100.0% |

Report-date concentration: 323 dated records in the sample across 4 report dates. The busiest date, 2026-12-16, accounts for 113/323 (35.0%). Records are not distinct recall events, and this does not establish openFDA's publication schedule.

18 calendar days between the first and last report dates have no retrieved records. This does not establish days without events.

Median gap between report dates: 7 days. Longest gaps:

| From | To | Days |
| --- | --- | ---: |
| 2026-11-25 | 2026-12-02 | 7 |
| 2026-12-02 | 2026-12-09 | 7 |
| 2026-12-09 | 2026-12-16 | 7 |

Median lag by report month (months with 10+ usable lags; timing can reflect collection and posting):

| Report month | Records with usable lag | All dated records | Median lag (days) |
| --- | ---: | ---: | ---: |
| 2026-11 | 72 | 72 | 49 |
| 2026-12 | 251 | 251 | 41 |

Recall status by classification (current window; Ongoing means FDA has not yet terminated the recall, not that products remain on shelves). Ongoing share uses all records, including records with unknown status:

| Classification | Recall records | Ongoing | Unknown status | Ongoing share |
| --- | ---: | ---: | ---: | ---: |
| Class I | 60 | 58 | 0 | 96.7% |
| Class II | 253 | 247 | 0 | 97.6% |
| Class III | 8 | 4 | 0 | 50.0% |
| Not Yet Classified | 2 | 2 | 0 | 100.0% |

Ongoing share by product type with 95% Wilson intervals (types under 10 recall records skipped; Ongoing means FDA has not terminated the recall; recent records are more likely to be open, so this mixes status with recall age). The share includes unknown statuses in the denominator. Intervals treat records as independent, but one event can contribute multiple records:

| Product type | Recall records | Ongoing | Unknown status | Share | 95% interval |
| --- | ---: | ---: | ---: | ---: | --- |
| Devices | 196 | 196 | 0 | 100.0% | 98.1% to 100.0% |
| Drugs | 45 | 45 | 0 | 100.0% | 92.1% to 100.0% |
| Food | 82 | 70 | 0 | 85.4% | 76.1% to 91.4% |

Class I share by product type with 95% Wilson intervals (types under 10 recall records skipped). The denominator includes all records, even if their class is unknown. The intervals assume independent records; a single event can contribute more than one record. This is not a test of differences between product types:

| Product type | Recall records | Class I | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Food | 82 | 33 | 40.2% | 30.3% to 51.1% |
| Devices | 196 | 25 | 12.8% | 8.8% to 18.1% |
| Drugs | 45 | 2 | 4.4% | 1.2% to 14.8% |

Class I concentration: 60 Class I records from 29 firms; the top 3 firms hold 35.0% (window only, exact firm names):

| Firm | Class I records |
| --- | ---: |
| ONCE UPON A FARM PBC | 8 |
| Medline Industries, LP | 7 |
| ARROW INTERNATIONAL, LLC | 6 |

Recall records by initiation month vs report month (window records with both dates; the latest initiation months are incomplete because reports arrive late, and old initiations appear only once reported):

| Month | Initiated | Reported |
| --- | ---: | ---: |
| 2025-01 | 1 | 0 |
| 2026-02 | 1 | 0 |
| 2026-03 | 2 | 0 |
| 2026-08 | 7 | 0 |
| 2026-09 | 20 | 0 |
| 2026-10 | 161 | 0 |
| 2026-11 | 129 | 72 |
| 2026-12 | 1 | 251 |

Ongoing recall records by product type (age since initiation). Ongoing does not mean product is still on shelves. Missing, invalid or future initiation dates do not enter the age figures.

| Product type | All ongoing records | Records with usable age | Median age (days) | Oldest (days) | Records over 90 days |
| --- | ---: | ---: | ---: | ---: | ---: |
| Devices | 196 | 196 | 67 | 1100 | 24 |
| Food | 70 | 70 | 52.5 | 309 | 4 |
| Drugs | 45 | 45 | 45 | 93 | 1 |

Class I share by reason theme with 95% Wilson intervals (themes under 10 recall records skipped; themes come from a keyword heuristic, not an FDA taxonomy; heavily overlapping intervals are weak evidence of a real difference):

| Theme | Recall records | Class I | Share | 95% interval |
| --- | ---: | ---: | ---: | --- |
| Device defect / performance | 30 | 12 | 40.0% | 24.6% to 57.7% |
| Labeling / undeclared allergen | 46 | 18 | 39.1% | 26.4% to 53.5% |
| Contamination / particulate | 60 | 13 | 21.7% | 13.1% to 33.6% |
| Software / cybersecurity | 18 | 3 | 16.7% | 5.8% to 39.2% |
| Other | 94 | 14 | 14.9% | 9.1% to 23.5% |
| Sterility | 40 | 0 | 0.0% | 0.0% to 8.8% |
| Manufacturing practice (CGMP) | 27 | 0 | 0.0% | 0.0% to 12.5% |

Firms recurring across report months in the archive: 27 of 281 firms appear in two or more report months (exact name match after trimming, archive period only, so a lower bound):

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
| Wednesday | 323 | 4 | 100.0% |
| Thursday | 0 | 0 | 0.0% |
| Friday | 0 | 0 | 0.0% |
| Saturday | 0 | 0 | 0.0% |
| Sunday | 0 | 0 | 0.0% |

## Recalls that look like one event

Grouping on exact firm, reason text, report date and class (a heuristic, not an FDA event id): 47 of 156 groups hold two or more recall numbers, covering 66.2% of recall records.

Records and groups by class (records without a firm or reason text are left out):

| Class | Recall records | Groups |
| --- | ---: | ---: |
| Class I | 60 | 29 |
| Class II | 253 | 119 |
| Class III | 8 | 6 |
| Not Yet Classified | 2 | 2 |

| Firm | Class | Recall numbers | Reason (start) |
| --- | --- | ---: | --- |
| EPM PACKAGING, INC. | Class II | 22 | cgmp deviations |
| CARDINAL HEALTH 200, LLC | Class II | 18 | kits include extension tubing sets recalled by supplier welmed. affected tubing  |
| INTEGRA LIFESCIENCES CORP. (NEUROSCIENCES) | Class II | 14 | the devices do not meet the endotoxin limits required by ansi/aami st72 and iso  |
| HUEL INC | Class II | 12 | wheat cross-contact contamination |
| ISOTIS ORTHOBIOLOGICS, INC. | Class II | 11 | plastic particulates may be present in bone putty. |

Archive coverage by report month (whole archive; early months are partial because the archive only holds records fetched since this project started):

| Report month | Archived | Class I | Class I share |
| --- | ---: | ---: | ---: |
| 2026-10 | 266 | 29 | 10.9% |
| 2026-11 | 383 | 58 | 15.1% |
| 2026-12 | 250 | 45 | 18.0% |

Lag by product type (days, slowest first):

| Product type | Recall records | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Devices | 196 | 49 | 74 |
| Drugs | 45 | 36 | 36 |
| Food | 82 | 33 | 55 |

Reporting lag by reason theme (days, slowest median first; themes come from a keyword heuristic, not an FDA taxonomy, and long lags can reflect date errors):

| Theme | Recalls with lag | Median lag | p90 |
| --- | ---: | ---: | ---: |
| Other | 94 | 49 | 69 |
| Labeling / undeclared allergen | 46 | 48.5 | 75 |
| Device defect / performance | 30 | 48 | 120 |
| Software / cybersecurity | 18 | 41.5 | 77 |
| Sterility | 40 | 41 | 71 |
| Manufacturing practice (CGMP) | 27 | 36 | 36 |
| Contamination / particulate | 60 | 29 | 54 |

Recalls reported more than 60 days after initiation, by class (the cut-off is illustrative, not an FDA standard; long lags can also reflect date errors):

| Class | Recalls with lag | Slow | Share |
| --- | ---: | ---: | ---: |
| Not Yet Classified | 2 | 1 | 50.0% |
| Class I | 60 | 8 | 13.3% |
| Class II | 253 | 30 | 11.9% |
| Class III | 8 | 0 | 0.0% |

Slowest to reach the enforcement report (dates as published by openFDA; very long lags may be old recalls newly classified or source date errors):

| Recall number | Firm | Class | Lag (days) |
| --- | --- | --- | ---: |
| Z-0473-2027 | Philips Ultrasound, LLC | Class II | 1070 |
| H-0211-2027 | Ever Fresh Fruit Company LLC | Class I | 664 |
| H-0276-2027 | USA LESS Inc. | Class I | 300 |
| Z-0547-2027 | LUMIBIRD INC | Class II | 268 |
| H-0226-2027 | Gear Isle | Class I | 258 |

## Top recalling firms

- EPM Packaging, Inc. (22)
- Cardinal Health 200, LLC (18)
- Medline Industries, LP (17)
- Integra LifeSciences Corp. (NeuroSciences) (14)
- HUEL INC (12)
- IsoTis OrthoBiologics, Inc. (11)
- RAYSEARCH LABORATORIES AB (9)
- Joonsung Trading, Inc. (8)
- ONCE UPON A FARM PBC (8)
- Boston Scientific Corporation (7)

## Severity by product area

Class I share uses all retrieved records in that product type, including other or unclassified records.

| Product type | Class I | Class II | Class III | Other or unclassified | All records | Class I share |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Devices | 25 | 170 | 1 | 0 | 196 | 13% |
| Drugs | 2 | 40 | 1 | 2 | 45 | 4% |
| Food | 33 | 43 | 6 | 0 | 82 | 40% |

## Recall records by week

A week with a note is not comparable with a full week. No note does not prove a week is complete.

| Week of | Recall records | Class I | Coverage note |
| --- | ---: | ---: | --- |
| 2026-11-23 | 72 | 15 | starts before the window |
| 2026-11-30 | 93 | 30 |  |
| 2026-12-07 | 45 | 10 |  |
| 2026-12-14 | 113 | 5 | runs past the openFDA update date |
| 2026-12-21 | 0 | 0 | runs past the window end; runs past the openFDA update date |

## Recall reason themes

Keyword grouping of the free-text reason (illustrative heuristic, not an FDA taxonomy).

![Recalls by reason theme](recall_themes.png)

| Theme | Recall records | Class I |
| --- | ---: | ---: |
| Other | 94 | 14 |
| Contamination / particulate | 60 | 13 |
| Labeling / undeclared allergen | 46 | 18 |
| Sterility | 40 | 0 |
| Device defect / performance | 30 | 12 |
| Manufacturing practice (CGMP) | 27 | 0 |
| Software / cybersecurity | 18 | 3 |
| Potency / dissolution / stability | 6 | 0 |
| Regulatory clearance | 2 | 0 |

## Top reason theme by product area

| Product area | Recall records | Top theme | Share of area |
| --- | ---: | --- | ---: |
| Devices | 196 | Other | 36% |
| Drugs | 45 | Manufacturing practice (CGMP) | 60% |
| Food | 82 | Contamination / particulate | 39% |

## Top recalling firms by product area

| Product area | Firm | Recall records | Class I |
| --- | --- | ---: | ---: |
| Devices | Cardinal Health 200, LLC | 18 | 0 |
| Devices | Medline Industries, LP | 17 | 7 |
| Devices | Integra LifeSciences Corp. (NeuroSciences) | 14 | 0 |
| Drugs | EPM Packaging, Inc. | 22 | 0 |
| Drugs | Granules Pharmaceuticals Inc. | 2 | 0 |
| Drugs | NxStage Medical | 2 | 0 |
| Food | HUEL INC | 12 | 0 |
| Food | ONCE UPON A FARM PBC | 8 | 8 |
| Food | Joonsung Trading, Inc. | 8 | 0 |

## Recall status

| Status | Recall records | Share |
| --- | ---: | ---: |
| Ongoing | 311 | 96% |
| Completed | 11 | 3% |
| Terminated | 1 | 0% |

## Age of ongoing recall records

Days since initiation for records marked Ongoing. Missing, invalid or future initiation dates do not enter the age figures.

| Class | All ongoing records | Records with usable age | Median age (days) | Oldest (days) | Records over 90 days |
| --- | ---: | ---: | ---: | ---: | ---: |
| Class I | 58 | 58 | 56 | 309 | 4 |
| Class II | 247 | 247 | 59 | 1100 | 24 |
| Class III | 4 | 4 | 51 | 70 | 0 |
| Not Yet Classified | 2 | 2 | 67.5 | 93 | 1 |

## Reason themes by month

Top reason themes overall (keyword heuristic, not an FDA taxonomy), by report month.

| Month | Other | Contamination / particulate | Labeling / undeclared allergen | Sterility | Other themes |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2026-11 | 38 | 12 | 10 | 3 | 9 |
| 2026-12 | 56 | 48 | 36 | 37 | 74 |

## Class I share by month

Share of recall records classed as Class I (most serious) by report month. Recent months can be partial because records in this limited sample appear to arrive in batches (not confirmed as openFDA practice).

| Month | Recall records | Class I | Share |
| --- | ---: | ---: | ---: |
| 2026-11 | 72 | 15 | 21% |
| 2026-12 | 251 | 45 | 18% |

![Top recalling firms](top_firms.png)

## Firm concentration

132 distinct firms have 323 recall records in the window. The top 5 firms account for 26% of recall records and 12% of Class I records.

- EPM Packaging, Inc.: 22
- Cardinal Health 200, LLC: 18
- Medline Industries, LP: 17
- Integra LifeSciences Corp. (NeuroSciences): 14
- HUEL INC: 12

## Oldest ongoing recall records

Longest-open records marked Ongoing, by days since initiation.

| Recall number | Firm | Class | Initiated | Age (days) |
| --- | --- | --- | --- | ---: |
| Z-0473-2027 | Philips Ultrasound, LLC | Class II | 2023-12-21 | 1100 |
| H-0276-2027 | USA LESS Inc. | Class I | 2026-02-19 | 309 |
| Z-0547-2027 | LUMIBIRD INC | Class II | 2026-03-09 | 291 |
| H-0226-2027 | Gear Isle | Class I | 2026-03-19 | 281 |
| Z-0563-2027 | Agilent Technologies Singapore (International) Pte Ltd | Class II | 2026-08-11 | 136 |

## Ongoing Class I notices, longest open first

58 ongoing Class I records in 27 groups (same firm, reason text, report date and product type; not an FDA event id). Showing 10. Window records only. Ongoing does not mean product is still on shelves. Not medical advice.

| Firm | Product type | Records | Days since initiation | Reason (start) |
| --- | --- | ---: | ---: | --- |
| USA LESS Inc. | Food | 1 | 309 | Presence of undeclared drug ingredient Tadalafil. |
| Gear Isle | Food | 1 | 281 | FDA analysis has found the product to be tainted with tadalafil. |
| Ana Salazar Modela Tu Cuerpo | Food | 1 | 120 | Lipofit Extreme 2.0 Fat Burner contains fluoxetine in the daytime (am) tablets and 2,4-din |
| GLOBAL MIX INC. | Food | 1 | 95 | Products appear to contain toxic yellow oleander |
| COMPACT MEDICAL INC. | Devices | 2 | 90 | A hole may develop in the bellows. If this happens, tidal volume can leak from the device  |
| Frutas y Hortalizas del Sur S.A. | Food | 3 | 85 | Potential E. coli O145:H28 Contamination |
| Merit Medical Systems, Inc. | Devices | 1 | 79 | A quality issue may result in the radiopaque tip separating from catheter tip. |
| NATURAL FOOD INGREDIENTS INC | Food | 1 | 76 | Organic Date Powder positive for Salmonella |
| BWI Companies, Inc | Food | 1 | 73 | Potential Salmonella contamination. |
| Medline Industries, LP | Devices | 7 | 72 | All beds and their associated pendants, accessories, replacement parts, and bed-containing |

_Firm names: 3 recall records in this window used a spelling that differs only in case, commas, periods or spacing from the most common one, and are grouped under that one. Different legal suffixes or subsidiaries are not merged; the archive keeps FDA's original text._

## Source data notes

Scope: the 323 recall records with a report date in the rolling window 2026-11-25 to 2026-12-25, not the whole archive (899 records keyed by recall_number; the archive keeps records after they leave the window); 2 of the window records have no recall_number and are not in the archive. Of the 323: 0 lack an initiation date, 0 have an unparseable date, 0 are reported before their initiation date, 0 lack a classification. Reporting lag requires both dates and a report date on or after initiation. Open-record age requires Ongoing status and an initiation date no later than the window end. Missing classification alone does not exclude a record from either calculation.

_Window total includes 2 recall records with no recall_number; they are reported here but cannot be keyed into the archive._

## Repeat recallers

Named firms with 3+ recall records in the window. Records without a firm name are excluded. Record counts are a review screen, not a finding about a firm.

| Firm | Recall records | Class I |
| --- | ---: | ---: |
| EPM Packaging, Inc. | 22 | 0 |
| Cardinal Health 200, LLC | 18 | 0 |
| Medline Industries, LP | 17 | 7 |
| Integra LifeSciences Corp. (NeuroSciences) | 14 | 0 |
| HUEL INC | 12 | 0 |

## Changes FDA made to archived records

3 status or classification changes on 3 recall records, all changes logged since tracking began. A lower bound: only records still inside the fetch window are rechecked. Seen on is the run that noticed the change, not the date FDA made it.

| Field | From | To | Changes |
| --- | --- | --- | ---: |
| status | Completed | Terminated | 2 |
| status | Ongoing | Completed | 1 |

Most recently noticed (up to 5):

| Seen on | Recall number | Product type | Field | From | To |
| --- | --- | --- | --- | --- | --- |
| 2026-12-22 | H-0247-2027 | Food | status | Ongoing | Completed |
| 2026-12-04 | H-0199-2027 | Food | status | Completed | Terminated |
| 2026-12-04 | H-0197-2027 | Food | status | Completed | Terminated |

## Highest-severity recall records in the window

- **Class I** (20261216): FRESHPOINT CENTRAL FLORIDA, INC. - Breakfast Sandwiches were produced using recalled biscuits from biscuits recalled due to possible contamination with Listeria monocytogenes) (4 recall records with the same firm, date and reason text)
- **Class I** (20261216): USA LESS Inc. - Presence of undeclared drug ingredient Tadalafil.
- **Class I** (20261209): Game Changer Products, LLC - Marketed Without an Approved NDA/ANDA: Tainted with sildenafil and acetaminophen.
- **Class I** (20261209): SK Food Group - Product contains biscuits that were recalled by the supplier due to potential Listeria monocytogenes contamination
- **Class I** (20261209): Pioneer Frozen Foods, LLC - Potential to be contaminated with Listeria monocytogenes

![Recall records per report date](recalls_last_30d.png)

![Recall records by severity class](recalls_by_class.png)

Data: [openFDA](https://open.fda.gov/) enforcement reports. Not medical advice.
