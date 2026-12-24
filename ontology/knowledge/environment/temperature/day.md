---
id: ENV_TEMP_DAY
type: knowledge
title: "Daytime temperature"
status: draft
domain: environment
sources: [PDF1]
confidence: low
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
---
# Daytime temperature

## Summary

The optimum temperature of management inside the facility is about 25 °C by day and about 10 °C at night, a difference of
10 °C [PDF1.p001.q05]. The optimum daytime temperature for growth is 23 to 26 °C, and disorders increase as the temperature
rises [PDF1.p016.q08]. At 30 °C or above the plant overgrows and ages faster [PDF1.p014.q14]. The house is ventilated so that
the daytime temperature does not exceed 28 °C [PDF1.p015.q08].

## Criteria

- **Optimum temperature of management**: inside the facility it is about 25 °C by day and about 10 °C at night (the
  temperature difference is 10 °C) [PDF1.p001.q05].
- **Optimum temperature for growth**: in the open field the strawberry prefers an air temperature of 17 to 20 °C
  [PDF1.p001.q06].
- **Course of the day**: 20 to 25 °C in the morning, 15 to 18 °C in the afternoon, 12 to 13 °C in the early evening, 6 to
  8 °C at night and a soil temperature of 13 °C are maintained, and about 8 to 10 °C is suitable at night [PDF1.p011.q08].
- **Optimum by day**: the optimum daytime temperature is 20 to 25 °C in the morning and 18 to 20 °C in the afternoon
  [PDF1.p014.q11].
- **Early evening**: the early evening, when nutrients move, is managed at 13 to 15 °C [PDF1.p014.q12].
- **Morning**: holding 23 °C in the morning, which suits photosynthesis, is the key to the cultivation technique
  [PDF1.p016.q07].
- **Optimum for daytime growth**: the optimum temperature for daytime growth is 23 to 26 °C, and disorders increase as the
  temperature rises [PDF1.p016.q08].
- **Cloudy days**: on cloudy days the temperature is managed 1 to 2 °C lower [PDF1.p016.q09].
- **Feel of the house**: the strawberry house has to feel slightly cool [PDF1.p014.q13].

## Constraints and disorders

- **High temperature of 30 °C or above**: at a high temperature of 30 °C or above the plant overgrows and ages faster
  [PDF1.p014.q14].
- **Late growth period**: the temperature rises sharply and overgrowth becomes severe [PDF1.p015.q15]. Under hot and dry
  conditions deformed fruit increases and quality declines [PDF1.p015.q16].
- **Rising temperature**: with an optimum of 23 to 26 °C for daytime growth, disorders increase as the temperature rises
  [PDF1.p016.q08].

## Management

- **Early growth period**: the house is ventilated so that the daytime temperature does not exceed 28 °C [PDF1.p015.q08].
- **Ventilation and soil temperature**: the house is ventilated adequately to prevent high temperature, without lowering the
  soil temperature [PDF1.p016.q10].
- **Early morning in the cold season**: in the cold season, warm-air heating in the early morning raises the initial
  temperature to 15 °C [PDF1.p016.q02].
- **March to May**: the daytime temperature is managed at 25 °C or below and the amount of ventilation is increased
  [PDF1.p043.q03]. In particular the stimulus of high temperature of 30 °C or above is avoided (PDF1 p43, p45, p46).

## Related features

- **Feature**: `FT_DAYTEMP` (daytime temperature in °C, 6 <= hour < 18).
- **Control**: the control of ventilation and of shading is linked to `FT_CIRC_FAN` and `FT_SHADE`.

## Limits

- The source wording of [PDF1.p011.q08] gives 6 to 8 °C for the night and, in the same sentence, about 8 to 10 °C as suitable
  at night; both values are kept as given.
- The daytime criteria differ between sections of the source (20 to 25 °C in the morning against 23 to 26 °C as the optimum
  for daytime growth); no unified criterion is chosen.
- The statement on the stimulus of high temperature of 30 °C or above has no ground id in the Korean file; it is cited by the
  pages the Korean file names (PDF1 p43, p45, p46).
