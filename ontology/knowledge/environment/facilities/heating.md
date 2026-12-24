---
id: ENV_FAC_HEATING
type: knowledge
title: "Heating"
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
# Heating

## Summary

Heating is given above ground through cross-linked polyethylene hoses on or beside the ridge [PDF1.p008.q03], in the ground
of elevated beds through the same hoses [PDF1.p008.q04], and by warm-air heaters that distribute the heat among the houses
[PDF1.p008.q05]. The warm-air heater lowers the humidity at night and so can reduce the occurrence of diseases
[PDF1.p010.q04]. The temperature setting of the heater takes the economics into account [PDF1.p014.q03].

## Criteria

- **Heating above ground**: cross-linked polyethylene hoses are hung on or beside the ridge for heating above ground
  [PDF1.p008.q03].
- **Heating in the ground**: in elevated-bed cultivation, cross-linked polyethylene hoses heat the ground [PDF1.p008.q04].
- **Warm-air heater**: the warm-air heater distributes the heat among the houses to set the temperature [PDF1.p008.q05].
- **Variable temperature at night**: the warm-air heater runs automatically with a variable temperature by time period of the
  night [PDF1.p010.q01]. The temperature is raised slightly in the early evening and in the early morning [PDF1.p010.q02].
- **Hot-water circulation**: hot water is circulated on the ridge and in the ground to raise the soil temperature
  [PDF1.p010.q03].

## Constraints and disorders

- **Economics**: the temperature of the heater is set with the economics in view [PDF1.p014.q03].
- **Gas injury (overwintering period)**: gas injury from hot-air blowers and warm-air heaters is prevented [PDF1.p041.q05].

## Management

- **Humidity at night**: the warm-air heater lowers the humidity at night, which can reduce the occurrence of diseases
  [PDF1.p010.q04].
- **Early morning in the cold season**: in the cold season, warm-air heating in the early morning raises the initial
  temperature to 15 °C [PDF1.p016.q02].
- **Auxiliary heating on elevated beds**: on elevated beds, small hot-air blowers heat in the period of severe cold
  [PDF1.p010.q05].
- **Auxiliary heating with lamps**: LED lamps give auxiliary heating during a cold wave [PDF1.p010.q06].

## Related features

- **Features**: `FT_FCU_FAN` (warm air or fan coil unit, in %) and `FT_FCU_PUMP` (hot-water circulation, heating in the
  ground).
- **Target**: `FT_NIGHTTEMP` and `FT_RT` are maintained.
- **Side effect**: `FT_RH` falls.

## Limits

- The hose named by the source ([PDF1.p008.q03], [PDF1.p008.q04]) is a Korean trade term that reads literally as Excel hose; it
  is rendered as cross-linked polyethylene hose, and the material is unverified.
