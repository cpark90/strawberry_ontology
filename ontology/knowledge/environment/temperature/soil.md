---
id: ENV_TEMP_SOIL
type: knowledge
title: "Soil temperature"
status: draft
domain: environment
sources: [PDF1, PDF2, W320, W506, W535, W625, W505, W837, W948]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, us, jp]
relations:
  related_to: [ENV_CONTROL_CROWN_AND_ROOT_ZONE_COOLING, ENV_TARGETS_CROWN_TEMPERATURE, SUB_ROOT_TEMPERATURE]
---
# Soil temperature

## Summary

This unit holds the statements on the soil temperature, the temperature of the root zone. A soil temperature of about 18 °C
by day is good for nutrient uptake, and it is 10 °C or above at night [PDF1.p001.q08]; the optimum for the growth of the
underground part is 18 to 20 °C [PDF1.p017.q06]. Growth abnormalities arise at the low limit of 12 to 13 °C
[PDF1.p017.q01] and growth disorders at the high limit of 30 °C [PDF1.p017.q07]. Nutrient uptake rises with the soil
temperature in a table of PDF2 that holds data on tomato (PDF2 p19).

## Criteria

- **Day and night**: by day a soil temperature of about 18 °C is good for nutrient uptake, and at night it is 10 °C or above
  [PDF1.p001.q08].
- **Underground part**: the optimum temperature for the growth of the underground part has a standard of 18 to 20 °C
  [PDF1.p017.q06].
- **Early growth period**: the daytime temperature is managed at 23 to 26 °C and the soil temperature is 18 °C
  [PDF1.p015.q07].
- **Compared with other crops**: growth is good when the soil temperature is kept slightly lower than for other crops
  [PDF1.p002.q08].
- **Roots and second flower cluster**: a slightly low temperature inside the facility and a slightly low soil temperature
  favor root development and the differentiation of the second flower cluster [PDF1.p014.q19].

## Constraints and disorders

- **Low limit**: at the low limit of soil temperature, 12 to 13 °C, growth abnormalities arise [PDF1.p017.q01].
- **High limit**: at the high limit of soil temperature, 30 °C, growth disorders arise [PDF1.p017.q07].
- **Root damage**: once the roots are damaged, recovery is difficult [PDF1.p017.q08].
- **High soil temperature at transplanting**: at a high soil temperature the emergence of new roots declines, and the roots
  that have emerged turn brown [PDF1.p016.q06].
- **High-temperature disorder**: the roots turn brown and few new roots emerge [PDF1.p017.q09]. In soil culture, a high soil
  temperature increases gas injury [PDF1.p017.q10].
- **Wilt**: the occurrence of wilt declines as the soil temperature falls to 16 °C or below [PDF1.p051.q02].
- **Nutrient uptake by soil temperature (Table 3-1, tomato)**: at a soil temperature of 10 °C, 26.3 mg of nitrate nitrogen,
  2.7 mg of phosphate and 42.9 mg of potash are taken up; when the soil temperature is raised to 15 °C and 25 °C, the uptake
  increases up to 1 to 3 times (PDF2 p19).
- **Nutrients most affected by low temperature**: when the cultivation temperature is kept low, the nutrients whose uptake
  falls most markedly are phosphate and potassium, and the uptake of nitrate nitrogen falls too [PDF2.p018.q03].
- **Nutrients least affected by low temperature**: the uptake of ammonium nitrogen does not change much when the cultivation
  temperature falls, and calcium and magnesium are affected relatively little by the temperature (PDF2 p18).

## Management

- **Lowering the soil temperature of the transplanting field**: a 35% shade screen is put on, and a rooting agent and a
  calcium agent are applied as a foliar spray [PDF1.p016.q05].
- **Shade screen**: covering with a shade screen prevents high temperature thoroughly [PDF1.p017.q11].
- **Measurement**: a soil thermometer is stuck into the ridge and checked at any time [PDF1.p017.q12].
- **Hot-water circulation**: hot water is circulated on the ridge and in the ground to raise the soil temperature
  [PDF1.p010.q03]. The soil temperature is made uniform, so growth is even [PDF1.p010.q12].
- **Covering and soil temperature**: when only the air temperature rises and the soil temperature does not, the effect of the
  covering is small (PDF2 p18). For the crop to take up nutrients in balance, keeping the soil temperature adequate matters
  above all (PDF2 p18).

## Related features

- **Feature**: `FT_RT` (substrate temperature in °C).
- **Link to nutrient uptake**: the link between soil temperature and nutrient uptake concerns `FT_REC` (substrate EC) and
  `FT_NUTRIENT`.
- **Heating**: `FT_FCU_PUMP` (heating in the ground).

## Second sources

- **Optimum**: in an aeroponic trial with the cultivar Akihime the first roots grew best at 18 °C, and at 8 °C the roots
  grew slowest with the fewest and shortest side roots [W506.q02]. This agrees with the 18 to 20 °C of the first source
  [PDF1.p017.q06].
- **Cold root zone**: a lower temperature of the root zone lowered the fresh weight of root and shoot and the leaf area
  [W506.q03]. Between 8 and 13 °C the shoot did not differ [W506.q04], which places the harm at and below the low limit of
  12 to 13 °C [PDF1.p017.q01].
- **Fruit in a cold root zone**: in deep flow culture of Tochiotome a root zone of 10 °C gave more root biomass than 20 °C [W505.q02] and more
  biomass of flower clusters and fruit [W505.q03], and the fruit ripened much later [W505.q04]. This does not agree with the low limit of 12 to
  13 °C [PDF1.p017.q01].
- **Heated substrate**: Tochigi Prefecture, Japan, names 16 to 18 °C where the substrate can be heated [W837.q03].
- **Before transplanting**: in summer-autumn culture of Aomori the ridge is warmed to a soil temperature of 15 °C, with 12 °C
  as the minimum, by closing the house for five days or more of clear weather before planting [W948.q14]; from transplanting
  to the start of flowering the soil is held at 18 to 23 °C [W948.q02].
- **Summer**: groundwater of 20 °C through the root zone of an elevated bed in Korea [W625.q05] lowered its daily mean from
  26.9 to 24.9 °C [W625.q01]. The number of fruits of Seolhyang rose from 7.7 to 12.5 per plant [W625.q02] and the sugar by
  0.2 to 0.3 °Brix [W625.q03].
- **Limit of groundwater**: groundwater alone did not reach the 17 to 20 °C suited to the crop [W625.q06].
- **Elevated beds**: the root zone of soilless culture swings more over the day than soil in the same house [W320.q07], so
  the values of the soil apply with more frequent checks.
- **By the function it serves**: the guide of Ibaraki, Japan, separates the soil temperature at 15 cm of depth for the uptake
  of water, 9 °C or more with an optimum of 18 to 21 °C and a limit below 25 °C, from the uptake of fertilizer, 12 °C or more
  with the same optimum and the same limit [W535.q51]. The manual of Aomori states the same two functions with 9 to 12 °C and
  12 to 15 °C as the lowest limits and 18 to 21 °C as the optimum [W948.q16]; the same manual gives the growth of the root a
  lowest limit of 13 to 15 °C with an optimum of 18 to 23 °C, and states that row for the temperature of the air and not of
  the soil [W948.q15]. Both guides carry the optimum of the soil one degree higher than the 18 to 20 °C of the first source
  [PDF1.p017.q06] and set the upper limit at 25 °C, far below the 30 °C of the first source [PDF1.p017.q07].

## Limits

- The harm of a cold root zone is open: growth abnormalities at 12 to 13 °C [PDF1.p017.q01] stand against more biomass of fruit at 10 °C
  [W505.q03]. The second is a solution culture, and it paid with later ripening [W505.q04].
- Table 3-1 of PDF2 holds data on tomato, not on the strawberry; whether the values apply directly to the strawberry is
  unverified.
- The Korean file cited the statements of PDF2 as `PDF2 p9` with no ground id. In `reference/text/pdf2_clean.txt` they stand
  under the page markers 18 and 19, and page 9 holds another subject; the page references here follow the page markers, and
  the one statement that a ground record holds word for word carries its ground id [PDF2.p018.q03]. The pages are not compared
  with the PDF file itself.
- The source gives the nutrient amounts of Table 3-1 in mg without a reference quantity (per plant or per period) in the quoted
  sentence.
- The trial W625 cooled a root zone that stayed at 24.9 °C; its gain in number of fruits is stated by the abstract, and the
  table of the article does not mark it as significant.
