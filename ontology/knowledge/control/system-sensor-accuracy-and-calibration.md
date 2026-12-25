---
id: CTL_SYSTEM_SENSOR_ACCURACY_AND_CALIBRATION
type: knowledge
title: "Climate sensors: accuracy in practice, drift, calibration and the cost of an error"
status: draft
domain: control
sources: [W522, W527, W528, W529, W521, W531, W520]
confidence: moderate
applies_to:
  system: [soil-greenhouse, elevated-hydroponic]
  practice: [all]
  cropping_type: [all]
  stage: [all]
  cultivar: [all]
  region: [nl, us, kr]
relations:
  related_to: [CTL_SYSTEM_SENSOR_PLACEMENT_AND_NUMBER, CTL_SYSTEM_ROOT_ZONE_SENSORS, CTL_SYSTEM_DATA_LOGGING_AND_QUALITY, CTL_SYSTEM_ALARMS_STANDBY_POWER_AND_MAINTENANCE]
---
# Climate sensors: accuracy in practice, drift, calibration and the cost of an error

## Summary

The sensors of commercial greenhouses are less accurate than the control assumes: on four Dutch farms none of the sensors of
radiation met its stated accuracy, and the carbon dioxide spread by more than 100 ppm. A simulation of a tomato house puts the extra energy at
about 5 percent before a maintenance service and at 1.2 to 1.3 percent after it. The unit gives the checks that a grower can
carry out: a humidity check over saturated salt, a thermometer beside the sensor and the exchange of the light sensor.

## Accuracy found on farms

Four growers in the Netherlands, October 2004, against calibrated references. [W522.q01] Each cell gives the mean error and
the standard deviation over all four farms.

| sensor | before maintenance | after maintenance | achievable standard deviation | ground |
|---|---|---|---|---|
| relative humidity (percent) | 2.0; 3.5 | -0.1; 2.4 | 3 | [W522.q06] [W522.q08] |
| carbon dioxide (ppm) | 51; 132 | 19; 116 | 30 | [W522.q07] [W522.q09] |

- None of the sensors of global radiation of the growers reached the achievable accuracy. [W522.q10]
- On one farm the service made the radiation sensor worse by more than a factor of 3, so a service is checked too.
  [W522.q11]
- A Korean study that a paper on a strawberry house cites found a standard deviation of about 166 ppm in the values of a
  low-cost carbon dioxide sensor within a minute, three times its error range; without a digital filter the value is hard to
  use. [W521.q10]

## What an error costs

- The errors of radiation and humidity raise the energy use of a simulated tomato house by 4.9 to 5.2 percent.
  [W522.q12]
- After maintenance the extra use falls to 1.2 to 1.3 percent. [W522.q13]
- For a greenhouse of 2 ha the paper calculates a loss of 6,000 euros a year through inaccurate sensors [W522.q14] against
  about 500 euros for a service [W522.q15], at the prices of 2007.
- The sensors of global radiation and relative humidity cause most of the extra energy use. [W522.q16]

## Checks and intervals

| sensor | check | interval | ground |
|---|---|---|---|
| light | recalibrate; keep it level and clean | every two years | [W529.q01] [W529.q02] |
| humidistat of a cooling system | compare with a psychrometer | at least weekly | [W528.q14] |
| electronic humidity meter | compare with a standard; it often drifts out of calibration | on a regular basis | [W528.q13] |
| thermostat | compare with a thermometer | with the yearly inspection before the heating season | [W531.q08] [W531.q01] |
| radiation, where no on-site calibration exists | exchange for a reconditioned sensor | at every service | [W522.q17] |

A light sensor that reads in lumen, foot-candle or lux measures what the human eye perceives and is not used for plants.
[W529.q03]

## Humidity check over saturated salt

1. Put the salt in a dish inside a sealed container and add at most 0.25 g of water per 1 g of salt, so that the salt does not
   dissolve whole. [W527.q04]
2. Put the sensor beside it and wait 24 hours. [W527.q03]
3. Compare the reading with the value of the salt. Table salt (sodium chloride) gives 75.6 percent at 15 °C, 75.5 at 20 °C, 75.3 at
   25 °C and 75.1 at 30 °C [W527.q01]; magnesium chloride gives 33.3, 33.1, 32.8 and 32.4 percent [W527.q02].
4. Correct the sensor by the difference. A correction by one point holds best near that point [W527.q08]; over a wide
   range two points are generally more accurate [W527.q09].

Of five low-cost sensors three met their rated accuracy without a correction. [W527.q05] One, rated at 1.5 percent [W527.q06], was wrong
by 5.6 to 7.3 percent [W527.q07].

## What the Korean standards add

- The Korean standard of sensor metadata holds status codes with which a sensor reports that it needs a replacement or a
  calibration. [W520.q21]
- For the nutrient unit the Korean standard asks for an accuracy of pH within 0.5 and EC within 0.1 dS/m. [W520.q24]

## Limits

- The farm measurements are from 2004, from crops other than strawberry, and the energy is simulated for tomato in the climate of
  the Netherlands. The size of the loss does not carry over to a Korean strawberry house; the order of the sensors is the use.
- The salt test was made at 25 °C and up to 75 percent; no source read here gives a check above that value.
- No source read states an interval of calibration for the carbon dioxide sensor.
