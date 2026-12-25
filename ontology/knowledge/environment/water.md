---
id: ENV_WATER
type: knowledge
title: "Water"
status: draft
domain: environment
sources: [PDF1, W143, W162, W180, W186, W324, W187, W189, W504]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, us, ca]
relations:
  related_to: [SUB_ROOT_ZONE_OXYGEN_AND_SOIL_WATER, SUB_EC, ENV_STAGE]
---
# Water

## Summary

This unit holds the statements on irrigation, soil moisture and drainage. The adequate soil moisture content is about 30 to
100 kPa [PDF1.p018.q01]; the soil moisture is pF 2.0 to 2.5 in the early period and pF 1.5 to 2.0 in the harvest period
[PDF1.p020.q05]. The strawberry is shallow-rooted and rather weak against drought and against over-irrigation
[PDF1.p002.q09]. Irrigation is done mainly in the morning [PDF1.p019.q03].

## Criteria

- **Soil moisture content**: the adequate soil moisture content is about 30 to 100 kPa [PDF1.p018.q01].
- **Fruiting period**: in the fruiting period, fruit enlargement is good in the moist range of pF 2.0 to 1.5
  [PDF1.p011.q12].
- **By period**: the soil moisture is pF 2.0 to 2.5 in the early period and pF 1.5 to 2.0 in the harvest period
  [PDF1.p020.q05].
- **Time of day (early growth period)**: the strawberry is always irrigated mainly in the morning [PDF1.p019.q03].
- **Frequency after transplanting (early growth period)**: after transplanting, the watering interval is about 3 to 4 times a
  day [PDF1.p019.q04].
- **Uptake at peak growth**: at the peak of growth the plant takes up 200 to 350 mL per plant per day [PDF1.p033.q02].
- **Uptake over the season**: over the whole growth period the uptake is 15 L per plant [PDF1.p033.q03].
- **Soil**: the soil has a pH of 5.5 to 6.5 (slightly acid to neutral soil) [PDF1.p001.q09].

## Constraints and disorders

- **Shallow roots**: the strawberry is shallow-rooted and is rather weak against drought and against over-irrigation
  [PDF1.p002.q09].
- **Shortage of soil moisture**: when soil moisture is short, growth declines sharply [PDF1.p018.q02].
- **Excess water**: when there is much water, the roots lose their function through poor aeration [PDF1.p018.q03].
- **Excess moisture and root respiration**: under excess moisture the respiration of the roots worsens and growth declines
  [PDF1.p020.q06].
- **Excess moisture and root form**: under excess moisture fine roots do not form, and mainly straight roots form
  [PDF1.p020.q07].
- **Excess moisture and diseases**: under excess moisture phytophthora, root rot, wilt and gray mold increase
  [PDF1.p020.q02].
- **Irrigation frequency on elevated beds**: with irrigation 5 or more times a day on elevated beds, root formation is
  suppressed [PDF1.p020.q08].
- **Water shortage (middle growth period)**: under water shortage, leaf disorder symptoms and deformed fruit increase
  [PDF1.p019.q05].
- **Standing water (middle growth period)**: when water stands in the furrows, root disorders and diseases occur in quantity
  [PDF1.p019.q06].

## Management

- **Small and frequent irrigation**: water given little by little and often gives good establishment, and irrigation late in
  the afternoon causes overgrowth [PDF1.p017.q13].
- **From establishment to flowering**: after establishment and until the flowering period, the amount of irrigation is kept
  slightly low to help root elongation [PDF1.p019.q01].
- **From fruit enlargement**: from the period of fruit enlargement the management is slightly moist, but excess moisture is
  forbidden [PDF1.p019.q07].
- **After mulching**: after mulching, 20 to 30% less water is given to prevent excess moisture at the roots [PDF1.p033.q04].
- **Elevated beds**: on elevated beds the irrigation is distributed over 3 to 4 times a day [PDF1.p018.q04].
- **Drainage ditches**: the drainage ditches are put in order so that water drains well, in anticipation of heavy rain
  [PDF1.p009.q02].

## Related features

- **Feature**: `FT_RWC` (substrate water content in %).
- **Link to root-zone EC**: `FT_REC` and `FT_REC_MAX` move with it (over-irrigation or drought acts on the salts).
- **Irrigation time and frequency**: the time of day and the number of irrigations are compared with the actuator log.

## Second sources

- **Daily amount on elevated beds**: a Korean trial cites 200 to 300 mL per plant and day as the known amount [W186.q10],
  and its own control by timer gave 220 mL on average [W186.q09]. A Korean scenario raises the amount by stage: 120 mL
  before transplanting, 200 mL until harvest begins, 160 to 200 mL in January, 200 to 250 mL in February to early March, 250
  mL in late March and 300 mL in early May [W180.q07]. The first source gives an uptake of 200 to 350 mL at the peak of
  growth [PDF1.p033.q02]; one is water given and the other water taken up.
- **Season**: a national page gives an uptake of about 27 L per plant over the whole growth, which depends on the soil, the
  height of the ridge and the irrigation [W162.q25]. The first source gives 15 L [PDF1.p033.q03].
- **After transplanting in soil**: much water is given at first by sprinkler or spray hose, and drip follows when new leaves
  and roots appear [W143.q14]. After establishment the water is stopped for a time so that the roots go deep [W143.q15].
  This agrees with the lower irrigation until flowering of the first source [PDF1.p019.q01].
- **Start and end of the day**: one trial gave the first irrigation 1.5 hours after sunrise and ended 2 hours before sunset
  [W186.q05]. This agrees with the caution against late irrigation [PDF1.p017.q13].
- **Wet root zone in the cold**: under low temperature and low sunshine a wet root zone delays the uptake of calcium and
  potassium and brings tip burn and calyx drying [W324.q03]. The first source names the harm to the roots [PDF1.p018.q03].
- **Number of irrigations**: Ohio gives 6 to 12 irrigations a day in its winter and spring crop on substrate [W187.q15], and a Korean trial in
  hydroponics gave six [W189.q13]. The first source sees the roots suppressed from 5 a day on elevated beds [PDF1.p020.q08].
- **Soil moisture**: a Korean table starts the irrigation at 20 kPa [W162.q38], and field trials in Canada and the United States at about 10 kPa
  [W504.q05]. The first source calls 30 to 100 kPa adequate [PDF1.p018.q01].

## Limits

- The source gives the adequate soil moisture content in kPa (30 to 100 kPa) and the other moisture ranges in pF; the Korean
  file does not relate the two scales.
- The source wording of [PDF1.p020.q07] reads literally as straight roots; the Korean file does not define the term further.
- The source wording of [PDF1.p019.q04] names an interval and gives a frequency (3 to 4 times a day); it is rendered literally.
- The number of irrigations on elevated beds conflicts between the first source [PDF1.p020.q08] and W187 and W189; the small dose of the two
  trials, 33 to 50 mL per plant in Korea [W189.q13], is the difference that the sources show.
- The start of irrigation in soil at 10 to 20 kPa [W504.q05] [W162.q38] is wetter than the adequate 30 to 100 kPa [PDF1.p018.q01]; the first
  source states no soil and no depth of measurement.
- The uptake over the season differs: 15 L per plant [PDF1.p033.q03] against about 27 L [W162.q25]; neither source states
  the length of its season.
