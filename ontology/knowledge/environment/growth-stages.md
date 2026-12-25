---
id: ENV_STAGE
type: knowledge
title: "Growth stages"
status: draft
domain: environment
sources: [PDF1, W140, W142, W143, W323, W324, W631]
agreement: [PDF1, W323]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [transplanting, establishment, vegetative, fruiting, harvest]
  cultivar: [undetermined]
  region: [kr, au]
relations:
  related_to: [ENV_TARGETS_AIR_TEMPERATURE_BY_STAGE, ENV_CONTROL_CLIMATE_STRATEGY_BY_STAGE, CROP_FORCING_CALENDAR, ENV_STAGE_CHECKLIST]
---
# Growth stages

## Summary

This unit holds the management by growth stage: transplanting and establishment, the early, middle and late growth periods,
the harvest period, and the start of insulation. The key to successful cultivation is to promote establishment after
transplanting and so to enlarge the root zone [PDF1.p003.q02]. The daytime temperature is managed at 23 to 26 °C in the early
growth period [PDF1.p015.q07], at about 23 °C at most in the middle growth period [PDF1.p015.q09] and at 20 to 23 °C in the
late growth period [PDF1.p015.q12]. Insulation starts in mid to late October, when the night temperature falls to 10 °C or
below [PDF1.p032.q02].

## Transplanting and establishment

- **Shading before transplanting**: at transplanting, a shade screen is put on beforehand to lower the soil temperature
  [PDF1.p015.q05].
- **Hot season**: in the hot season the temperature is lowered as far as possible and the plants are set late in the afternoon
  [PDF1.p015.q06].
- **High soil temperature**: at a high soil temperature the emergence of new roots declines, and the roots that have emerged
  turn brown [PDF1.p016.q06].
- **Shading in the establishment period**: establishment is promoted under a 30 to 35% shade screen [PDF1.p022.q03]. The shade
  screen stays on for about 7 to 10 days [PDF1.p022.q07].
- **Root zone**: the key to successful cultivation is to promote establishment after transplanting and so to enlarge the root
  zone [PDF1.p003.q02].

## Early growth period

- **Temperature**: the daytime temperature is managed at 23 to 26 °C and the soil temperature is 18 °C [PDF1.p015.q07].
- **Ventilation**: the house is ventilated so that the daytime temperature does not exceed 28 °C [PDF1.p015.q08].
- **Moisture in the morning**: adequate moisture from about sunrise through the morning is very important [PDF1.p022.q08].
- **Excess moisture**: with excess moisture in the early period the stems overgrow and weaken [PDF1.p022.q09].

## Middle growth period

- **Maximum temperature**: growth is vigorous, so the maximum is managed at about 23 °C [PDF1.p015.q09].
- **Day-night difference**: the difference between the daytime and the nighttime temperature is kept at 8 to 10 °C
  [PDF1.p015.q10].
- **Night minimum**: the minimum night temperature is managed at about 8 °C [PDF1.p015.q11].
- **Irrigation**: this is the period of full irrigation; water is given little by little and often [PDF1.p019.q02].

## Late growth period

- **Daytime temperature**: the fruit load falls slightly, and the daytime temperature is managed at 20 to 23 °C
  [PDF1.p015.q12].
- **Minimum at dawn**: the minimum temperature at dawn has to be about 7 °C [PDF1.p015.q13].
- **High temperature and powdery mildew**: special attention goes to high daytime temperature, and powdery mildew is
  controlled [PDF1.p015.q14].
- **Moisture on the ridge**: as the plants grow dense, the ridge readily becomes too moist [PDF1.p022.q10].
- **Soil temperature under ventilation**: care is taken that ventilation does not lower the soil temperature too far
  [PDF1.p022.q06].

## Harvest period

- **Early harvest period**: as much sunlight as possible is let in and the temperature is raised [PDF1.p013.q03]. With adequate
  ventilation the leaves have to move for photosynthesis to improve [PDF1.p013.q02].
- **Coloring**: the temperature is held at 23 to 25 °C by day and at 8 to 10 °C at night [PDF1.p038.q01]. Variable-temperature
  management by time of day improves coloring [PDF1.p038.q04].
- **Harvest period in April**: the daytime temperature is kept at 25 °C or below, and in particular the stimulus of high
  temperature of 30 °C or above is avoided [PDF1.p045.q02]. The night temperature is managed at a minimum of 8 °C to raise the
  difference between day and night temperature [PDF1.p045.q03].
- **Harvest management**: it is advantageous to harvest fruit that is 80% colored [PDF1.p044.q04]. The fruit is harvested in
  the morning, at the coolest time possible [PDF1.p044.q09].

## Start of insulation (transition of the stage)

- **Time**: insulation starts in mid to late October, when the night temperature falls to 10 °C or below [PDF1.p032.q02].
- **Temperature under insulation**: under insulation the temperature is 15 to 25 °C by day and 10 °C or above at night
  [PDF1.p032.q03].
- **Right after the start**: right after the start of insulation the temperature is raised slowly [PDF1.p032.q04].
- **Time of mulching**: mulching is done about 30 days after transplanting [PDF1.p032.q05].
- **Condition for mulching**: mulching is done after the roots are fully established [PDF1.p032.q06].

## Related features

- **Determination of the stage**: the stage is determined from the period (the dates of the observation period) and from
  the growth deltas (`FT_DCROWN`, `FT_DLEAF`, `FT_LASTH`).
- **Shift of the baseline**: the temperature and moisture targets of each stage shift the baseline of `FT_DAYTEMP`,
  `FT_NIGHTTEMP`, `FT_RT` and `FT_RWC`.

## Second sources

| point | first source | Rural Development Administration of Korea | comparison |
|---|---|---|---|
| shade after transplanting | 7 to 10 days [PDF1.p022.q07] | two weeks [W323.q09]; net and film off after 10 to 14 days [W143.q17] | longer |
| highest day temperature after transplanting | 28 °C [PDF1.p015.q08] | 30 °C [W323.q05] | 2 °C higher |
| day in the period of growth promotion | 23 to 26 °C [PDF1.p015.q07] | 28 to 30 °C [W323.q01] | higher |
| day in harvest | 20 to 23 °C in the late period [PDF1.p015.q12] | 20 to 23 °C [W323.q01] | same |
| night in harvest | about 7 °C at dawn [PDF1.p015.q13] | 5 °C; 8 °C in hydroponic culture [W323.q01] [W323.q03] | differs by system |
| start of insulation | night at 10 °C, middle to late October [PDF1.p032.q02] | night at 10 °C, middle of October in the centre, late October in the south [W323.q04] | same |
| mulching | about 30 days after transplanting [PDF1.p032.q05] | just before the first cluster emerges, early October [W323.q11] | same time by another sign |

- **Calendar of forcing culture**: transplanting falls in early to middle September, insulation in middle to late October
  and the first harvest in November to December [W142.q02]. The mother plants are set in March [W140.q14].
- **Start of insulation**: the day stays below 30 °C and the night below 13 °C, because the next cluster is then
  differentiating [W323.q02]. The first source asks for a slow rise after insulation [PDF1.p032.q04] and names
  no temperature for it.
- **Establishment**: no leaf is removed until the plants are established, and at least four leaves stay until insulation
  [W143.q16].
- **Leaf growth**: over many studies the leaves grow at 90% of their best or more between a mean lower limit of 18.3 °C
  [W631.q01] and a mean upper limit of 27.3 °C [W631.q02].
- **Bees**: while the hives work the day is held at 21 to 25 °C [W324.q09].

## Limits

- The Korean file cites the statement on the key to successful cultivation under PDF1 p14 (overview), while its ground id
  [PDF1.p003.q02] and its own note place it on p3 (points of success). The ground id is kept; the page attribution is
  unverified.
- The day temperature of the early period differs: 23 to 26 °C [PDF1.p015.q07] against 28 to 30 °C [W323.q01]. The first
  source names the early growth period and the second the period of growth promotion; the two terms are not shown to mean
  the same weeks.
