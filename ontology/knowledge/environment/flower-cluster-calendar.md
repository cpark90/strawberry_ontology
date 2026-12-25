---
id: ENV_FLOWER_CALENDAR
type: knowledge
title: "Flower cluster calendar"
status: draft
domain: environment
sources: [PDF1, W142, W147, W170, W251, W323, W628]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [flower-induction, flowering, fruiting]
  cultivar: [undetermined]
  region: [kr, jp]
relations:
  related_to: [HARV_FLOWER_CLUSTER_SEQUENCE_AND_FRUIT_LOAD, ENV_STAGE, ENV_FLOWER_INDUCTION, ENV_RIPENING_TIME_AND_FRUIT_WEIGHT_BY_TEMPERATURE]
---
# Flower cluster calendar

## Summary

This unit holds four blocks of PDF1 p35: the emergence of the flower clusters [PDF1.p035.q01], the delay of the second flower
cluster [PDF1.p035.q02], the delay of the third flower cluster [PDF1.p035.q03] and the management of successive flower
clusters [PDF1.p035.q04]. The first flower cluster elongates and flowers from about mid-October [PDF1.p035.q05], and the
second emerges from about mid-November [PDF1.p035.q06]. The first and the second flower cluster arise under separate periods
of low temperature and short days [PDF1.p035.q13].

## Time of emergence of the flower clusters

- **First flower cluster**: it elongates and flowers from about mid-October [PDF1.p035.q05].
- **Second flower cluster**: it emerges and develops from about mid-November [PDF1.p035.q06].
- **Third flower cluster**: it arises slowly from about mid-January [PDF1.p035.q07].
- **Fourth flower cluster**: it arises in early March [PDF1.p035.q08].
- **Fifth flower cluster**: it arises about mid-April and matures faster [PDF1.p035.q09].
- **Sixth and seventh flower clusters**: their occurrence differs widely with the cultivation management [PDF1.p035.q10].
- **Condition for the first flower cluster**: when the management that promotes flower bud differentiation is done properly
  during seedling raising, the first flower cluster comes out by itself [PDF1.p035.q11].
- **High temperature after transplanting**: under high-temperature management after transplanting the second flower cluster
  becomes the problem, and from the third flower cluster on the clusters come out properly [PDF1.p035.q12].

## Separate low temperature and short days for the first and second flower clusters

- **Separate induction**: the first and the second flower cluster arise under separate low temperature and short days
  [PDF1.p035.q13].
- **Causes of delay**: the delay of differentiation of the second flower cluster comes from early transplanting at high
  temperature and from excess nitrogen [PDF1.p035.q14].
- **Leaf removal**: the differentiation is delayed when the removal of old and diseased leaves is late and the leaves are left
  in place [PDF1.p035.q15].
- **Rest period**: a delay of differentiation of the second flower cluster lengthens the rest period between the first and the
  second flower cluster [PDF1.p035.q16].
- **Leaves of the axillary bud**: when the number of leaves of the axillary bud increases, successive differentiation is
  delayed [PDF1.p035.q17].

## Factors that delay the third flower cluster

- **Fruit load of the first flower cluster**: when the first flower cluster carries too many fruits, the vigor declines
  [PDF1.p035.q18].
- **Fruit load of the first and second flower clusters**: the delay arises as the fruit load of the first and second flower
  clusters grows [PDF1.p035.q19].
- **Environment in December**: during December the growing environment changes to low temperature and weak light
  [PDF1.p035.q20].
- **Photosynthesis**: the cluster is delayed as the amount of photosynthesis falls below the nutrients needed
  [PDF1.p035.q21].
- **Roots**: the roots show necrosis, the quantity of fine roots is small, and growth becomes poor [PDF1.p035.q22].

## Management of successive flower clusters

- **Aging of the plant**: the problem arises as the emergence of new leaves slows and the plant ages [PDF1.p035.q23].
- **Stay at the first flower cluster**: when the plant stays too long at the first flower cluster, it ages [PDF1.p035.q24].
- **EC of the liquid fertilizer**: when farms supply liquid fertilizer, the EC is set at about 1.0 to 1.2 [PDF1.p035.q25].
- **Additional elements**: magnesium, calcium, boron and iron are supplied in addition [PDF1.p035.q26].
- **Root vigor**: to increase root vigor, two products named by the source are applied as a drench [PDF1.p035.q27]; the
  product names are not reproduced here.

## Related units

- **Features and stages**: the emergence and the differentiation of the flower clusters are cross-linked with the growth
  deltas `FT_DCROWN`, `FT_DLEAF` and `FT_LASTH`, and with the determination of the stage in
  [growth-stages.md](growth-stages.md) (`ENV_STAGE`).
- **Nursery**: the schedule that promotes flower bud differentiation in the nursery period is in
  [nursery-schedule.md](nursery-schedule.md) (`ENV_NURSERY`, phosphate fertilization on August 1).
- **EC and micronutrients**: the EC and the drench of micronutrients are cross-linked with [../substrate/](../substrate/)
  (`SUB_EC`) and [../nutrients/](../nutrients/) (Mg, Ca, B, Fe).

## Second sources

- **First cluster**: the first cluster emerges after early October, when the mulch is laid just before it [W323.q11], and
  the harvest starts in November to December [W142.q02]. Flowering from about mid-October [PDF1.p035.q05] fits between the
  two.
- **Second cluster**: in a Korean trial the harvest of the first cluster began on 12 December [W251.q14] and that of the
  second on 19 January at the lowest fruit load, about 10 days before the control [W251.q15].
- **Fruit load**: many fruits on one cluster weaken the next, delay its emergence and lower its yield [W251.q17]. The manual
  of the agency names the same cause for the gap in harvest [W170.q30] [W170.q31]. Both agree with the first source
  [PDF1.p035.q18].
- **Number of flowers left**: 7 on the first cluster, 5 on the second and 3 from the third on, adjusted to the vigor of the
  plant [W170.q32]. The first source gives no number. An article cites for Seolhyang 9 to 10
  fruits on the first cluster, 6 on the second, 4 on the third and 3 on the fourth [W251.q03].
- **Heat after transplanting**: at the start of insulation the day stays below 30 °C and the night below 13 °C while the
  second cluster differentiates [W323.q02]. This agrees with the first source [PDF1.p035.q12].
- **Leaves**: about four leaves until insulation promote the differentiation of the second cluster [W147.q52].
- **From flower to harvest**: the time shortens as the season warms, from 52 days for flowers of late December to 21 days
  for flowers of May in a Japanese cultivar [W628.q02]. This agrees with the faster ripening of the fifth cluster
  [PDF1.p035.q09].

## Limits

- The source gives the EC of the liquid fertilizer (1.0 to 1.2) without a unit [PDF1.p035.q25].
- The two drench products of [PDF1.p035.q27] are trade names; a product name is a regulated fact and is checked against the
  register of the country before use. The ground record holds the original wording.
- The source wording of [PDF1.p035.q24] reads literally as staying too long at the first flower cluster; the source does not
  state what stays.
- The load of the first cluster conflicts: 7 flowers [W170.q32] against 9 to 10 fruits [W251.q03]. The first names no cultivar, the second is for
  Seolhyang.
- The dates of the trial W251 hold for one season and its house; the days to harvest of W628 are those of the Japanese
  cultivar Sagahonoka.
