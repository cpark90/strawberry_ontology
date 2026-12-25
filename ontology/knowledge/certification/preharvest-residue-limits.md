---
id: CERT_PREHARVEST_RESIDUE_LIMITS
type: knowledge
title: "Residue limits for strawberry before shipping and the calculation of a deferred shipping date in Korea"
status: draft
domain: certification
sources: [W205, W208, W210]
confidence: moderate
applies_to:
  system: [all]
  practice: [all]
  cropping_type: [all]
  stage: [fruiting, harvest]
  cultivar: [all]
  region: [kr]
relations:
  related_to: [CERT_POSITIVE_LIST_SYSTEM, CERT_PESTICIDE_SAFE_USE, CERT_EXPORT_RESIDUE_REQUIREMENTS, IPM_SPRAY_PRACTICE]
---
# Residue limits for strawberry before shipping and the calculation of a deferred shipping date in Korea

## Summary

Korea inspects the safety of produce at the stage of production against a safety standard, and at the stage of distribution
and sale against the residue limits of the food law [W205.q05]. The standard for the stage of production is a notice of the
Ministry of Food and Drug Safety; the file read on 2026-12-25 prints neither its number nor its date and names 2024-01-01 as
the base date of its review [W210.q13]. Its Annex 1 gives, per crop and active ingredient, a residue limit for each day from
10 days before shipping to the day of shipping [W210.q02], and it holds rows for strawberry from no. 173 to no. 229
[W210.q05], [W210.q16]. A residue found some days before shipping is thereby judged against a higher limit than on the day of
shipping, because the residue declines with the time since spraying [W210.q09]. Where the residue is above the limit, the notice gives a formula for
the day from which the fruit is shipped [W210.q04].

## How the limit before shipping is built

- The limit on the day of shipping is the maximum residue limit of the national food code [W210.q01].
- The limits of the days before shipping count from the day the sample is received [W210.q12].
- The decay constant is a proportional constant for the decline of the residue on a crop with the time since spraying
  [W210.q09].
- The limit of a day before shipping is the limit of the day of shipping multiplied by e raised to the product of the decay
  constant and the number of days before shipping [W210.q14].
- Where Annex 1 has no row for the pesticide on the crop, where the sample is received earlier than 10 days before shipping,
  or where the limit of the day of shipping has changed, the limit is calculated with a decay constant chosen by the rules of
  Annex 2 [W210.q03].

## Four of the strawberry rows

The values are in mg/kg, for the day the sample is received, as printed in the file read on 2026-12-25.

| active ingredient | 10 days before | 7 days before | 5 days before | 3 days before | 1 day before | day of shipping | source |
|---|---|---|---|---|---|---|---|
| acequinocyl | 3.17 | 2.24 | 1.72 | 1.41 | 1.12 | 1.0 | [W210.q05] |
| boscalid | 12.90 | 9.71 | 8.03 | 6.64 | 5.50 | 5.0 | [W210.q06] |
| fludioxonil | 37.91 | 15.68 | 8.71 | 4.83 | 2.68 | 2.0 | [W210.q07] |
| spinetoram | 0.44 | 0.35 | 0.30 | 0.25 | 0.22 | 0.2 | [W210.q08] |

The rows differ in how steeply the limit falls: for fludioxonil the limit 10 days before shipping is about 19 times the limit
of the day of shipping, for boscalid about 2.6 times [W210.q07], [W210.q06]. The steepness is the decay constant of the
ingredient on strawberry and not a statement on its toxicity [W210.q09].

## When the residue is above the limit

1. The period until the residue has fallen to the limit, the deferred-shipping period, is the natural logarithm of the detected
   value divided by the limit of the day of shipping, divided by the decay constant [W210.q15].
2. The deferred shipping day is the day the sample was received plus that period [W210.q10].
3. The day from which the fruit is shipped is the deferred shipping day plus 1 day [W210.q11].

The act names the measures that follow a failed inspection at the stage of production: the disposal of the produce, its
change of use or the deferral of its shipping, and the improvement or the ban on use of the land, the water and the materials
[W205.q06].

## Meaning for a strawberry grower

- A sample that is received within 10 days of the shipping of the fruit is judged by the column of the days that remain until
  shipping [W210.q02], [W210.q12].
- The table is no licence to spray close to the harvest. The time of use and the number of applications of a pesticide are
  part of its safe-use standard [W208.q02], which stands in `CERT_PESTICIDE_SAFE_USE`; the table states only how an inspection
  reads a residue that is found.
- The limits of the day of shipping in the table are the national limits [W210.q01]; an export market applies its own, which
  is the subject of `CERT_EXPORT_RESIDUE_REQUIREMENTS`.

## Limits

- The four rows are examples from the rows for strawberry; the unit does not copy the table. The whole table is read in the
  notice.
- The file gives no number and no date of the notice, so the version is identified only by the day of reading and by the
  review base date. The limits of Annex 1 follow the food code and change with it; a value is checked in the current notice
  before it is used.
- The ratios of about 19 and about 2.6 are divisions of the printed values (37.91 by 2.0 and 12.90 by 5.0) made for this
  unit.
- The decay constants of Annex 2 for strawberry were not read row by row; none is reported.
- No source read states how often strawberry farms are sampled at the stage of production.
