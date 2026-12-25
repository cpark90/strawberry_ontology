---
id: DX_DEFORM
type: diagnosis
title: "Deformed fruit disorder"
status: draft
aliases: [DGN_DEFORM]
sources: [PDF1, PDF3, W176, W301, W323, W977, W988, W989]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, us]
relations:
  grounded_in: [PHY_DEFORM_FRUIT, NUT_B]
  consumes: [terms]
---
# Deformed fruit disorder

## Summary

`DX_DEFORM` is the physiological disorder of deformed fruit. Its threshold conditions are grounded in the units
[`../knowledge/physiological/deformed-fruit.md`](../knowledge/physiological/deformed-fruit.md) (`PHY_DEFORM_FRUIT`) and
[`../knowledge/nutrients/micro/B.md`](../knowledge/nutrients/micro/B.md) (`NUT_B`). Under hot, dry conditions deformed fruit
increases and quality falls [PDF1.p015.q01]. A feature is referenced by its entity id; its definition stands in the registry
[`../entities/features.md`](../entities/features.md).

## Conditions

- **Temperature stress in the period of flowering and fertilization**: at a high night temperature after the flowering period
  the pistils and stamens degenerate; at a low day temperature, poor maturation of the pollen leads to unpollinated fruit; at
  low temperature deformed fruit occurs frequently through poor enlargement [PDF1.p036.q01] [PDF1.p036.q04].
- **Heat with dryness, and water stress** (`FT_DAYTEMP` high, `FT_RH` dry): under hot, dry conditions deformed fruit increases
  and quality falls [PDF1.p015.q01]. Under excess humidity the ability to self-fertilize is low and the fruit is deformed
  [PDF1.p036.q04].
- **Insufficient uptake of boron and calcium**: a reduced uptake of boron and calcium induces constricted fruit, fruit with a
  lifted calyx and white-tip fruit (PDF1 p72). The ground is the units `NUT_B` and `PHY_DEFORM_FRUIT`.
- **Types of deformed fruit and their causes** (requires observation, `OBS_SYMPTOM_PATTERN`): the table of types gives the
  causes of stubby fruit as impaired fertilization, high temperature with dryness and weakened plant vigor; of mummified fruit
  as poor conditions of light interception and insufficient water supply; and of white-tip fruit (fruit with poor color at the
  tip) as high night temperature, low soil temperature, water shortage and calcium shortage [PDF1.p072.q02]. The causes of
  constricted fruit are low temperature, excessive vegetative growth and insufficient boron uptake [PDF1.p072.q01]
  [PDF1.p072.q02].
- **Further causes**: the tip stays unfertilized through injury by black mulch film in the hot season; the uptake of boron is
  hindered by excess nitrogen and by early irrigation; nutrients do not accumulate because of a high night temperature
  [PDF1.p075.q01].
- **Numeric criteria**: from flowering to maturity an accumulated temperature of 600 to 1000 degrees is needed, and the fruit
  is harvested about 40 days after flowering [PDF1.p037.q02]. The proper number of fruits set per flower cluster is about 5 to
  8 [PDF1.p037.q01] [PDF1.p037.q02]. The temperature is held at 23 to 25 °C by day and at 8 to 10 °C at night
  [PDF1.p038.q01].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `any:rh.excess` | mean | undetermined | n/a | n/a | none | air-humidity |
| C2 | supports | `any:air-temp.deform-hot & any:rh.dry` | mean | undetermined | n/a | n/a | none | air-humidity |
| C3 | supports | `any:air-temp.deform-low` | mean | strong | elicited | PDF1.p036.q04 | occurs heavily | air-temperature |
| C4 | supports | `night:air-temp.deform-night-cold` | mean | undetermined | n/a | n/a | none | air-temperature |
| C5 | supports | `night:air-temp.deform-night-high` | mean | undetermined | n/a | n/a | none | air-temperature |
| C6 | supports | `all:substrate-temp.deform-low` | mean | undetermined | n/a | n/a | none | C6 |
| C7 | supports | `obs:OBS_TISSUE=boron-low` | mean | undetermined | n/a | n/a | none | boron-uptake |
| C8 | supports | `obs:OBS_NONNUTRIENT=nitrogen-excess-fertilization & obs:OBS_NONNUTRIENT=early-irrigation` | mean | undetermined | n/a | n/a | none | boron-uptake |
| C9 | supports | `obs:OBS_TISSUE=calcium-low` | mean | undetermined | n/a | n/a | none | C9 |
| C10 | supports | `obs:OBS_NONNUTRIENT=water-shortage` | mean | undetermined | n/a | n/a | none | C10 |
| C11 | supports | `obs:OBS_NONNUTRIENT=insufficient-light` | mean | undetermined | n/a | n/a | none | C11 |
| C12 | supports | `obs:OBS_SYMPTOM_PATTERN=weak-vigor` | mean | undetermined | n/a | n/a | none | C12 |
| C13 | supports | `obs:OBS_SYMPTOM_PATTERN=excessive-vegetative-growth` | mean | undetermined | n/a | n/a | none | C13 |
| C14 | supports | `obs:OBS_NONNUTRIENT=black-mulch-injury-in-hot-season` | mean | undetermined | n/a | n/a | none | C14 |
| C15 | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-stubby` | mean | undetermined | n/a | n/a | none | fruit-form |
| C16 | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-mummified` | mean | undetermined | n/a | n/a | none | fruit-form |
| C17 | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-constricted` | mean | undetermined | n/a | n/a | none | fruit-form |
| C18 | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-white-tip` | mean | undetermined | n/a | n/a | none | fruit-form |

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.deform-hot` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | hot and dry conditions increase deformed fruit, PDF1.p015.q01; the source gives no number |
| `air-temp.deform-low` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | deformed fruit occurs heavily at low temperature, PDF1.p036.q04; the source gives no number and no phase |
| `air-temp.deform-night-cold` | `air-temp` | left | n/a | n/a | undetermined | 8 | source | PDF1.p043.q02 | the night is held at a minimum of 8 °C to prevent deformed fruit through cold injury; a term of the phase night |
| `air-temp.deform-night-high` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a high night temperature after the flowering period, PDF1.p036.q04; the source gives no number; a term of the phase night |
| `substrate-temp.deform-low` | `substrate-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a low soil temperature is a cause of white-tip fruit, PDF1.p072.q02; the source gives no number |

## Mechanism

- **Seeds and enlargement**: the enlargement hormone is produced only when the seeds are properly set [PDF1.p037.q01].

## Measures

- **Removal**: deformed fruit is removed early [PDF1.p037.q01]. Severely deformed fruit is removed early
  [PDF1.p074.q03].
- **Boron and calcium**: boric acid is sprayed, and calcium in the nitrate form is supplied [PDF1.p037.q01].
- **Magnesium**: a magnesium product is drenched and applied as a foliar spray [PDF1.p074.q03].
- **Roots**: a root-vigor product that the source names by trade name is drenched [PDF1.p074.q03]. A product name is a
  regulated fact and is checked against the register of the country before use.
- **Pollination**: honeybees are released [PDF1.p074.q03].
- **Night temperature**: the night temperature is held at a minimum of 8 °C to prevent deformed fruit through cold injury
  [PDF1.p043.q02].

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | vegetative | higher | elicited | PDF1.p054.q09 | third entry of the list of disorders in early growth |
| stage | flowering | higher | elicited | PDF1.p054.q09 | third entry of the list of disorders in early growth |
| stage | fruiting | higher | elicited | PDF1.p054.q13 | second entry of the list of disorders in mid growth |
| cultivar | CV_SEOLHYANG | lower | elicited | PDF1.p005.q09 | deformed fruit occurs comparatively little |

## Differential

The signs that part the causes stand side by side in `METHOD_DEFORMED_FRUIT_DIFFERENTIAL`
([`../knowledge/diagnosis-method/nutrient-vs-disease/deformed-fruit-differential.md`](../knowledge/diagnosis-method/nutrient-vs-disease/deformed-fruit-differential.md)).

- Large, hollow, straw-coloured achenes point to the lygus bug ([`DX_LYGUS`](lygus-bug.md)) [W301.q38].
- Achenes of different size point to poor pollination ([`DX_UNPOLLINATED_FRUIT`](unpollinated-fruit.md)) [W988.q03].
- Black or brown pistils in the open flowers point to cold ([`DX_COLD`](cold-injury.md)) [W988.q02].
- A leaf analysis confirms boron ([`DX_B_DEF`](boron-deficiency.md)) [W989.q04].

## Limits

- The detailed conditions by type of deformed fruit (stubby fruit, mummified fruit, white-tip fruit and others) stand in the
  unit `PHY_DEFORM_FRUIT`; they are added by extending `grounded_in`.
- The statement that a reduced uptake of boron and calcium induces fruit with a lifted calyx carries a page and no ground id.
- The source gives the accumulated temperature as 600 to 1000 degrees without stating the base temperature or the unit of
  accumulation [PDF1.p037.q02].
- The form of calcium in [PDF1.p037.q01] is read as the nitrate form: the source word is the older Korean term that PDF3
  equates with nitrate nitrogen [PDF3.p034.q02]. The same word also reads as the acetate form, and the source does not explain
  it further.
- The trade name of the root-vigor product in [PDF1.p074.q03] is not rendered in this unit.
- The hot and dry conditions, the low temperature, the high night temperature and the low soil temperature have no quantitative
  source; their terms have the shape `word` and are not evaluated. The one number is the night minimum of 8 °C [PDF1.p043.q02].
- The source gives no number for the humidity of this diagnosis. The rows read excess humidity on the term `rh.excess`, whose
  level of about 85 % is the general night level of the source [PDF1.p001.q04].
- The low day temperature leads to unpollinated fruit [PDF1.p036.q04] and gives no row here; that disorder is
  `DX_UNPOLLINATED_FRUIT` ([`unpollinated-fruit.md`](unpollinated-fruit.md)).
- The accumulated temperature [PDF1.p037.q02], the number of fruits per cluster [PDF1.p037.q01] and the temperatures of
  management [PDF1.p038.q01] are criteria of proper growth. No source states the disorder at a value outside them, so they give
  no row.
- The types of deformed fruit, their causes and the state of nutrition have no quantitative source here and stay with observation.
- The registry of features holds no item for the way of cultivation and of fertilization; the findings on them stand under
  `OBS_NONNUTRIENT`, the item that asks for an unusual treatment and for the growing environment.
- The official Korean table of forcing culture gives a night of 5 to 8 °C at flowering and 5 °C in harvest [W323.q01], below
  the night minimum of 8 °C of this diagnosis [PDF1.p043.q02]. A house that follows the table satisfies row `C4`; the two
  sources are not reconciled.
- Black mulch film, which row `C14` names as a cause in the hot season [PDF1.p075.q01], is also recommended for soil warmth
  and weed control [W176.q28] [W977.q05]; no source read weighs that gain against the deformed tip
  (`CROP_PLASTIC_MULCH_COLOUR`).
