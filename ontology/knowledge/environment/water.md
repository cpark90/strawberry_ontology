---
id: ENV_WATER
type: knowledge
title: "Water"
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

## Limits

- The source gives the adequate soil moisture content in kPa (30 to 100 kPa) and the other moisture ranges in pF; the Korean
  file does not relate the two scales.
- The source wording of [PDF1.p020.q07] reads literally as straight roots; the Korean file does not define the term further.
- The source wording of [PDF1.p019.q04] names an interval and gives a frequency (3 to 4 times a day); it is rendered literally.
