---
id: DX_WILT
type: diagnosis
title: "Wilt risk"
status: draft
aliases: [DGN_WILT]
sources: [PDF1, W142, W919, W991]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [DIS_WILT]
  consumes: [terms]
---
# Wilt risk

## Summary

`DX_WILT` is the risk that wilt occurs under hot, humid conditions and on acid soil. The diagnosis is based on conditions of
knowledge: it is evaluated when its observations and conditions hold. Its threshold conditions are grounded in the unit
[`../knowledge/diseases/wilt.md`](../knowledge/diseases/wilt.md) (`DIS_WILT`). Wilt occurs in quantity under hot, humid
conditions at 28 °C [PDF1.p084.q03], and its incidence falls as the soil temperature drops to 16 °C or below [PDF1.p051.q02].

## Conditions

- **Hot and humid**, `FT_DAYTEMP` and `FT_RH`: wilt occurs in quantity under hot, humid conditions at 28 °C [PDF1.p084.q03],
  and it occurs in quantity in the hot season [PDF1.p084.q01].
- **Soil temperature**, `FT_RT`: the incidence falls as the soil temperature drops to 16 °C or below [PDF1.p051.q02].
- **Acid soil and soil-borne transmission by chlamydospores**: wilt occurs in quantity when the soil pH value is too low
  [PDF1.p084.q04]. Chlamydospores in the soil are the main source of infection, and the disease is transmitted through the
  roots [PDF1.p084.q02]. The risk rises when dense planting makes ventilation poor (PDF1 p84).
- **Statement of PDF1 p30**: it is a bacterial disease that occurs often with high temperature and acid soil
  [PDF1.p030.q03].
- **Period**: it occurs in the cool, humid period of the early to middle phase of heat retention [PDF1.p051.q08].
- **Symptoms on the leaves** (requires observation, `OBS_IMAGE`): the new leaves turn yellowish green or become small
  [PDF1.p084.q05]. The leaves emerge lopsided, with uneven leaflets [PDF1.p084.q06].
- **Symptoms on the roots and the crown** (requires observation, `OBS_ROOT`): the roots and the crown are browned
  [PDF1.p084.q07]. The whole of the vessels turns blackish brown [PDF1.p084.q08]. The roots rot blackish brown and the plant
  wilts [PDF1.p084.q09].
- **Symptoms on the plant** (requires observation, `OBS_IMAGE`): the plant shrinks, the flower trusses wilt, and harvest
  becomes impossible [PDF1.p051.q09].

Conditions of further sources:

- The Korean agency names a high temperature of about 28 °C with high salt and a low pH of the soil [W142.q09].
- In elevated hydroponics the wilt on a bed mulched with green film began in early October and rose more than on a bare bed [W919.q03]; the substrate under the film was warmer [W919.q05]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `any:air-temp.wilt-outbreak & any:rh.excess` | mean | strong | elicited | PDF1.p084.q03 | occurs heavily | `air-temp-and-rh` |
| `C2` | supports | `any:air-temp.wilt-cool & any:rh.excess` | mean | undetermined | n/a | n/a | none | `air-temp-and-rh` |
| `C3` | supports | `any:air-temp.wilt-hot & all:supply-ph.wilt-acid` | mean | undetermined | n/a | n/a | none | `acid-soil` |
| `C4` | supports | `all:supply-ph.wilt-acid` | mean | strong | elicited | PDF1.p084.q04 | occurs heavily | `acid-soil` |
| `C5` | opposes | `all:substrate-temp.wilt-cool` | mean | undetermined | n/a | n/a | none | `C5` |
| `C6` | supports | `obs:OBS_NONNUTRIENT=dense-planting-with-poor-ventilation` | mean | undetermined | n/a | n/a | none | `C6` |
| `C7` | supports | `obs:OBS_SYMPTOM_PATTERN=new-leaves-yellowish-green-or-small` | mean | undetermined | n/a | n/a | none | `leaf-symptom` |
| `C8` | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-lopsided-with-uneven-leaflets` | mean | undetermined | n/a | n/a | none | `leaf-symptom` |
| `C9` | supports | `obs:OBS_ROOT=roots-and-crown-brown` | mean | undetermined | n/a | n/a | none | `root-and-crown-symptom` |
| `C10` | supports | `obs:OBS_CROWN_CUT=vessels-blackish-brown` | mean | undetermined | n/a | n/a | none | `root-and-crown-symptom` |
| `C11` | supports | `obs:OBS_ROOT=roots-rotted-blackish-brown & obs:OBS_SYMPTOM_PATTERN=wilting` | mean | undetermined | n/a | n/a | none | `root-and-crown-symptom` |
| `C12` | supports | `obs:OBS_SYMPTOM_PATTERN=plant-shrunken-and-flower-trusses-wilted` | mean | undetermined | n/a | n/a | none | `C12` |
| `C13` | supports | `any:air-temp.wilt-agency` | mean | undetermined | n/a | n/a | none | `air-temp-and-rh` |
| `C14` | supports | `obs:OBS_NONNUTRIENT=bed-mulched-with-film-and-warm-substrate` | mean | undetermined | n/a | n/a | none | `C14` |

The ground records that state the added rows: `C13` [W142.q09]; `C14` [W919.q03] [W919.q05].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.wilt-outbreak` | `air-temp` | triangle | undetermined | 28 | 28 | undetermined | source | PDF1.p084.q03 | the hot and humid condition at 28 °C; no phase is named |
| `air-temp.wilt-cool` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | the cool, humid period of the early to middle phase of heat retention [PDF1.p051.q08]; the source gives no number and no phase |
| `air-temp.wilt-hot` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | high temperature together with acid soil [PDF1.p030.q03]; the source gives no number and no phase |
| `supply-ph.wilt-acid` | `supply-ph` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a soil pH value that is too low [PDF1.p084.q04]; the source gives no number, and the feature reads the supplied solution |
| `substrate-temp.wilt-cool` | `substrate-temp` | left | n/a | n/a | 16 | undetermined | source | PDF1.p051.q02 | the incidence falls as the soil temperature drops to 16 °C or below |
| `air-temp.wilt-agency` | `air-temp` | trapezoid | undetermined | 28 | 28 | undetermined | source | W142.q09 | high temperature of about 28 °C |

## Mechanism

- **Fungus gnat**: damage by the larvae of the fungus gnat aggravates the symptoms [PDF1.p051.q03].

## Measures

- **Clean stock**: seedlings are raised from disease-free mother plants in a disease-free field [PDF1.p084.q10].
- **Soil disinfection**: the soil is disinfected with calcium cyanamide or with one named product [PDF1.p084.q11].
- **Drench after transplanting**: after transplanting, one named product, for which a second product name is given in
  parentheses, is drenched into the soil [PDF1.p084.q12].
- **Microbial agents**: microbial agents, given by two product names, are drenched [PDF1.p084.q13].
- **Fungus gnat**: an insecticide for the control of the fungus gnat is drenched [PDF1.p084.q14].
- **Product names**: a product name is a regulated fact and is checked against the pesticide register of the country before
  use.

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | `establishment` | higher | elicited | PDF1.p054.q06 | third in the list of diseases of establishment |
| stage | `vegetative` | much-higher | elicited | PDF1.p054.q10 | first in the list of diseases of early growth |
| stage | `flowering` | much-higher | elicited | PDF1.p054.q10 | first in the list of diseases of early growth |
| stage | `harvest` | higher | elicited | PDF1.p054.q18 | third in the list of diseases of late growth |
| season | `warm-season` | higher | elicited | PDF1.p084.q01 | occurs heavily in the hot season |
| cultivar | `CV_SEOLHYANG` | higher | elicited | PDF1.p110.q14 | anthracnose, wilt and gray mold occur much |
| cultivar | `CV_MAEHYANG` | higher | elicited | W991.q03 | occurred much on Maehyang |

## Limits

- PDF1 p84 describes transmission by chlamydospores [PDF1.p084.q02], and PDF1 p30 calls wilt a bacterial disease
  [PDF1.p030.q03]. The conflict of wording of the source is kept as it is; it is preserved in the unit of knowledge as well.
- The numeric criteria that the Korean originals name are the 28 °C of the hot, humid conditions [PDF1.p084.q03] and the soil
  temperature of 16 °C or below [PDF1.p051.q02]; the originals name no other number.
- The statement [PDF1.p084.q04] is translated as a soil pH value that is too low; the source says that the soil acidity is
  too low and gives no value, and the Korean originals read it as acid soil.
- The Korean originals name no observation id for this diagnosis; `OBS_IMAGE` and `OBS_ROOT` are the observations of the
  registry of features that the symptoms of the leaves, of the plant and of the roots correspond to.
- The statement [PDF1.p084.q06] uses two colloquial names of the source for a leaf with uneven leaflets; it is translated
  literally.
- The conditions of management, among them the raising of seedlings from disease-free mother plants, the soil disinfection
  and the control of the fungus gnat, are extended by adding units of knowledge to `grounded_in`.
- The trade names of the products in [PDF1.p084.q11], [PDF1.p084.q12] and [PDF1.p084.q13] are not rendered in this unit.
  Whether the two names of [PDF1.p084.q12] are two trade names or a material with its trade name is undetermined.
- The statement on dense planting and poor ventilation carries a page reference in the prose; its record is [PDF1.p084.q15],
  and the row `C6` renders it.
- The source speaks of the soil temperature [PDF1.p051.q02]; the row `C5` reads it on `FT_RT`, which the registry
  [`../entities/features.md`](../entities/features.md) defines as the substrate temperature.
- The source names a hot, humid condition [PDF1.p084.q03] and a cool, humid period [PDF1.p051.q08] for the occurrence. Both
  stand as rows and are not reconciled; the second has no number and is not evaluated.
- The acid soil has no quantitative source: its term has the shape `word` and is not evaluated, and no feature measures the
  pH of the soil. The symptoms and the dense planting stay with observation.
- The chlamydospores in the soil [PDF1.p084.q02] are not visible to a person and have no observation item, so they have no
  row. The damage by the fungus gnat aggravates the symptoms [PDF1.p051.q03] and is no condition of the occurrence.
- The rows name `OBS_SYMPTOM_PATTERN` for the form of a symptom that the prose assigns to `OBS_IMAGE`; an image is one way
  to observe it.
- A survey of 2001 to 2003 found Fusarium wilt in 37 of 214 fields, with up to 30 % of the plants diseased [W991.q02] [W991.q05]; the
  diseased soils had a high electrical conductivity and a low pH [W991.q04]. The survey is of soil culture and gives no row.
