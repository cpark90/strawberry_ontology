---
id: DX_UNPOLLINATED_FRUIT
type: diagnosis
title: "Unpollinated fruit"
status: draft
aliases: [DGN_UNPOLLINATED_FRUIT]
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
  grounded_in: [PHY_UNPOLLINATED_FRUIT]
  consumes: [terms]
---
# Unpollinated fruit

## Summary

`DX_UNPOLLINATED_FRUIT` is the disorder of unpollinated fruit. The diagnosis is based on conditions of knowledge: it is
evaluated when its observations and conditions hold. Its conditions are grounded in the unit
[`../knowledge/physiological/unpollinated-fruit.md`](../knowledge/physiological/unpollinated-fruit.md)
(`PHY_UNPOLLINATED_FRUIT`). A low air temperature after the flowering period is the direct cause of failed fertilization
[PDF1.p050.q06], and at 5 °C or below at night the pollen loses its ability to fertilize [PDF1.p036.q02].

## Conditions

- **Low temperature after the flowering period (direct cause)**: a low air temperature after the flowering period is the
  direct cause of failed fertilization [PDF1.p050.q06] [PDF1.p050.q14]. The disorder occurs when the vigor of the pollen is
  low through low temperature [PDF1.p074.q01] [PDF1.p074.q04].
- **Threshold of low temperature at night**, `FT_NIGHTTEMP`: at 5 °C or below at night the pollen loses its ability to
  fertilize [PDF1.p036.q02] [PDF1.p036.q05]. At 0 °C the pollen suffers freezing injury and loses its ability to fertilize
  [PDF1.p016.q01].
- **Low temperature with high humidity, and insufficient sunshine**: under conditions of low temperature and high humidity,
  the fertilization rate falls when sunshine is insufficient [PDF1.p050.q07] [PDF1.p050.q14]. Under conditions of low
  temperature and excess moisture, pollination and fertilization fail [PDF1.p036.q03] [PDF1.p036.q05].
- **Period of occurrence**: the disorder occurs on the harvested fruit in the state of low temperature and low sunshine from
  December to February [PDF1.p050.q14].
- **Insufficient uptake of calcium and boron, and an overly dense canopy**: the uptake of calcium and boron, which regulate
  reproduction, is insufficient, and through an overly dense canopy the plant is weighted toward vegetative growth
  [PDF1.p074.q02] [PDF1.p074.q04].
- **Nutrition and roots**: growth is suppressed through a shortage of compost and nutrition; the disorder occurs when the
  roots age through low temperature and high humidity, and when conditions of low temperature and excess moisture last long
  [PDF1.p074.q04].
- **Late introduction of honeybees**: when the honeybees are introduced late, the fertilization rate falls [PDF1.p036.q05].
- **Symptom on the flower and the fruit** (requires observation, `OBS_IMAGE`): the flower opens but, on close inspection, the
  pollen has degenerated and is not formed; through partial fertilization the seeds are crowded; the fruit grows as deformed
  fruit of various shapes; the enlargement of a deformed fruit is late, it does not become a fruit of regular shape, and it
  loses its marketability [PDF1.p074.q05].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `any:air-temp.unpollinated-low` | mean | undetermined | n/a | n/a | none | `low-temperature` |
| `C2` | supports | `night:air-temp.pollen-fertility-loss` | mean | undetermined | n/a | n/a | none | `low-temperature` |
| `C3` | supports | `any:air-temp.pollen-freezing` | mean | undetermined | n/a | n/a | none | `low-temperature` |
| `C4` | supports | `day:air-temp.unpollinated-day-low` | mean | undetermined | n/a | n/a | none | `low-temperature` |
| `C5` | supports | `any:air-temp.unpollinated-low & any:rh.unpollinated-humid & obs:OBS_NONNUTRIENT=insufficient-light` | mean | undetermined | n/a | n/a | none | `low-temperature` |
| `C6` | supports | `any:air-temp.unpollinated-low & any:rh.unpollinated-humid` | mean | undetermined | n/a | n/a | none | `low-temperature` |
| `C7` | supports | `any:air-temp.unpollinated-low & any:rh.unpollinated-humid & obs:OBS_ROOT=aged-roots` | mean | undetermined | n/a | n/a | none | `low-temperature` |
| `C8` | supports | `obs:OBS_TISSUE=calcium-low` | mean | undetermined | n/a | n/a | none | `calcium-and-boron` |
| `C9` | supports | `obs:OBS_TISSUE=boron-low` | mean | undetermined | n/a | n/a | none | `calcium-and-boron` |
| `C10` | supports | `obs:OBS_SYMPTOM_PATTERN=dense-overgrown-canopy` | mean | undetermined | n/a | n/a | none | `C10` |
| `C11` | supports | `obs:OBS_NONNUTRIENT=compost-and-nutrient-shortage` | mean | undetermined | n/a | n/a | none | `C11` |
| `C12` | supports | `obs:OBS_NONNUTRIENT=honeybees-introduced-late` | mean | undetermined | n/a | n/a | none | `C12` |
| `C13` | supports | `obs:OBS_SYMPTOM_PATTERN=pollen-degenerated-and-not-formed` | mean | undetermined | n/a | n/a | none | `C13` |
| `C14` | supports | `obs:OBS_SYMPTOM_PATTERN=seeds-crowded` | mean | undetermined | n/a | n/a | none | `fruit-form` |
| `C15` | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-deformed-in-various-shapes` | mean | undetermined | n/a | n/a | none | `fruit-form` |
| `C16` | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-enlargement-delayed` | mean | undetermined | n/a | n/a | none | `fruit-form` |

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.unpollinated-low` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a low air temperature after the flowering period [PDF1.p050.q06], which lowers the vigor of the pollen [PDF1.p074.q01]; the source gives no number and no phase |
| `air-temp.pollen-fertility-loss` | `air-temp` | left | n/a | n/a | 5 | undetermined | source | PDF1.p036.q02 | at 5 °C or below at night the pollen loses its ability to fertilize; a term of the phase night |
| `air-temp.pollen-freezing` | `air-temp` | left | n/a | n/a | 0 | undetermined | source | PDF1.p016.q01 | at 0 °C the pollen suffers freezing injury; no phase is named |
| `air-temp.unpollinated-day-low` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a low temperature by day hinders the maturing of the pollen and gives unpollinated fruit [PDF1.p036.q04]; the source gives no number; a term of the phase day |
| `rh.unpollinated-humid` | `rh` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | high humidity [PDF1.p050.q07] or excess moisture [PDF1.p036.q03] together with low temperature; the source gives no number and no phase |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| season | `winter` | higher | elicited | PDF1.p050.q14 | occurs from December to February at low temperature and low sunshine |

## Differential

- **Cold injury, deformed fruit and excessive vegetative growth**: the low temperature of the flowering period is the direct
  cause of unpollinated fruit, so the diagnosis overlaps with [`DX_COLD`](cold-injury.md) (cold injury), and in its outcome,
  the expression of deformed fruit, it overlaps with [`DX_DEFORM`](deformed-fruit.md) (deformed fruit). The cause axis of the
  overly dense canopy touches [`DX_VEG_OVER`](excessive-vegetative-growth.md). The cause axis, the failure of pollination, is
  distinct, so unpollinated fruit is observed as a separate diagnosis.

## Measures

- **Light**: in the period of little sunshine, the covers are rolled up so that the interception of light is good, and
  supplemental lighting is applied [PDF1.p074.q06].
- **Assimilation**: the assimilation function of the leaves is raised [PDF1.p074.q06].
- **Magnesium**: a magnesium product is drenched and applied as a foliar spray [PDF1.p074.q06].
- **Roots**: a root-vigor product that the source names by trade name is drenched to strengthen the function of the roots
  [PDF1.p074.q06]. A product name is a regulated fact and is checked against the register of the country before use.
- **Removal**: severely deformed fruit is removed early [PDF1.p074.q06].
- **Adenosine and honeybees**: adenosine is sprayed, and the release of honeybees is managed [PDF1.p074.q06].

## Limits

- The quantitative criteria that the Korean originals name are the loss of the ability to fertilize at 5 °C or below at night
  (PDF1 p36), the freezing injury of the pollen at 0 °C (PDF1 p16) and the period of occurrence from December to February
  under low temperature and low sunshine (PDF1 p50); the originals name no other number.
- The Korean originals name no observation id for the symptom; `OBS_IMAGE` is the observation of an image of a symptom of the
  registry of features, and it is named here for the symptom on the flower and the fruit.
- The trade name of the root-vigor product in [PDF1.p074.q06] is not rendered in this unit.
- Only the rows `C2` and `C3` read a number. The low temperature by day and without a phase and the high humidity have terms
  of the shape `word`, which are not evaluated; the other rows stay with observation.
- The features are means of a phase over the period of a case. A single night of 5 °C or below can leave the mean above the
  terms, so a degree of 0 does not rule the disorder out.
- The source names 0 °C as one temperature [PDF1.p016.q01]; the term reads it as 0 °C or below.
- The statements hold for the period from flowering on [PDF1.p050.q06]; the rows on temperature do not test the stage.
- The row `C4` renders a statement that the prose does not hold: a low temperature by day hinders the maturing of the
  pollen, which gives unpollinated fruit [PDF1.p036.q04].
- The source writes excess moisture in [PDF1.p036.q03] without saying whether it means the air or the soil; the rows read it
  on the humidity of the air.
- The registry of features holds no observation item for the history of fertilization, irrigation and management. The rows
  on that history name `OBS_NONNUTRIENT`, whose question on an unusual treatment is the nearest item.
- The rows name `OBS_SYMPTOM_PATTERN` for the form of a symptom that the prose assigns to `OBS_IMAGE`; an image is one way
  to observe it.
