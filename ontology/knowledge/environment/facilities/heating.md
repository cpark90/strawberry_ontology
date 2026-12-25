---
id: ENV_FAC_HEATING
type: knowledge
title: "Heating"
status: draft
domain: environment
sources: [PDF1, W170, W172, W174, W191, W323, W329, W626]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  related_to: [ENV_CONTROL_HEATING_SET_POINTS_AND_CROWN_HEATING, ENV_HEATING_ENERGY_BY_SYSTEM, CROP_WATER_CURTAIN_HEATING, ENV_TEMP_NIGHT]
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

## Second sources

- **Systems**: a national manual names hot-water heating, hot-air heating and a recirculating water curtain against injury
  by severe cold [W170.q11]. This agrees with the hoses and the warm-air heater of the first source [PDF1.p008.q03]
  [PDF1.p008.q05].
- **Heating at the crown**: warm water of 20 to 23 °C in the tank held the crown at 13 to 15 °C [W329.q03]; with it the
  space was heated to 4 or 6 °C with no loss of growth or delay of harvest against 8 °C [W329.q06]. A second trial saved
  43.8% of the energy [W191.q09].
- **Pipe at the crown in the national guide**: water of 35 °C is stored and the surface of the pipe is held at 20 °C
  [W323.q07].
- **Economics in numbers**: over one winter a diesel heater took 543 L at 622,662 won and infrared lamps 5,685 kWh at
  235,284 won [W174.q11]. The first source names the economics without a number [PDF1.p014.q03].
- **Limit of the lamps**: at -10 °C outside or below, the house under infrared lamps cooled to below 5 °C [W174.q12].
- **Failure**: solid fuel stands ready for overheating of the heater and for a power cut [W626.q03].
- **Save before heating**: a good cover, closed gaps and more layers come with the heating to lower its cost [W172.q10].

## Limits

- The hose named by the source ([PDF1.p008.q03], [PDF1.p008.q04]) is a Korean trade term that reads literally as Excel hose; it
  is rendered as cross-linked polyethylene hose, and the material is unverified.
- The costs of W174 are those of one winter at the prices of its time in Korea.
