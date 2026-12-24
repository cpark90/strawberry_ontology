---
id: ENV_FAC_VENTILATION
type: knowledge
title: "Ventilation"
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
# Ventilation

## Summary

Ventilation lets in fresh air and keeps the optimum temperature [PDF1.p022.q04], and the ventilation fans are run so that the
temperature inside is uniform [PDF1.p014.q08]. When excess ventilation produces an extremely dry state, fruit set worsens
[PDF1.p022.q05], and excessive side or roof ventilation lowers the soil temperature [PDF1.p015.q04].

## Criteria

- **Purpose**: fresh air is let in and the temperature is managed at the optimum [PDF1.p022.q04].
- **Uniform temperature**: the ventilation fans are run so that the temperature inside is uniform [PDF1.p014.q08].
- **Middle growth period**: the internal ventilation fans are run actively [PDF1.p015.q03].

## Constraints and disorders

- **Excess ventilation**: when excess ventilation produces an extremely dry state, fruit set worsens [PDF1.p022.q05].
- **Early growth period**: excessive side or roof ventilation lowers the soil temperature [PDF1.p015.q04].
- **Late growth period**: care is taken that ventilation does not lower the soil temperature too far [PDF1.p022.q06].

## Management

- **Automatic openers**: an automatic control device is fitted to the vent openers to manage ventilation [PDF1.p014.q09].
- **Afternoon**: from the afternoon the amount of ventilation is adjusted while the soil temperature is managed
  [PDF1.p014.q10].
- **Humidity**: the internal air circulation fans are run to lower the humidity [PDF1.p007.q01].
- **Condensation**: the ventilation fans are run to move the air and remove the water droplets [PDF1.p021.q06].
- **Early harvest period**: with adequate ventilation the leaves have to move for photosynthesis to improve
  [PDF1.p013.q02].

## Related features

- **Feature**: `FT_CIRC_FAN` (circulation fan in %).
- **Role**: the fan takes part in the control of humidity (lowering `FT_RH`, removing condensation), in making the temperature
  uniform (`FT_DAYTEMP`) and in making the CO2 uniform (`FT_CO2`).
- **Conflict**: ventilation conflicts with insulation and with CO2.

## Limits

none
