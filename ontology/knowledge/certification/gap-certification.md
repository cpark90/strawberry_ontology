---
id: CERT_GAP_CERTIFICATION
type: knowledge
title: "Certification of good agricultural practices (GAP) in Korea"
status: draft
domain: certification
sources: [W203, W204, W205, W213, W768, W771]
confidence: moderate
applies_to:
  system: [all]
  practice: [gap]
  cropping_type: [all]
  stage: [all]
  cultivar: [all]
  region: [kr]
relations:
  related_to: [CERT_GAP_HAZARD_MANAGEMENT, CERT_PESTICIDE_SAFE_USE, CERT_FARM_RECORDS, CERT_POSITIVE_LIST_SYSTEM, CERT_INSPECTION_AND_SANCTIONS, CERT_GLOBALGAP, CERT_FARM_WASTE]
---
# Certification of good agricultural practices (GAP) in Korea

## Summary

In Korea a grower who produces and manages a crop by the standard of good agricultural practices (GAP) obtains the GAP
certification from a certification body that the state has designated [W205.q01]. The certification is founded on the
Agricultural and Fishery Products Quality Control Act (version in force 2026-08-27 [W205.q08]); the standard is a notice of
the National Agricultural Products Quality Management Service (NAQS, Notice No. 2026-1, in force 2026-07-06 [W203.q40]) and the
procedure a second notice (No. 2026-16, in force 2026-07-06 [W204.q28]), all read on 2026-12-25. GAP does not forbid synthetic
pesticide or chemical fertilizer; it requires that a pesticide is registered for the crop and used by its safe-use standard
[W203.q15], that its use is recorded [W203.q18] and that a fertilizer meets the official standard [W203.q09]; the record of the
fertilizer is recommended [W203.q11]. The
unit gives the procedure and the chapters of the standard; the hazard management plan stands in `CERT_GAP_HAZARD_MANAGEMENT`.

## Procedure

| step | rule | source |
|---|---|---|
| who applies | a grower who produces and manages the crop by the standard, or a packer who distributes such produce | [W205.q01] |
| who is barred | a person whose GAP certification was cancelled less than 1 year ago | [W205.q07] |
| hazard management plan | written per farmer on Form 1 | [W204.q01] |
| time of application | while the crop grows by the standard, at least 1 month before the first planned harvest; a crop planned by the standard on the same field is accepted as well | [W204.q02] |
| crop harvested two or more times in a row | application while two thirds of the growing period have not passed; the growing period runs from sowing to the end of the harvest | [W204.q03] |
| training before application | the basic GAP training of 2 hours, repeated once every 2 years | [W203.q38], [W204.q09] |
| pass mark | a score of 85 percent or more on the evaluation sheet passes; less fails | [W204.q04] |
| validity | 2 years from the day of certification | [W205.q02] |
| renewal | inspection by the certification body before the validity ends; at least one training within the validity | [W205.q03], [W204.q09] |
| mark | allowed on the packaging, the container, the invoice, the statement of the transaction, signboards and vehicles | [W205.q04] |

A crop that is picked repeatedly over a season, as strawberry is, falls under the two-thirds rule for its latest day of
application [W204.q03].

## Analyses the grower holds

- The soil of the fields is analysed for heavy metals at least once every 5 years and the report is kept [W204.q05]. A result
  of a neighbouring field counts when that field lies within a radius of 500 m from the centre of the field [W204.q06].
- The water used for the crop is analysed against the standard at least once every 5 years [W204.q07]. The analysis is left
  out where tap water is used and where the crop depends on rain alone [W204.q15].
- At the on-site inspection the inspector is entitled to have harvested or stored produce analysed for pesticide residues,
  heavy metals and other hazards [W204.q08].

### Limits of the soil and the water analysis

The GAP standard names the public standards for soil [W203.q07] and water [W203.q13]. Two pages of local authorities, read on
2026-12-25, print the figures.

| soil, zone 1 concern standard [W771.q01], [W771.q02] | mg/kg |
|---|---|
| cadmium | 4 |
| copper | 150 |
| arsenic | 25 |
| mercury | 4 |
| lead | 200 |
| hexavalent chromium | 5 |
| zinc | 300 |
| nickel, excepted under GAP [W203.q07] | 100 |

| river water, grade IV [W768.q01] | value |
|---|---|
| pH | 6.0 to 8.5 |
| biochemical oxygen demand | 8 mg/L or less |
| chemical oxygen demand | 9 mg/L or less |
| total organic carbon | 6 mg/L or less |
| suspended solids | 100 mg/L or less |
| dissolved oxygen | 2.0 mg/L or more |
| total phosphorus, excepted under GAP [W203.q13] | 0.3 mg/L or less |

Water that passes grade IV satisfies this rule, which does not judge its fitness for a nutrient solution; the salts that a substrate crop
bears stand in `CROP_HYDROPONIC_WATER_QUALITY`.

## The chapters of the standard

The standard marks each requirement as mandatory or recommended. The table names the recommended ones; the others are mandatory.

| chapter | core requirement | source |
|---|---|---|
| traceability | the crop is kept apart from ordinary produce from production to shipping; the grower is responsible for the recall of shipped produce with a safety problem | [W203.q01], [W203.q04] |
| seed and planting stock | bought stock carries the guarantee label or the quality label of the seed industry act; self-raised stock is recorded | [W203.q05], [W203.q06] |
| soil | the heavy metals of the soil stay under the zone 1 concern standard of the soil environment act, nickel excepted | [W203.q07] |
| fertilizer | only fertilizer that meets the official standard of the Rural Development Administration; stored apart from produce, packaging, seed and pesticide; recommended: applied by the standard amount of the crop guide or by the soil test recommendation | [W203.q09], [W203.q10], [W203.q12] |
| water | the water meets grade IV of the living-environment standard or the standard for agricultural water of the groundwater rules, nitrogen and phosphorus excepted | [W203.q13] |
| crop protection | only pesticides registered for the crop and the pest, used by the safe-use standard; no other pesticide is detected | [W203.q15] |
| residues and heavy metals in the produce | within the limits of the national food code | [W203.q21] |
| harvest | no worker with symptoms of an infectious disease; clean tools, boxes and vehicles; harvested produce is not left outdoors; recommended: no harvest in the heat of midday | [W203.q27], [W203.q28], [W203.q30], [W203.q29] |
| postharvest | handled in a registered GAP facility, with exceptions | [W203.q31], [W203.q32] |
| environment | pesticide bottles and waste film are collected separately and handed to a collection point or a licensed handler | [W203.q36] |
| workers | workers know the hazards and wear protective equipment | [W203.q37] |

## Postharvest facility and soft fruit

- The standard sends harvested produce through a registered GAP postharvest facility [W203.q31]; where the produce needs no
  washing, drying, peeling, cutting, sorting, trimming or small packing, the criteria of the facility are not applied
  [W203.q32].
- Produce with soft flesh, sold as fresh fruit, whose quality suffers from postharvest handling, needs no postharvest facility
  when it goes directly to the final seller, on condition that the hygiene of the workers is ensured [W204.q13].
- Produce packed into its packaging directly on the field of production needs no facility either, on the same condition
  [W204.q14].
- These two clauses fit the usual handling of strawberries: by the nature of the fruit it moves in most cases from the harvest
  straight into the packing container and into distribution without another treatment [W213.q04]. The hygiene of the pickers
  and of the harvest containers then carries the postharvest safety, which is the subject of `CERT_GAP_HAZARD_MANAGEMENT`.

## Limits

- The standard is general for all crops and has no clause for strawberry; that fresh strawberries fall under the soft-fruit
  clause is a reading of its wording, and no source read names the crop there.
- The figures for soil and river water are copies by a district and a city; the statutes themselves, and the standard for agricultural
  groundwater, were not read. The limits of residues stand in `CERT_PREHARVEST_RESIDUE_LIMITS`.
- The fees, the list of certification bodies and the evaluation sheet with its items and weights were not read. The
  sanctions of the act stand in `CERT_INSPECTION_AND_SANCTIONS`.
- The number of GAP-certified strawberry farms was not read; no source read states it.
- The notices are amended often; the dates of the versions read stand in the summary.
