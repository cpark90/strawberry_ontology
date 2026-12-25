---
id: CTL_SYSTEM_ROOT_ZONE_SENSORS
type: knowledge
title: "Sensors of the root zone and the drain: moisture, EC, pH and drainage volume"
status: draft
domain: control
sources: [W532, W524, W520, W529, W523]
confidence: moderate
applies_to:
  system: [soil-greenhouse, elevated-hydroponic]
  practice: [all]
  cropping_type: [all]
  stage: [all]
  cultivar: [all]
  region: [kr, us]
relations:
  related_to: [CROP_HYDROPONIC_IRRIGATION_CONTROL_BY_RADIATION_AND_MOISTURE, CTL_SYSTEM_SENSOR_ACCURACY_AND_CALIBRATION, CTL_SYSTEM_DATA_LOGGING_AND_QUALITY]
---
# Sensors of the root zone and the drain: moisture, EC, pH and drainage volume

## Summary

For hydroponic strawberry the Rural Development Administration calls the measurement of the supply and of the drain essential; in
the Korean survey of 2025 fewer growers measure the EC of the drain than that of the supply. A moisture sensor can also start the
irrigation: a trial in the United States averaged four sensors and held a threshold. The value of such a sensor is specific to the
substrate.

## What is measured

- A farm with hydroponic strawberry or tomato needs data on the solution supplied and on the drain that the crop leaves.
  [W524.q03]
- In the Korean survey of 2025, 36.1 percent of 1,309 farms of protected crops have an EC sensor of the supply [W523.q12],
  29.9 percent a sensor of the soil moisture [W523.q13] and 19.7 percent an EC sensor of the drain [W523.q14].

## Placement

| case | placement | ground |
|---|---|---|
| vegetables in soil | about 10 cm deep and 20 cm from the dripper | [W524.q06] |
| strawberry in troughs, trial | one sensor in the middle of each trough | [W532.q01] |
| EC sensor of the nutrient unit | shielded against magnetic fields, with a temperature sensor beside it for the correction | [W520.q25] |
| pH sensor of the nutrient unit | away from vibration | [W520.q25] |

## Accuracy

- A sensor of the water content can be accurate within 1 to 5 percent, and only after a calibration to the soil it stands in.
  [W529.q07]
- The Korean standard for the nutrient unit asks for an accuracy of pH within 0.5 and of EC within 0.1 dS/m. [W520.q24]

## Moisture sensor as the trigger: trial with strawberry

The trial grew `Florida Brilliance` and `Florida Beauty` in a mixture of super coarse perlite and a bark medium. [W532.q05]

- The logger read the moisture of every trough each 15 minutes. [W532.q03]
- The mean of four sensors decided on the irrigation. [W532.q02]
- Below the threshold the pump ran for three minutes. [W532.q04]
- The thresholds 0.225 and 0.15 m³ per m³ and the control by leaching fraction performed best in yield and use of resources
  together. [W532.q06]
- In `Florida Brilliance` the thresholds 0.36, 0.225 and 0.15 and the leaching fraction gave a total yield at least 291 percent
  above the timer. [W532.q07] The marketable yield did not differ between the treatments. [W532.q08]
- In `Florida Beauty` the threshold 0.225 gave a total yield 227 percent above the timer. [W532.q13]
- The timer ran three minutes every three hours. [W532.q09] It held the substrate at a constant and high moisture [W532.q10] and
  applied 1,203 L [W532.q12] against 1,065 L by leaching fraction [W532.q11].

## Limits

- The thresholds hold for perlite with bark. They are not shown for another substrate; the unit on
  irrigation control holds a Korean trial with coir.
- The large gain stands against one setting of the timer. The timer applied more solution than the leaching fraction, so the lower
  yield does not follow from a smaller volume; the parts read name no cause.
- The placement at 10 cm depth is stated for vegetables in soil and not for strawberry.
- No source read states how many moisture sensors a commercial strawberry house needs.
