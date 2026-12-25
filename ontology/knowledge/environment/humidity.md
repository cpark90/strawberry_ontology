---
id: ENV_RH
type: knowledge
title: "Humidity"
status: draft
domain: environment
sources: [PDF1, W320, W324, W338]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, jp, us]
relations:
  related_to: [ENV_TARGETS_HUMIDITY_AND_VAPOUR_PRESSURE_DEFICIT, ENV_CONTROL_VENTILATION_AND_DEHUMIDIFICATION, ENV_FAC_VENTILATION]
---
# Humidity

## Summary

The air humidity is about 70% by day and about 85% at night, and diseases occur in quantity under excess humidity
[PDF1.p001.q04]. A relative humidity of 60 to 80% gives good flowering and fertilization [PDF1.p021.q01]. Low humidity
suppresses the growth of leaves, stems and fruit [PDF1.p021.q10], and humidity that is too high increases diseases
[PDF1.p021.q11]. Humidity is lowered by circulation fans, dehumidifiers, heaters and ventilation [PDF1.p021.q12]
[PDF1.p021.q13].

## Criteria

- **Day and night**: the air humidity is about 70% by day and about 85% at night; under excess humidity diseases occur in
  quantity [PDF1.p001.q04].
- **Daytime**: by day the humidity is managed slightly low, at about 70 to 80% [PDF1.p021.q07].
- **Nighttime**: at night the humidity rises to 90% because the facility is closed [PDF1.p021.q08].
- **Translocation**: nutrients are translocated when the relative humidity is 60 to 80% [PDF1.p021.q09].
- **Flowering and fertilization**: the relative humidity has to be 60 to 80% for good flowering and fertilization
  [PDF1.p021.q01].
- **Middle growth period**: with adequate ventilation the humidity is managed to a daytime standard of 70% [PDF1.p022.q11].

## Constraints and disorders

- **Dry air by day**: when the air is too dry by day, the photosynthetic function declines [PDF1.p020.q03].
- **Excess humidity**: excess humidity has to be avoided without exception for stable cultivation [PDF1.p020.q04].
- **Low humidity**: when the humidity is low, the growth of leaves, stems and fruit is suppressed [PDF1.p021.q10]. When the
  humidity is excessively low, leaf unfolding, flowering and fruit set deteriorate [PDF1.p011.q05].
- **High humidity**: when the humidity is too high, diseases increase [PDF1.p021.q11].
- **Excess humidity at night**: the strawberry tolerates humidity well, but under excess humidity at night gray mold increases
  sharply [PDF1.p002.q04].
- **Combinations with temperature (caution)**: low temperature with high humidity increases gray mold [PDF1.p021.q03]. Medium to
  high temperature with high humidity increases anthracnose damage [PDF1.p021.q04]. High temperature with dry air spreads
  powdery mildew damage [PDF1.p021.q05].
- **Early growth period**: when the amount of sunshine is large, the humidity falls to 50% or below, which calls for caution
  [PDF1.p022.q12].

## Management

- **Facility management**: the internal air circulation fans are run to lower the humidity [PDF1.p007.q01].
- **Dehumidification**: an air dehumidifier, air circulation fans and a warm-air heater are run [PDF1.p021.q12]. As a basis,
  side and roof ventilation are carried out thoroughly [PDF1.p021.q13].
- **Heating**: with warm-air heating the humidity at night falls to 60% [PDF1.p021.q14].
- **Humidification**: at midday the humidity is raised by spraying through fog nozzles [PDF1.p021.q15].
- **Condensation**: the ventilation fans are run to move the air and remove the water droplets [PDF1.p021.q06].

## Related features

- **Feature**: `FT_RH` (relative humidity in %).
- **Condition grounded by this unit**: high humidity read on `FT_RH`.
- **Dehumidification control**: `FT_CIRC_FAN`, `FT_FCU_FAN` and ventilation.

## Second sources

- **Daytime**: an extension resource of the United States holds the day at 40 to 60% [W320.q19]. This is lower than the 70
  to 80% of the first source [PDF1.p021.q07].
- **While bees work**: the Rural Development Administration of Korea names about 60% at 21 to 25 °C for the hives
  [W324.q09]. This lies at the lower end of the 60 to 80% for flowering and fertilization [PDF1.p021.q01].
- **Vapour pressure deficit**: Japanese research holds 8 to 12 hPa as suited to strawberry [W338.q02]. The deficit joins
  humidity and temperature and is no contradiction to a range in percent.
- **Dry air by day**: low humidity by day reduces growth and yield [W338.q01], which agrees with the first source
  [PDF1.p021.q10].
- **Night**: too dry nights bring tipburn and calyx burn [W320.q17]; sensitive cultivars need 3 hours at 95% in 2 to 3
  nights in a row [W320.q18]. The first source names only the harm of too much humidity at night [PDF1.p002.q04].
- **Disease**: gray mold and flower mold arise near 20 °C under high humidity or dense planting [W324.q07]. This agrees with
  the first source on gray mold [PDF1.p021.q03].
- **Lowering the humidity**: ventilation and circulation fans run together, with a slow ventilation [W324.q04], and heating
  early in the morning raises the temperature and lowers the humidity [W324.q05]. This agrees with the first source
  [PDF1.p021.q12].

## Limits

- The daytime humidity differs between the sources: 70 to 80% [PDF1.p021.q07] against 40 to 60% [W320.q19]. The second value
  is a recommendation for greenhouses in the United States; both stand.
