---
id: ENV_TEMP_SOIL
type: knowledge
title: "Soil temperature"
status: draft
domain: environment
sources: [PDF1, PDF2]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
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

## Limits

- Table 3-1 of PDF2 holds data on tomato, not on the strawberry; whether the values apply directly to the strawberry is
  unverified.
- The Korean file cited the statements of PDF2 as `PDF2 p9` with no ground id. In `reference/text/pdf2_clean.txt` they stand
  under the page markers 18 and 19, and page 9 holds another subject; the page references here follow the page markers, and
  the one statement that a ground record holds word for word carries its ground id [PDF2.p018.q03]. The pages are not compared
  with the PDF file itself.
- The source gives the nutrient amounts of Table 3-1 in mg without a reference quantity (per plant or per period) in the quoted
  sentence.
