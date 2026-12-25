---
id: DX_PHYTOPHTHORA
type: diagnosis
title: "Phytophthora risk"
status: draft
aliases: [DGN_PHYTOPHTHORA]
sources: [PDF1, W142]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [DIS_PHYTOPHTHORA]
  consumes: [terms]
---
# Phytophthora risk

## Summary

`DX_PHYTOPHTHORA` is the risk of an occurrence of phytophthora under over-wet conditions with insufficient ventilation. Its
threshold conditions are grounded in the unit
[`../knowledge/diseases/phytophthora.md`](../knowledge/diseases/phytophthora.md) (`DIS_PHYTOPHTHORA`). The diagnosis rests on
knowledge conditions and is evaluated when its observations and conditions hold. The disease is transmitted through soil and
through water and occurs under over-wet conditions when ventilation is insufficient [PDF1.p090.q01]. The summary table of
diseases prints its growth temperature as 28 to 20 °C [PDF1.p110.q02].

## Conditions

- **Over-wetting and insufficient ventilation** (`FT_RH` humid; `FT_DAYTEMP` 20 to 28 °C; `FT_RT` not low): the disease is
  transmitted through soil and through water, and occurs under over-wet conditions when ventilation is insufficient
  [PDF1.p090.q01]. The pathogen is a mid-to-high-temperature fungus [PDF1.p090.q02]. The row for phytophthora of the summary
  table of diseases gives a fungus as pathogen, a growth temperature printed as 28 to 20, primary transmission by soil,
  secondary transmission by soil (irrigation water), and a degree of damage of +++ [PDF1.p110.q02]; this growth temperature
  of 28 to 20 (a mid-to-high-temperature pathogen) is the numeric criterion of this diagnosis (PDF1 p110).
- **Poor drainage and over-irrigation**: the disease occurs in quantity with poor drainage, with over-irrigation, in
  nutrient-solution culture, and in open-field nursery fields in the rainy season [PDF1.p090.q03].
- **Cultivar**: the cultivar Seolhyang is especially susceptible to phytophthora [PDF1.p090.q04].
- **Symptom on the whole plant (requires observation)**, `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN`: the disease occurs on the
  whole plant, including the roots, the stem base, the stems and the fruit, and causes wilting [PDF1.p090.q05]. At first the
  leaves wilt and the flower clusters start to droop [PDF1.p051.q05].
- **Symptom on the fruit (requires observation)**, `OBS_SYMPTOM_PATTERN`: the fruit turns water-soaked and grayish brown, white
  mold forms, and it gives off a foul odor [PDF1.p090.q06].
- **Symptom on the roots and the crown (requires observation)**, `OBS_ROOT`: the root hairs soften and separate, the crown
  browns, and the plant wilts [PDF1.p090.q07]. When the roots are dug up, the tissue softens and separates [PDF1.p051.q06].

Conditions of further sources:

- The Korean agency names a condition of 25 °C [W142.q14].
- Repeated cropping, over-wetting and poor drainage spread the disease with water [W142.q14]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `any:rh.excess & obs:OBS_NONNUTRIENT=insufficient-ventilation` | mean | undetermined | n/a | n/a | none | `over-wetting` |
| C2 | supports | `obs:OBS_NONNUTRIENT=poor-drainage` | mean | strong | elicited | PDF1.p090.q03 | occurs heavily | `over-wetting` |
| C3 | supports | `obs:OBS_NONNUTRIENT=over-irrigation` | mean | strong | elicited | PDF1.p090.q03 | occurs heavily | `over-wetting` |
| C4 | supports | `any:air-temp.phytophthora-growth` | mean | undetermined | n/a | n/a | none | `air-temp` |
| C5 | supports | `obs:OBS_SYMPTOM_PART=whole-plant & obs:OBS_SYMPTOM_PATTERN=wilting` | mean | undetermined | n/a | n/a | none | `wilting` |
| C6 | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-wilt-and-flower-clusters-droop` | mean | undetermined | n/a | n/a | none | `wilting` |
| C7 | supports | `obs:OBS_SYMPTOM_PART=fruit & obs:OBS_SYMPTOM_PATTERN=water-soaked-grayish-brown-with-white-mold` | mean | undetermined | n/a | n/a | none | C7 |
| C8 | supports | `obs:OBS_ROOT=root-hairs-soft-and-separating` | mean | undetermined | n/a | n/a | none | `root-observation` |
| C9 | supports | `obs:OBS_ROOT=crown-brown` | mean | undetermined | n/a | n/a | none | `root-observation` |
| `C10` | supports | `any:air-temp.phytophthora-agency` | mean | undetermined | n/a | n/a | none | `air-temp` |
| `C11` | supports | `obs:OBS_NONNUTRIENT=repeated-cropping-and-waterlogging` | mean | undetermined | n/a | n/a | none | `over-wetting` |

The ground records that state the added rows: `C10` [W142.q14]; `C11` [W142.q14].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.phytophthora-growth` | `air-temp` | trapezoid | undetermined | 20 | 28 | undetermined | source | PDF1.p110.q02 | the growth temperature of the pathogen, printed as 28 to 20; the column of the table is in °C and names neither the air nor the soil |
| `air-temp.phytophthora-agency` | `air-temp` | trapezoid | undetermined | 25 | 25 | undetermined | source | W142.q14 | temperature of the condition of the agency |

## Measures

- **Limit of chemical control**: once the disease has occurred, the effect of chemical control is small [PDF1.p090.q02].
- **Disinfection**: the soil and the substrate are disinfected [PDF1.p090.q08].
- **Ridges**: in cultivation in the low-temperature season, high ridges are used [PDF1.p090.q09].
- **Phosphite**: a phosphite is prepared and applied as a drench [PDF1.p090.q11].
- **Products named in the text**: the source names one curative product against phytophthora for spraying [PDF1.p090.q10]. It
  states that a water-dispersible granule registered for phytophthora is used safely [PDF1.p030.q01], and it names three
  products and phosphorous acid for a drench treatment [PDF1.p030.q02]. A product name is a regulated fact and is checked
  against the pesticide register of the country before use.

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | `vegetative` | higher | elicited | PDF1.p054.q10 | fourth entry of the list of diseases in early growth |
| stage | `flowering` | higher | elicited | PDF1.p054.q10 | fourth entry of the list of diseases in early growth |
| stage | `fruiting` | higher | elicited | PDF1.p054.q14 | fourth entry of the list of diseases in mid growth |
| season | `cold-season` | higher | elicited | PDF1.p051.q04 | in the low-temperature, humid period |
| season | `rainy-season` | higher | elicited | PDF1.p090.q03 | in open-field nursery fields in the rainy season |
| system | `elevated-hydroponic` | higher | elicited | PDF1.p090.q03 | in nutrient-solution culture |
| cultivar | `CV_SEOLHYANG` | higher | elicited | PDF1.p090.q04 | especially susceptible |

## Limits

- The growth temperature of the summary table of diseases (PDF1 p110) is a summary of the table; the source prints the range
  as 28 to 20.
- The conditions of management, such as the disinfection of the soil and the substrate and the drench with phosphorous acid, are
  extended by adding units of knowledge to `grounded_in`.
- The observation ids of the symptoms are assigned in this unit; the Korean files name no observation id for them.
- The product names of the source are not rendered in this unit.
- The symptoms, the drainage, the irrigation and the ventilation have no quantitative source and stay with observation. The source
  does not tell whether "over-wet" [PDF1.p090.q01] means the air or the soil; the row C1 reads it on the relative humidity.
- The row C4 reads the growth temperature of the pathogen [PDF1.p110.q02], which is no temperature of the occurrence of the disease
  and covers the ordinary temperature of the day; alone it separates nothing.
- The statements on temperature stand side by side: the pathogen is a mid-to-high-temperature fungus [PDF1.p090.q02], and the
  disease occurs much in the low-temperature, humid period [PDF1.p051.q04].
- The prior of the rainy season holds for open-field nursery fields [PDF1.p090.q03]. The prior of the system reads
  nutrient-solution culture as the value `elevated-hydroponic`, the only value of the vocabulary for it.
- No ground record supports the condition of a root-zone temperature that is not low, so no row reads it.
