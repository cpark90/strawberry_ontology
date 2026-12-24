---
id: ENV_LIGHT
type: knowledge
title: "Light"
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

## Limits

- The source wording of [PDF1.p002.q06] names the emergence of a "habang"; it is read as the emergence of the flower cluster
  ("hwabang"), which is taken to be a misprint of the source.
- The absence of an illuminance column in the raw observation data is an assumption of the Korean file and is unverified.
