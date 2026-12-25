---
id: CTL_MODEL_CROP_TRANSPIRATION_STANGHELLINI_AND_PENMAN_MONTEITH
type: knowledge
title: "Transpiration models for irrigation and cooling: Stanghellini, Penman-Monteith and Takakura"
status: draft
domain: control
sources: [W560]
confidence: low
indirect: crop
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us]
relations:
  related_to: [CROP_HYDROPONIC_IRRIGATION_CONTROL_BY_RADIATION_AND_MOISTURE, CROP_HYDROPONIC_IRRIGATION_VOLUME_AND_DRAINAGE, ENV_WATER, CTL_MODEL_GREENHOUSE_CLIMATE_VANTHOOR_AND_GREENLIGHT, ENV_TARGETS_HUMIDITY_AND_VAPOUR_PRESSURE_DEFICIT]
---
# Transpiration models for irrigation and cooling: Stanghellini, Penman-Monteith and Takakura

## Summary

A transpiration model computes the water loss of a crop from radiation, vapour pressure deficit and resistances, and serves
irrigation scheduling and climate control [W560.q14]. Three models were compared on sweet pepper and tomato in a greenhouse in
Arizona: Stanghellini had the smallest deviations, and the differences between the three were not significant [W560.q04] [W560.q06].
The parameters are bound to the crop and the house [W560.q08], and the source holds none for strawberry.

## Equations

| model | equation | ground |
|---|---|---|
| Stanghellini | `λE = (δ·Rn + 2·LAI·ρ·Cp·VPD/re) / (γ·(1 + δ/γ + ri/re))` | [W560.q01] |
| Penman-Monteith | `λE = (δ·Rn + ρ·Cp·VPD/re) / (δ + γ·(1 + ri/re))` | [W560.q02] |
| Takakura | `λE = Rn − h·(T − Tw)` | [W560.q16] |
| net radiation from the radiation Is above the canopy | `Rn = 0.86·(1 − exp(−0.7·LAI))·Is` | [W560.q03] |

λE is the transpiration as a flux in W/m2, δ the slope of the saturation curve, γ the psychrometric constant, ρ and Cp the
density and the heat capacity of air, VPD the vapour pressure deficit, LAI the leaf area index, ri and re the resistance of the crop
and of the air layer, h the coefficient of heat transfer, T the temperature of the air and Tw that of the canopy surface.

## What the comparison found

1. Penman-Monteith overestimated the transpiration in every case [W560.q07]. It was made for the open field, that of
   Stanghellini for greenhouses [W560.q13].
2. The mean of the daily root mean square errors was 54.36 for Penman-Monteith, 46.34 for Takakura and 36.77 for Stanghellini, without a significant
   difference [W560.q17] [W560.q06].
3. The resistance of the crop ranged from 40 s/m by day to 8,000 s/m at night [W560.q09]. One constant value gave erratic results
   when radiation and humidity changed [W560.q11].
4. A constant resistance of the air layer cost little accuracy [W560.q12].
5. All models were least accurate under the low radiation of autumn [W560.q10].
6. The authors call the model of Takakura the most practical for control, since it needs neither the resistances nor the leaf area
   index [W560.q18].

## Use for irrigation

The article names irrigation scheduling as a use of such models [W560.q14] and does not test it. The
trigger by radiation or by substrate moisture that was tested on strawberry in Korea stands in the unit
CROP_HYDROPONIC_IRRIGATION_CONTROL_BY_RADIATION_AND_MOISTURE.

## Limits

- The crops were sweet pepper and tomato in one research house in a dry climate [W560.q04] [W560.q05], and the reference was the sap
  flow of two plants [W560.q15].
- The unit of the mean error is not printed in the table [W560.q17].
- No full text on a transpiration model calibrated for strawberry was read, so no coefficients for strawberry are given.
- The resistances and the leaf area index have to be calibrated for the house and the crop [W560.q08].
