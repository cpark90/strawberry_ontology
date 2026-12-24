---
id: DX_MOTH
type: diagnosis
title: "Moth risk"
status: draft
aliases: [DGN_MOTH]
sources: [PDF1]
confidence: low
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [PEST_MOTH]
---
# Moth risk

## Summary

`DX_MOTH` is the risk of an occurrence of moths (the tobacco cutworm and the beet armyworm), which feed voraciously in the
high-temperature season. Its threshold conditions are grounded in the unit
[`../knowledge/pests/moth.md`](../knowledge/pests/moth.md) (`PEST_MOTH`). The diagnosis rests on knowledge conditions and is
evaluated when its observations and conditions hold. The tobacco cutworm is a voracious pest, and the effort goes to early
control in the high-temperature season [PDF1.p102.q01].

## Conditions

- **Voracious feeding in the high-temperature season, species by period**: the tobacco cutworm is a voracious pest, and the
  effort goes to early control in the high-temperature season [PDF1.p102.q01]. During the nursery period the pest is mainly the
  tobacco cutworm, and in February to March it is the larva of the beet armyworm [PDF1.p102.q03]. An adult lays about 1800 eggs
  [PDF1.p102.q04].
- **Adjacent soybean fields and entry with ventilation**: the pest occurs in quantity in nursery fields next to soybean fields
  [PDF1.p102.q02]. It comes in from soybean fields around the transplanted field [PDF1.p102.q05]. When the amount of ventilation
  increases, more adults come in from outside [PDF1.p052.q06].
- **Count of the pest (requires observation)**, `OBS_PEST`: a pest needs an observation, a count of the adults or of the marks
  of damage.
- **Damage (requires observation)**, `OBS_PEST`: the larvae gnaw the underside of the leaves and make messy holes
  [PDF1.p102.q06]. As the larvae grow, the amount they eat increases and only the leaf stalks are left [PDF1.p102.q07]. The
  larvae damage the flower clusters that emerge right after the start of heat retention [PDF1.p102.q08]. They damage the fruit
  and, when nothing is left to eat, enter the fruit [PDF1.p102.q09]. The larvae of the tobacco cutworm feed intensively on young
  flowers [PDF1.p052.q07].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `obs:OBS_PEST=messy-holes-gnawed-from-leaf-underside` | mean | undetermined | n/a | n/a | none | `leaf-feeding` |
| C2 | supports | `obs:OBS_PEST=only-leaf-stalks-left` | mean | undetermined | n/a | n/a | none | `leaf-feeding` |
| C3 | supports | `obs:OBS_PEST=larvae-on-flower-clusters` | mean | undetermined | n/a | n/a | none | `flower-feeding` |
| C4 | supports | `obs:OBS_PEST=young-flowers-eaten-by-larvae` | mean | undetermined | n/a | n/a | none | `flower-feeding` |
| C5 | supports | `obs:OBS_PEST=larvae-on-or-in-fruit` | mean | undetermined | n/a | n/a | none | C5 |
| C6 | supports | `obs:OBS_NONNUTRIENT=nursery-field-next-to-soybean-field` | mean | strong | elicited | PDF1.p102.q02 | occurs heavily | `soybean-field` |
| C7 | supports | `obs:OBS_NONNUTRIENT=soybean-field-around-transplanted-field` | mean | undetermined | n/a | n/a | none | `soybean-field` |
| C8 | supports | `obs:OBS_NONNUTRIENT=increased-ventilation` | mean | undetermined | n/a | n/a | none | C8 |

## Measures

- **Insect screen**: an insect screen is installed on the sides of the facility to block the entry of adult moths
  [PDF1.p102.q10].
- **Coverage**: the spray liquid is applied evenly up to the underside of the leaves [PDF1.p102.q11].
- **Environment-friendly insecticide**: control is carried out with an environment-friendly insecticide, for which the source
  names one product [PDF1.p102.q12].
- **Products**: the source names three products that are used [PDF1.p102.q13]; a product name is a regulated fact and is checked
  against the pesticide register of the country before use.

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | `fruiting` | higher | elicited | PDF1.p054.q15 | fourth entry of the list of pests in mid growth |
| stage | `harvest` | higher | elicited | PDF1.p054.q19 | fifth entry of the list of pests in late growth |
| season | `warm-season` | higher | elicited | PDF1.p102.q01 | in the high-temperature season |

## Limits

- No quantitative ground exists for a temperature threshold: the source gives only the qualitative conditions of the
  high-temperature season and of the period (February to March), and the number of eggs laid (1800).
- The product names of the source are not rendered in this unit.
- Every row stays with observation: no ground record gives a number for a condition of the occurrence, and no feature of a farm
  reads a pest.
- The entries of the lists by growth stage [PDF1.p054.q15] [PDF1.p054.q19] name the tobacco cutworm alone and not the beet
  armyworm.
- The statement on the species by period [PDF1.p102.q03] tells which species is present and not how often the pest occurs, so it
  gives no prior.
- The registry holds no observation of the surroundings of a field; the rows on the soybean fields and on the ventilation stand
  under `OBS_NONNUTRIENT`.
