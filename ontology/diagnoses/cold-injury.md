---
id: DX_COLD
type: diagnosis
title: "Cold injury"
status: draft
aliases: [DGN_COLD]
sources: [PDF1, W323, W850, W988]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, ca, us]
relations:
  grounded_in: [ENV_TEMP_NIGHT, ENV_TEMP_LIMIT]
  consumes: [terms]
---
# Cold injury

## Summary

`DX_COLD` is cold injury through a failure of heating. Its conditions are grounded in the units
[`../knowledge/environment/temperature/night.md`](../knowledge/environment/temperature/night.md) (`ENV_TEMP_NIGHT`) and
[`../knowledge/environment/temperature/limit.md`](../knowledge/environment/temperature/limit.md) (`ENV_TEMP_LIMIT`). The minimum
limit temperature at night in winter is 5 °C, and the management takes 8 to 10 °C as its standard [PDF1.p008.q01]. Growth stops
at 5 °C or below [PDF1.p002.q01], and at 0 °C the pollen suffers freezing injury and loses its ability to fertilize
[PDF1.p016.q01].

## Conditions

- **Low night temperature**, `FT_NIGHTTEMP`: the minimum limit temperature at night in winter is 5 °C, and the management takes
  8 to 10 °C as its standard [PDF1.p008.q01]. When the night falls below the minimum limit, chilling injury and freezing injury
  follow. The proper management temperature inside the facility is about 25 °C by day and about 10 °C by night
  [PDF1.p001.q01] [PDF1.p001.q03]. Under insulation the temperature is 15 to 25 °C by day and 10 °C or above by night
  [PDF1.p032.q01].
- **Temperature of growth arrest**: growth stops at a high temperature of 30 °C or above and at 5 °C or below
  [PDF1.p002.q01] [PDF1.p002.q03]. Growth is abnormal when the minimum limit temperature is 5 °C or below [PDF1.p014.q02]. At
  0 °C the pollen suffers freezing injury and loses its ability to fertilize [PDF1.p016.q01].
- **Low soil temperature**, `FT_RT` (substrate temperature): the low limit of the soil temperature is 12 to 13 °C, at which
  growth abnormality arises [PDF1.p017.q01]. A soil temperature of about 18 °C by day is good for the uptake of nutrients, and
  at night it is 10 °C or above [PDF1.p001.q03].
- **Cold wave and late insulation**: the injury occurs when a cold wave strikes from December to February and when the
  insulation of the night starts late [PDF1.p073.q01].
- **Freezing temperature and weak plants**: the injury occurs at 0 °C or below under conditions of low temperature and short
  days and when the vigor is weak and the roots are few; it becomes more severe when the uptake of calcium falls
  [PDF1.p073.q02].
- **Facility**: the injury occurs in facilities without tunnel insulation and in facilities whose two or three layers of film
  retain little heat [PDF1.p073.q03].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `any:air-temp.low` | mean | undetermined | n/a | n/a | none | `air-temp` |
| `C2` | supports | `night:air-temp.cold-night-limit` | mean | undetermined | n/a | n/a | none | `air-temp` |
| `C3` | supports | `any:air-temp.cold-freezing` | mean | undetermined | n/a | n/a | none | `air-temp` |
| `C4` | supports | `all:substrate-temp.low` | mean | undetermined | n/a | n/a | none | `substrate-temp` |
| `C5` | supports | `obs:OBS_NONNUTRIENT=cold-wave` | mean | undetermined | n/a | n/a | none | `C5` |
| `C6` | supports | `obs:OBS_NONNUTRIENT=night-insulation-started-late` | mean | undetermined | n/a | n/a | none | `insulation` |
| `C7` | supports | `obs:OBS_NONNUTRIENT=no-tunnel-insulation-or-poor-film` | mean | undetermined | n/a | n/a | none | `insulation` |
| `C8` | supports | `obs:OBS_ROOT=few-roots-and-weak-vigor` | mean | undetermined | n/a | n/a | none | `C8` |
| `C9` | supports | `obs:OBS_TISSUE=calcium-uptake-lowered` | mean | undetermined | n/a | n/a | none | `C9` |
| `C10` | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-yellow` | mean | undetermined | n/a | n/a | none | `C10` |
| `C11` | supports | `obs:OBS_SYMPTOM_PATTERN=water-soaked-blisters` | mean | undetermined | n/a | n/a | none | `C11` |
| `C12` | supports | `obs:OBS_SYMPTOM_PATTERN=leaf-curl` | mean | undetermined | n/a | n/a | none | `C12` |
| `C13` | supports | `obs:OBS_SYMPTOM_PATTERN=shoot-growth-arrest` | mean | undetermined | n/a | n/a | none | `C13` |
| `C14` | supports | `obs:OBS_SYMPTOM_PATTERN=plant-stunted` | mean | undetermined | n/a | n/a | none | `C14` |
| `C15` | supports | `obs:OBS_NONNUTRIENT=frost-of-minus-1-at-the-flower-for-30-minutes & obs:OBS_STAGE=flowering` | mean | 0.9 | source | W850.q01 | expected kill rate of 90 percent | `C15` |

The ground records that state the rows: `C1` [PDF1.p016.q11] [PDF1.p002.q01] [PDF1.p014.q02]; `C2` [PDF1.p036.q02]
[PDF1.p008.q01]; `C3` [PDF1.p073.q02] [PDF1.p016.q01]; `C4` [PDF1.p017.q01]; `C5` [PDF1.p073.q01]; `C6` [PDF1.p073.q01]; `C7`
[PDF1.p073.q03]; `C8` [PDF1.p073.q02]; `C9` [PDF1.p073.q02]; `C10` [PDF1.p047.q03]; `C11` [PDF1.p047.q03]; `C12`
[PDF1.p047.q03]; `C13` [PDF1.p014.q01]; `C14` [PDF1.p041.q01]; `C15` [W850.q01], a page of Canada on the
open field: flowers in full bloom at -1 °C for 30 minutes.

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.cold-night-limit` | `air-temp` | left | n/a | n/a | 5 | undetermined | source | PDF1.p036.q02, PDF1.p008.q01 | at 5 °C or below at night the pollen loses its ability to fertilize; 5 °C is the lowest limit of the winter night; a term of the phase night |
| `air-temp.cold-freezing` | `air-temp` | left | n/a | n/a | 0 | undetermined | source | PDF1.p073.q02, PDF1.p016.q01 | the injury occurs at 0 °C or below; at 0 °C the pollen freezes; no phase is named |

## Mechanism

- **Roots and leaves**: after chilling injury the leaves yellow through poor root vigor; at a low soil temperature water-soaking
  with blisters occurs; when the air temperature and the soil temperature are low, leaf curl becomes more severe
  [PDF1.p047.q03].
- **Growth arrest**: after chilling injury the symptom of growth arrest occurs [PDF1.p014.q01].
- **Stunting**: the plants suffer chilling injury easily and sunshine is insufficient, so growth shrinks to an extreme degree
  [PDF1.p041.q01].

## Measures

- **Insulation and heating**: the tunnels are covered with a film of high heat retention; the water-curtain insulation is
  started early; a double film is added to the door of the greenhouse; supplemental lighting is applied temporarily
  and an auxiliary hot-air heater is run; calcium is supplied to raise the immunity to low temperature [PDF1.p073.q04].
- **Early morning heating**: in the low-temperature season the initial temperature is raised to 15 °C by hot-air heating in the
  early morning [PDF1.p016.q02].
- **Night and soil temperature**: the night temperature and the soil temperature are kept from falling too low, and a little
  heat is given in the early morning [PDF1.p040.q02].
- **Film and minimum**: in the low-temperature season an additional film is put on the front and the back of the greenhouse,
  and the night temperature is managed at a minimum of 8 °C [PDF1.p008.q02].

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| season | `winter` | higher | elicited | PDF1.p073.q01 | occurs when a cold wave strikes from December to February |

## Differential

- **Flower signs**: black or brown pistils in the centre of the blossom are a sign of frost [W988.q02]; a cold that does not
  kill the flower damages part of the achenes and deforms the fruit [W988.q01] ([`DX_DEFORM`](deformed-fruit.md),
  `METHOD_DEFORMED_FRUIT_DIFFERENTIAL`).

## A sensor series alone

Nights of 3 °C with a high humidity of the air satisfy rows `C1` and `C2` and not `C3`; row `C15` needs the recorded observation. No row of this
diagnosis reads the humidity; the high humidity of the night is read by [`DX_GRAY_MOLD`](gray-mold.md) (row `C2`). The
strength of `C1` and `C2` is undetermined, so their level comes from the default of
[`../rules/graded-evidence.md`](../rules/graded-evidence.md) and from no source. A person then looks at the open flowers for
black centres [W988.q02].

## Limits

- Conditions such as a low temperature of the root zone (soil temperature) and the difference between day and night temperature
  are extended by adding units of knowledge to `grounded_in`.
- The item on the temperature of growth arrest names no feature; row `C1` reads it on the air temperature by day and by night.
- The rendered statements keep chilling injury and freezing injury apart as the wording of the source does; the diagnosis
  `DX_COLD` carries the name cold injury.
- One statement on 5 °C names the lowest temperature [PDF1.p014.q02], whereas the features are means of a phase. A short frost
  can leave the mean above the terms, so a low degree of rows `C1` to `C3` does not rule the injury out.
- The source names no phase for the injury from 5 °C or below [PDF1.p016.q11] and for 0 °C or below [PDF1.p073.q02]; only the
  loss of fertilization at 5 °C or below names the night [PDF1.p036.q02].
- The record on 0 °C or below names it under conditions of low temperature and short days [PDF1.p073.q02]. The registry holds no
  quantity for the day length, so row `C3` reads the temperature alone.
- Row `C4` renders a growth abnormality at a soil temperature of 12 to 13 °C [PDF1.p017.q01]; the source does not call it cold
  injury, and the row reads the soil temperature on the temperature of the substrate.
- Rows `C5` to `C14` have no quantitative source and stay with observation.
- The official Korean table of forcing culture gives a night of 5 to 8 °C at flowering and 5 °C in harvest [W323.q01]. A house
  run at 5 °C at night satisfies row `C2`, although the same country's handbook names 5 °C or below at night as the loss
  of fertilization [PDF1.p036.q02]; the two are not reconciled, and no source read states the damage at the set point.
- Row `C15` takes the number of a page that expects the loss after 30 minutes at the plant. A mean of a phase does not hold
  such a duration, so the row is an observation. The check of the terms reads no negative breakpoint from a record, so no term
  at -1 °C is defined. The strength of row `C15` is the one sourced number of this table.
- The thresholds of the classifier rule `R1` of the decision tree have the origin assumed and enter no row here.
