---
id: SUB_EC_METHODS_AND_CONVERSION
type: knowledge
title: "Electrical conductivity of soil: extraction methods, units and conversion"
status: draft
domain: substrate
sources: [W490, W493, W494, W496, W498, W500, W501, W503, W509]
confidence: moderate
applies_to:
  system: [all]
  practice: [undetermined]
  cropping_type: [all]
  stage: [all]
  cultivar: [undetermined]
  region: [kr, us, jp, all]
relations:
  related_to: [SUB_EC, SUB_MEASURE, SUB_SALT_TOLERANCE, SUB_SOIL_STANDARDS_AND_FERTILIZER_RECOMMENDATION, CROP_SALT_ACCUMULATION]
---
# Electrical conductivity of soil: extraction methods, units and conversion

## Summary

An EC value has a meaning only with its method: the saturated paste, the 1:2.5 suspension of Japan and the 1:5 suspension of Korea dilute the same soil by different amounts. Korean studies recommend a factor of 6.44 for clay to 12.29 for sandy soil from the 1:5 extract to the saturated paste [W501.q01]. A Korean test report states the 1:5 value already multiplied by 5 [W493.q02], and values multiplied in this way remain far below the paste value [W503.q01].

## Units

1. 1 dS/m = 1 mmho/cm = 1 mS/cm [W500.q04].
2. The equality of 1 dS/m and 1 mmho/cm stands in the salt tolerance list of the Food and Agriculture Organization as well [W490.q02].

## Methods

| method | where it is used | statement | ground |
|---|---|---|---|
| saturated paste extract, ECe | salt tolerance of crops; Oregon and Washington | the traditional measurement of soil salinity; the critical level of 2 dS/m of the guide rests on it | [W490.q02] [W500.q04] |
| 1:2.5, soil to water by weight | Aichi, Japan | the EC and the pH of the diagnosis standard rest on it | [W498.q03] |
| 1:5, soil to water | Korea | the EC and the pH of the survey of 435 strawberry greenhouses rest on it | [W496.q05] |
| pour-through leachate | container media | about 50 mL of leachate after one hour of drainage | [W509.q01] [W509.q02] |
| probe in the soil | field check | often reads much higher than the paste extract, since the salts stand in less water | [W494.q03] |

At field capacity the salt concentration of the soil water is taken as twice that of the saturated paste extract [W490.q05].

## From the 1:5 extract to the saturated paste in Korean soils

The dilution factor is ECe divided by EC1:5.

| texture | factor | ground |
|---|---|---|
| sand | 12.29 | [W501.q03] |
| sandy loam | 11.03 | [W501.q03] |
| silt loam | 9.08 | [W501.q03] |
| loam | 9.30 | [W501.q03] |
| silty clay loam | 8.46 | [W501.q03] |
| clay loam | 7.36 | [W501.q03] |
| clay | 6.44 | [W501.q03] |

1. The factor falls as the cation exchange capacity of the soil rises [W501.q02]; the equation is DF = 14.752 - 0.481 × CEC, with CEC in cmol/kg [W501.q04].
2. Soils of plastic houses hold more organic matter; by calculation from the equation their factor is lower by 0.89 than that of normal soils [W501.q05].
3. In 24 greenhouse soils of cut roses, loam and silt loam, the EC of the 1:1, 1:2 and 1:5 extract multiplied by 1, 2 and 5 was markedly lower than ECe [W503.q01] [W503.q04]. The mean ECe was 6.36 dS/m in loam and 8.09 in silt loam [W503.q02].
4. For these soils the factor y follows the volume ratio x of water as y = 1.55x + 0.5 in loam and y = 1.21x + 0.48 in silt loam [W503.q03]. By arithmetic this gives 8.25 and 6.53 for 1:5.

## The factor of 5 in Korean soil values

1. A paper of 2001 states that the 1:5 value has been multiplied by 5 in Korea to predict that of the saturated paste [W501.q06].
2. A report of the Gyeonggi-do Agricultural Research and Extension Services measured pH and EC in the 1:5 suspension and multiplied the reading of the EC by the dilution of 5 [W493.q02]; it followed the analysis method of the National Institute of Agricultural Sciences [W493.q01].
3. The survey of 435 strawberry greenhouses follows the analysis method of the national institute of 2000 [W496.q08], names the ratio of 1:5 [W496.q05] and does not name a multiplication. Whether its mean of 2.28 dS/m and the optimum below 1.2 dS/m [W496.q02] [W496.q03] hold the factor of 5 is undetermined.
4. A Korean soil value is therefore compared with the threshold of 1.0 dS/m in the paste extract only after its method and its factor are known.

## Limits

- **Spread of the factor**: within one texture class the factor varies widely, in loam from 1.96 to 12.2 [W501.q07], so a converted value is an estimate.
- **Soils**: the factors come from Korean soils in general and from cut roses; none was measured in strawberry soil.
- **Dependence**: W501 evaluates the data of W503, with slopes of 8.87 for loam and 5.87 for silt loam [W501.q08]. The two are no independent confirmations.
- **Factor of 5**: W493 documents the multiplication for its own values. The manual of the analysis method itself was not reached.
- **Substrates**: no conversion for peat, coir or perlite was found beside the interpretation table of `SUB_EC`.
