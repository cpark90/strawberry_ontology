---
id: DX_CHEMICAL_INJURY
type: diagnosis
title: "Chemical injury"
status: draft
aliases: [DGN_CHEMICAL_INJURY]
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
  grounded_in: [PHY_CHEMICAL_INJURY]
---
# Chemical injury

## Summary

`DX_CHEMICAL_INJURY` is chemical injury (phytotoxicity), a non-nutritional disorder. Its conditions are grounded in the unit
[`../knowledge/physiological/chemical-injury.md`](../knowledge/physiological/chemical-injury.md) (`PHY_CHEMICAL_INJURY`). The
diagnosis rests on knowledge conditions and is evaluated when its observations and conditions hold. The injury occurs when the
concentration of the spray solution rises under high temperature and dryness [PDF1.p078.q01], with forced mixtures of products
[PDF1.p078.q02], on weak or root-damaged plants [PDF1.p078.q03] and through the gas of a herbicide used inside the greenhouse
[PDF1.p078.q04].

## Conditions

- **High temperature and dryness, high concentration**: under high temperature and dryness the concentration of the spray
  solution rises; the injury occurs when the drench concentration of a copper product is high in the early period and when the
  drench is repeated several times [PDF1.p078.q01] [PDF1.p078.q05].
- **Forced mixtures**: the injury occurs frequently when a strobilurin product is sprayed in mixture with a functional
  spreader-sticker [PDF1.p078.q02] [PDF1.p078.q06]. The injury often occurs when two or three products are mixed and sprayed
  for pest control [PDF1.p078.q02] [PDF1.p078.q07], and a spray at high temperature induces the injury [PDF1.p078.q07].
- **Damaged roots and weak growth**: caution is required when growth is weak under low temperature and short days, and the
  injury occurs when a product is sprayed while the roots are damaged [PDF1.p078.q03] [PDF1.p078.q05].
- **Gas damage by a herbicide**: when a non-selective herbicide is used inside the greenhouse during the growing period, the
  injury occurs frequently through gas damage [PDF1.p078.q04].
- **Symptoms (requires observation)**, `OBS_IMAGE`: the petals, whose tissue is weak, are damaged heavily, and a state of excess
  humidity at night induces cold injury [PDF1.p078.q08]. The product that the source names stomp causes severe symptoms of
  plant death [PDF1.p078.q09].
- **History of spraying (requires observation)**, `OBS_SPRAY_HISTORY`: the history of pesticide spraying is taken with the item
  of that name of the [differential diagnosis checklist](../knowledge/diagnosis-method/differential-checklist/README.md).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SPRAY_HISTORY=sprayed-under-heat-and-dryness` | mean | undetermined | n/a | n/a | none | `sprayed-in-heat` |
| `C2` | supports | `obs:OBS_SPRAY_HISTORY=sprayed-at-high-temperature` | mean | undetermined | n/a | n/a | none | `sprayed-in-heat` |
| `C3` | supports | `obs:OBS_SPRAY_HISTORY=copper-drench-concentrated-in-early-period` | mean | undetermined | n/a | n/a | none | `copper-drench` |
| `C4` | supports | `obs:OBS_SPRAY_HISTORY=copper-drench-repeated` | mean | undetermined | n/a | n/a | none | `copper-drench` |
| `C5` | supports | `obs:OBS_SPRAY_HISTORY=strobilurin-mixed-with-spreader-sticker` | mean | strong | elicited | PDF1.p078.q06 | occurs heavily | `mixture` |
| `C6` | supports | `obs:OBS_SPRAY_HISTORY=two-or-three-products-mixed` | mean | undetermined | n/a | n/a | none | `mixture` |
| `C7` | supports | `obs:OBS_SPRAY_HISTORY=sprayed-on-weak-growth-in-cold-short-days` | mean | undetermined | n/a | n/a | none | `C7` |
| `C8` | supports | `obs:OBS_SPRAY_HISTORY=sprayed-with-damaged-roots` | mean | undetermined | n/a | n/a | none | `C8` |
| `C9` | supports | `obs:OBS_SPRAY_HISTORY=herbicide-inside-greenhouse-in-growing-period` | mean | strong | elicited | PDF1.p078.q04 | occurs heavily | `C9` |
| `C10` | supports | `obs:OBS_SYMPTOM_PATTERN=petals-damaged` | mean | undetermined | n/a | n/a | none | `C10` |
| `C11` | supports | `obs:OBS_SPRAY_HISTORY=herbicide-stomp-applied & obs:OBS_SYMPTOM_PATTERN=plant-death` | mean | undetermined | n/a | n/a | none | `C11` |

The ground records that state the rows: `C1` [PDF1.p078.q05]; `C2` [PDF1.p078.q07]; `C3` [PDF1.p078.q05]; `C4` [PDF1.p078.q05];
`C5` [PDF1.p078.q06]; `C6` [PDF1.p078.q07]; `C7` [PDF1.p078.q03]; `C8` [PDF1.p078.q03]; `C9` [PDF1.p078.q04]; `C10`
[PDF1.p078.q08]; `C11` [PDF1.p078.q09].

## Differential

- **Nutrient disorders and diseases**: chemical injury is a non-nutritional disorder that is easily confused with nutrient
  disorders and with diseases; the differential diagnosis rules it out as a cause
  ([differential diagnosis checklist](../knowledge/diagnosis-method/differential-checklist/README.md), the item on the history
  of pesticide spraying).
- **Chlorosis**: the type of chemical injury with abnormal new leaves (deformed new leaves and chlorosis early after
  transplanting) is separated as the diagnosis [`DX_CHLOROSIS`](chlorosis.md).

## Measures

- **Choice of product and mixture**: a product registered for the use is chosen and sprayed without forced mixtures, and it is
  used safely at the proper concentration [PDF1.p078.q10].
- **Herbicides**: the total-kill (non-selective) herbicide for the control of weeds around the greenhouse is sprayed before
  transplanting; during the growing period the grass-selective herbicide that the source names nabu is sprayed
  [PDF1.p078.q11].
- **Product names**: a product name is a regulated fact and is checked against the pesticide register of the country before
  use.

## Limits

- No quantitative ground exists: PDF1 p78 holds no threshold of temperature or of concentration that is specific to chemical
  injury; it states only the qualitative conditions high temperature and dryness, high concentration and mixture.
- The herbicide names stomp and nabu are trade names, kept in the Latin spelling of the Korean unit; the source does not give
  their active ingredients.
- All rows stay with observation, the history of spraying and the symptoms; after the observation the diagnosis is
  differentiated by [`../rules/differential-exclusion.md`](../rules/differential-exclusion.md).
- The statement that excess humidity at night induces cold injury [PDF1.p078.q08] names cold injury and gives no row of this
  diagnosis.
