---
id: ENV_TEMP_LIMIT
type: knowledge
title: "Temperature limit"
status: draft
domain: environment
sources: [PDF1, W109, W172, W481, W625, W626, W627, W631, W323, W836, W850]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, jp, au, ca]
relations:
  related_to: [PHY_COLD_INJURY, ENV_TEMP_NIGHT, ENV_TEMP_DAY, CROP_WATER_CURTAIN_HEATING, CROP_OPEN_FIELD_COLD_PROTECTION, ENV_CONTROL_HEATING_FAILURE_AND_COLD_EVENT]
---
# Temperature limit

## Summary

This unit defines the limit temperatures of growth arrest and of chilling and freezing injury; it holds no optimum. Growth
stops at a high temperature of 30 °C or above and at 5 °C or below [PDF1.p002.q03]. At 0 °C the pollen suffers freezing injury
and loses its ability to fertilize [PDF1.p016.q01]. When the minimum temperature falls to 5 °C or below, the auxiliary heater
is run [PDF1.p014.q16].

## Constraints and disorders

- **Growth arrest**: growth stops at a high temperature of 30 °C or above and at 5 °C or below [PDF1.p002.q03].
- **Suppression and stop**: growth is suppressed at a low temperature of 5 °C or below, and growth stops at a high temperature
  of 30 °C or above [PDF1.p011.q11].
- **Minimum limit**: when the minimum limit temperature is 5 °C or below, growth abnormalities arise [PDF1.p014.q15].
- **Chilling from 5 °C downward**: from 5 °C downward the soil temperature and the air temperature fall too far, the places
  where cold wind enters suffer chilling injury, and the vigor of the pollen declines so that the fertilization rate falls;
  auxiliary heating is therefore given [PDF1.p016.q11].
- **Freezing at 0 °C**: at 0 °C the pollen suffers freezing injury and loses its ability to fertilize [PDF1.p016.q01].
- **Winter night**: the minimum limit temperature at night in winter is 5 °C, and the management follows a standard of 8 to
  10 °C [PDF1.p008.q01].
- **Seolhyang**: once the cultivar Seolhyang has suffered chilling injury, its vigor recovers late [PDF1.p009.q01].

## Management

- **Auxiliary heater**: when the minimum temperature is 5 °C or below, the auxiliary heater is run [PDF1.p014.q16].
- **Auxiliary heating with candles**: large candles are set out in rows to hold the minimum temperature [PDF1.p010.q10].
- **Auxiliary heating with lamps**: small alcohol lamps are used as well to prevent freezing injury [PDF1.p010.q11].

## Related features

- **Features**: `FT_DAYTEMP` (high limit of 30 °C), `FT_NIGHTTEMP` (low limit of 5 °C, freezing injury at 0 °C) and `FT_RT`.
- **Condition observed with this unit**: low nighttime temperature read on `FT_NIGHTTEMP`.

## Second sources

### Low temperature

| limit | value | ground |
|---|---|---|
| lowest limit, first source | 5 °C | [PDF1.p008.q01] |
| lowest limit, national table for winter | 3 °C | [W626.q01] |
| lowest limit before flower buds form, second page of the agency | 3 to 5 °C | [W172.q06] |
| lowest limit at flowering, the same page | 10 °C | [W172.q07] |
| chilling of protected fruit vegetables, Jeju | 4 °C or below | [W627.q02] |
| lowest temperature to hold for strawberry, Jeju | 4 °C | [W627.q03] |
| freezing injury, first source, on pollen | 0 °C | [PDF1.p016.q01] |
| freezing temperature, page of the agency | 0 °C | [W172.q08] |
| freezing temperature, national table for winter | -5 °C | [W626.q01] |
| freezing temperature, Jeju | -5 °C | [W627.q01] |

- **Reading of the values**: the lowest limits of 3 to 5 °C agree within 2 °C. The limit of 10 °C at flowering [W172.q07]
  stands alone; the first source sets the loss of pollen vigor from 5 °C downward [PDF1.p016.q11].
- **Sudden fall**: when the temperature of the house falls quickly, the growing point stops or growth turns poor [W626.q02].
- **Measures**: the grower knows the lowest temperature of the crop and holds it by covers, thermal curtains and heating
  [W626.q04]; solid fuel stands ready for a failure of the heater or of the power [W626.q03]. This agrees with the auxiliary
  heating by candles and lamps [PDF1.p010.q10].
- **Heating and disease**: heating goes with ventilation, so that the humidity falls and gray mold is prevented [W627.q03].

- **By organ**: stems, leaves and swollen fruit take almost no damage at 0 °C, and young fruit and pistils are easily damaged at 0 °C or below
  [W836.q01]. This places the 0 °C of the first source [PDF1.p016.q01] at the flower.
- **By time**: a Canadian page binds its values to 30 minutes and an expected loss of 90%: -5 °C for the tight bud, -1 °C in full bloom and -2.2 °C for
  immature fruit [W850.q01]. The unit ENV_CONTROL_HEATING_FAILURE_AND_COLD_EVENT holds the event and the steps after it.

### High temperature

- **Growth**: a Korean article cites a daily mean of 17 to 20 °C as suited, a delay from 25 °C and a stop from 30 °C
  [W625.q04]. The stop at 30 °C agrees with the first source [PDF1.p002.q03]. A review finds less leaf growth above 30 °C,
  not a stop [W631.q02].
- **Pollen**: at 30 °C by day and 25 °C at night the pollen of the cultivar Toyonoka lost much of its viability and that of
  Nyoho little [W481.q02]. The best temperature for the germination of the pollen is 30 °C in Seolhyang and 25 °C in
  Maehyang [W109.q05]. The harm of heat depends on the cultivar and on the length of the exposure.

## Limits

- The unit holds no optimum or criterion of management; it defines limits only.
- The freezing temperature differs between two pages of the same agency: 0 °C [W172.q08] and -5 °C [W626.q01]. Neither names
  the organ or the duration, which the sources W836 and W850 do; the value for pollen is 0 °C [PDF1.p016.q01].
- The lowest limit differs between 3 °C [W626.q01], 4 °C [W627.q03] and 5 °C [PDF1.p008.q01]; the three stand side by side.
- The lowest limit of 10 °C at flowering [W172.q07] and the night target of 5 to 8 °C at flowering [W323.q01] come from the same agency and do
  not agree; the second is the one that names forcing culture.
