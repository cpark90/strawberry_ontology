---
id: DX_VEG_UNDER
type: diagnosis
title: "Insufficient vegetative growth"
status: draft
aliases: [DGN_VEG_UNDER]
sources: [PDF1, PDF2]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [PHY_PLANT_FATIGUE, ENV_TEMP_LIMIT]
  consumes: [terms]
---
# Insufficient vegetative growth

## Summary

`DX_VEG_UNDER` is insufficient vegetative growth. Its threshold conditions are grounded in the units
[`../knowledge/physiological/plant-fatigue.md`](../knowledge/physiological/plant-fatigue.md) (`PHY_PLANT_FATIGUE`) and
[`../knowledge/environment/temperature/limit.md`](../knowledge/environment/temperature/limit.md) (`ENV_TEMP_LIMIT`). Growth is
suppressed at a low temperature of 5 °C or below [PDF1.p011.q03]. The statements of PDF2 reinforce the diagnosis with the
mechanisms of nitrogen and magnesium deficiency, of low temperature and of antagonism between nutrients.

## Conditions

- **Stagnant growth under low temperature and weak light** (`FT_DH` stagnant): under extreme low temperature and lack of
  sunlight, from late December through January, the vigor declines, the emergence of the flower clusters is delayed, and the
  increase of the plant height, of the leaf area and of the number of leaves is weak. Plant fatigue occurs from late December
  through January, the period of extreme low temperature and lack of sunlight, and it is a phenomenon of extremely poor growth
  under low temperature and weak light [PDF1.p040.q01] [PDF1.p040.q03].
- **Appearance of the plant** (requires observation, `OBS_IMAGE`): the plant looks without strength, which points to dryness,
  excess moisture, low air temperature and low soil temperature [PDF1.p040.q03].
- **Temperatures at which growth stops** (`FT_DAYTEMP` low or high): growth is suppressed at a low temperature of 5 °C or
  below [PDF1.p011.q03], and growth stops at a high temperature of 30 °C or above (PDF1 p11) (PDF1 p2).
- **Insufficient nutrient uptake, against a background of low CO2**: ventilation is short in the cold season, and the supply
  of nutrients and of trace components is insufficient. Poor growth arises when the nutrient supply in the fruiting period is
  too small [PDF1.p053.q01] [PDF1.p053.q02] and when the supply of trace components for the regulation of growth is small
  [PDF1.p053.q01].
- **Cold injury and roots**: poor growth arises from cold injury through exposure to low temperature, and from the failure of
  early root establishment and of the emergence of fine roots [PDF1.p053.q02].
- **Short sunshine in winter**: when sunshine is short in winter, few new leaves emerge, the flower clusters are thin and
  fruit enlargement becomes slow [PDF1.p011.q02].
- **Root zone temperature**: the optimum temperature for the growth of the underground part is 18 to 20 °C [PDF1.p017.q03].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `any:air-temp.insufficient-growth-low & obs:OBS_NONNUTRIENT=insufficient-light` | mean | undetermined | n/a | n/a | none | air-temperature |
| C2 | supports | `any:air-temp.low` | mean | undetermined | n/a | n/a | none | air-temperature |
| C3 | supports | `any:air-temp.high` | mean | undetermined | n/a | n/a | none | air-temperature |
| C4 | supports | `obs:OBS_SYMPTOM_PATTERN=plant-without-strength` | mean | undetermined | n/a | n/a | none | C4 |
| C5 | supports | `obs:OBS_NONNUTRIENT=nutrient-supply-too-small & obs:OBS_STAGE=fruiting` | mean | undetermined | n/a | n/a | none | nutrient-supply |
| C6 | supports | `obs:OBS_NONNUTRIENT=trace-element-supply-too-small` | mean | undetermined | n/a | n/a | none | nutrient-supply |
| C7 | supports | `obs:OBS_NONNUTRIENT=cold-injury-suffered` | mean | undetermined | n/a | n/a | none | C7 |
| C8 | supports | `obs:OBS_ROOT=early-rooting-failed & obs:OBS_ROOT=fine-roots-absent` | mean | undetermined | n/a | n/a | none | C8 |
| C9 | supports | `obs:OBS_NONNUTRIENT=insufficient-light & obs:OBS_SEASON=winter` | mean | undetermined | n/a | n/a | none | C9 |

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.insufficient-growth-low` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | growth is extremely poor under low temperature and weak light, PDF1.p040.q01; the source gives no number |

## Mechanism

- **Translocation to the roots**: plant fatigue occurs when nutrients do not move properly to the roots [PDF1.p040.q03].
- **Overwintering period**: as the uptake and the use of nutrients decline, the plant stops growing (PDF1 p41, a summary). The
  aging of the roots advances and few new roots emerge [PDF1.p041.q02].
- **Nitrogen shortage**: under a shortage of nitrogen growth is poor and the plant is dwarfed, flowering and flower set are
  poor, and the leaves yellow from the lower leaves on and then become necrotic (PDF2 p2, a summary).
- **Low temperature and uptake**: under management at low temperature the uptake of phosphate, potassium and nitrate nitrogen
  falls; when the soil temperature is raised from 10 °C to 15 and 25 °C, the uptake rises 1 to 3 times (PDF2 p18, a summary).
- **Antagonism**: an excess of K lowers Mg, and a ratio K:Mg of 4:1 is recommended; excessive fertilization with N and P
  induces Mg deficiency; an excess of NO3 lowers SO4 (PDF2 p10, a summary).
- **Phosphorus excess**: an excess of phosphorus makes zinc, iron and copper insoluble and leads to their deficiency (PDF2
  p18, a summary).
- **pH**: when the pH leaves its range, the availability of the trace elements changes; as the pH rises, phosphorus, iron,
  manganese and boron fall sharply (PDF2 p11) (PDF2 p12), a summary.
- **Soluble salts**: the soluble salt concentration is the total concentration of the mineral nutrients that are dissolved and
  present in the root zone of the substrate [PDF2.p018.q01].

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| season | winter | higher | elicited | PDF1.p040.q01 | occurs from late December through January |

## Differential

- **Root development failure**: when a rise of the EC accompanies the stagnant growth, the diagnosis leans toward
  `DX_ROOT_POOR` (R3a) ([`root-development-failure.md`](root-development-failure.md)).

## Measures

The measures promote growth.

- **Morning heating**: slight heating in the early morning promotes growth [PDF1.p040.q04]. The house is heated early in the
  morning and CO2 is applied [PDF1.p041.q03].
- **Spray**: a photosynthesis promoter and a magnesium product are sprayed [PDF1.p040.q04].
- **CO2 application**: CO2 application promotes growth and raises the yield; it is applied mainly in overwintering
  cultivation, when ventilation is short in the cold season; the amounts of irrigation and of topdressing are raised together
  with it [PDF1.p024.q01].
- **CO2 concentration**: growth is good when CO2 is applied at 900 to 1,200 ppm in the morning [PDF1.p011.q03]. It is applied
  at a concentration of 1000 ppm on clear days and of 500 ppm on cloudy days [PDF1.p024.q02].
- **Nutrient solution tank**: the water temperature of the nutrient solution tank is raised and the solution is stirred
  [PDF1.p041.q03].

## Limits

- The conditions of uptake in the root zone (low soil temperature, excess moisture) and the background of CO2 application are
  added by extending `grounded_in` with further units of knowledge.
- The statements from PDF2 are summaries by page of the text of the source, the publication of the National Institute of
  Horticultural and Herbal Science on the diagnosis of the causes of physiological disorders of the strawberry and on
  corrective fertilization. They carry a page and no ground id, they are cited by the page markers of the stored text under
  `reference/text/`, and the pages of dense tables are excluded from citation.
- The statement that growth stops at 30 °C or above and the statement on the overwintering period (PDF1 p41) carry a page and
  no ground id.
- The summary of PDF2 p11 and p12 lists phosphorus among the elements whose availability falls as the pH rises, under the
  heading of trace elements; it is rendered as written.
- The general section of the reinforcement from PDF2 on the management of the EC and of the root zone (the drainage rate, the
  pH of the substrate, the alkalinity of the irrigation water, the absence of a threshold in dS/m and table 4-1) is not held
  by this unit, except for the definition of the soluble salt concentration [PDF2.p018.q01]; it stands in
  [`calcium-deficiency.md`](calcium-deficiency.md) and [`root-development-failure.md`](root-development-failure.md).
- The low temperature of plant fatigue has no quantitative source [PDF1.p040.q01]; its term has the shape `word` and is not evaluated.
- The terms `air-temp.low` and `air-temp.high` render the limits of 5 °C and 30 °C [PDF1.p002.q03] [PDF1.p011.q11]; the source names
  no phase for them.
- No source gives a number for a stagnant gain of the plant height, so `FT_DH` gives no row.
- The optimum of 18 to 20 °C for the underground part [PDF1.p017.q03] is a criterion of proper growth. The source does not state that
  the disorder is absent inside it, so it gives no row.
- The light, the supply of nutrients, the roots and the appearance of the plant have no quantitative source here and stay with
  observation.
- The registry of features holds no item for the way of cultivation and of fertilization; the findings on them stand under
  `OBS_NONNUTRIENT`, the item that asks for an unusual treatment and for the growing environment.
