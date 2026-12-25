---
id: ENV_LIGHT
type: knowledge
title: "Light"
status: draft
domain: environment
sources: [PDF1, W320, W321, W333, W335, W618, W624]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, us, jp, au]
relations:
  related_to: [ENV_TARGETS_DAILY_LIGHT_INTEGRAL, ENV_TARGETS_LIGHT_SATURATION_AND_COMPENSATION, ENV_CONTROL_SUPPLEMENTAL_LIGHTING, ENV_FAC_SHADE, ENV_PHOTOSYNTHESIS_BY_LIGHT_TEMPERATURE_AND_CO2]
---
# Light

## Summary

This unit holds the statements on photosynthesis, sunshine, supplemental lighting and shading. Of the photosynthesis of a
day, 70% takes place in the morning [PDF1.p012.q02]. When sunshine is short in winter, few new leaves emerge, the flower
clusters are thin and fruit enlargement is slow [PDF1.p011.q02]. From November to February the effort goes to a larger light
interception [PDF1.p012.q06], and from April adequate shading prevents high temperature inside the house [PDF1.p013.q01].

## Criteria

- **Solar radiation in the overwintering period**: the more solar radiation in the overwintering period, the better the growth
  [PDF1.p011.q06].
- **Share of the morning**: 70% of photosynthesis takes place in the morning [PDF1.p012.q02]. In the early period after
  transplanting, the morning sunlight produces 70% of the daily photosynthesis [PDF1.p013.q04].
- **Age of the leaf**: a new leaf assimilates vigorously until 20 to 30 days after its emergence [PDF1.p013.q05].
- **Supplemental lighting and heating**: under the low-temperature, short-day conditions of the overwintering period,
  supplemental lighting and heating are needed to promote enlargement [PDF1.p011.q07].

## Constraints and disorders

- **Short sunshine in winter**: when sunshine is short in winter, few new leaves emerge, the flower clusters are thin and fruit
  enlargement becomes slow [PDF1.p011.q02].
- **Reduced sunlight**: when the amount of sunlight falls to about 1/4 of that of a clear day, the amount of photosynthesis
  falls to 1/8 [PDF1.p012.q03].
- **Cloudy and humid days**: overgrowth occurs readily on cloudy days under humid conditions [PDF1.p012.q04].
- **Weak light**: the plant grows well under weak light too, but the growth is not sound [PDF1.p012.q01].
- **Low temperature with weak light**: under low temperature and weak light, fruit enlargement is late and deformed fruit
  occurs [PDF1.p012.q05].
- **Sunshine after emergence of the flower cluster**: when sunshine is poor after the emergence of the flower cluster, growth is
  late and deformed fruit increases [PDF1.p002.q06].

## Management

- **Light interception**: from November to February the effort goes to enlarging the amount of light received
  [PDF1.p012.q06].
- **Covering film**: the house is covered with functional film, and the film is washed when dirt settles on it
  [PDF1.p012.q07].
- **Middle and late harvest period**: from April, adequate shading prevents high temperature inside the house
  [PDF1.p013.q01].
- **Shading at transplanting**: a 35% shade screen is used for 7 to 10 days, to promote establishment after transplanting
  [PDF1.p014.q07].
- **Late growth period**: in the extremely hot and dry period, a shade screen is used to regulate the humidity
  [PDF1.p022.q13].

## Related features

- **Proxy feature**: light has no direct raw feature, on the assumption that the observation CSV files hold no illuminance; the
  shading control `FT_SHADE` (shading in %) stands as its proxy.
- **Chain of effects**: a decline of photosynthesis carries over to the growth deltas (`FT_DLEAF`, `FT_DCROWN`) and to fruit
  enlargement.

## Second sources

- **Light and yield**: a Korean glasshouse trial with Seolhyang counted 13.8 fruits per plant in natural light, 7.3 under a
  shade of 30% and 6.0 under 50% [W624.q02], with the shade on for 90 days from transplanting [W624.q07]. The extension
  resource of the United States states a yield almost in proportion to the light [W320.q10].
- **Conditions of this trial**: the house was set to 20 °C by day [W624.q05] and 12 °C at night [W624.q06]. The light was
  43.0 W per m2 without shade, 16.7 under the shade of 30% and 12.2 under 50% [W624.q01], so the shades cut more than their
  names say.
- **Light and quality**: the soluble solids fell from 7.8 °Brix in natural light to 3.9 and 3.7 °Brix under the two shades
  [W624.q03]. The first source names slow enlargement and deformed fruit and no value of sugar [PDF1.p012.q05].
- **Light and survival**: 60 days after transplanting 10.5% of the plants were lost under 30%, 20.0% under 50% and none in
  natural light [W624.q04]. The statement that the plant grows well under weak light [PDF1.p012.q01] finds no support in
  this trial.
- **Morning**: on a sunny day in Japan assimilation was highest between 09 and 13 h [W618.q10], and in Arizona it fell from
  09 to 15 h under constant light [W618.q11]. Both support the weight of the morning [PDF1.p012.q02]; neither gives a share
  of 70%.
- **Hours of shade**: leaves without shade assimilated 29 to 62% more than leaves shaded for 3 to 7 hours a day [W618.q12].
- **Target**: the daily light integral inside the house is 12 mol per m2 and day at least, with an optimum of 20 to 25
  [W320.q11]; lamps are planned to reach at least 12 together with the sun [W321.q10].

## Limits

- The source wording of [PDF1.p002.q06] names the emergence of a "habang"; it is read as the emergence of the flower cluster
  ("hwabang"), which is taken to be a misprint of the source.
- The absence of an illuminance column in the raw observation data is an assumption of the Korean file and is unverified.
- The sources differ on the saturation by light: 28,000 lux [W333.q01], near 400 micromoles per m2 and second in one
  cultivar [W335.q04], and a pooled mean of 1,031 [W618.q01].
