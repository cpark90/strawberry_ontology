---
id: BOT_PLANT_ORGANS
type: knowledge
title: "The strawberry plant and its organs"
status: draft
domain: botany
sources: [W100, W101, W102, W109, W113, W116, W467]
confidence: moderate
applies_to:
  system: [all]
  practice: [all]
  cropping_type: [all]
  stage: [all]
  cultivar: [all]
  region: [all]
relations:
  related_to: [BOT_RUNNER_AND_BRANCH_CROWN, BOT_POLLINATION_AND_FRUIT_SET, BOT_FRUIT_DEVELOPMENT_AND_RIPENING, ENV_STAGE, BOT_ROOT_SYSTEM, BOT_LEAF_EMERGENCE_AND_LEAF_AREA, BOT_INFLORESCENCE_AND_FRUIT_POSITION, BOT_GROWTH_STAGES_BBCH, PHY_TIP_BURN]
---
# The strawberry plant and its organs

## Summary

The unit describes the organs of the cultivated strawberry: the root system, the crown with its axillary buds, the inflorescence,
the flower and the fruit. It gives the counts, the depths and the durations that the sources state and names what each organ
means for the crop. The numbers of roots, of rooting depth and of days from flower to fruit come from one extension page for
open-field plants in Manitoba, Canada.

## Habit

- The cultivated strawberry is a herbaceous perennial of the rose family, propagated vegetatively by runners (stolons) or by
  division of the crown [W116.q01].
- The plant forms a determinate inflorescence from the apical meristem of its leaf rosette [W101.q01].
- The garden strawberry keeps some green leaves over winter [W101.q25].

## Root system

- A mature plant has between 25 and 35 primary roots. A primary root lives one or more years, and new primary roots arise at a
  higher point on the base of the crown [W100.q01].
- The plant is shallow rooted: most of its roots stand in the top 15 cm of soil [W100.q02].
- Day-neutral plants root shallower, with most roots in the top 8 to 10 cm [W100.q03].

## Crown and axillary buds

- The crown is a short stem on which the leaves develop at nodes [W100.q04].
- The bud in the axil of a leaf stays undeveloped, grows into a runner or grows into a branch crown [W100.q05].
- A branch crown bears additional inflorescences, and a runner reproduces the plant vegetatively [W101.q02].
- After flower induction the axillary buds just below the primary inflorescence develop into branch crowns [W101.q23].
- Each crown produces one flower stalk, so more branch crowns give a greater potential of fruit production in the next season
  [W100.q07].

The conditions that decide between runner and branch crown stand in `BOT_RUNNER_AND_BRANCH_CROWN`.

## Inflorescence and flower

- Flower buds form at the tip of the crown, as a terminal inflorescence [W100.q09].
- The central, primary flower of an inflorescence opens first. The secondary, tertiary and quaternary flowers open in sequence
  and are smaller. The primary flower develops into the largest fruit [W100.q12].
- The flower is perfect: it holds both stamens and pistils, with five sepals [W109.q01].

| part of the flower | count | source |
|---|---|---|
| petals | five | [W100.q09] |
| sepals | five | [W109.q01] |
| stamens | 20 to 35 | [W100.q09] |
| stamens | 20 to 25, each filament with two anther sacs that hold the pollen | [W109.q02] |
| pistils | 100 to 400 | [W100.q09] |

## Fruit

- The fleshy part of the fruit is a modified stem tip, the receptacle. The true fruits are the achenes: dried ovaries, each with a
  single seed [W102.q13].
- The fruit is a pseudocarp: the receptacle is the main edible part, and many achenes are embedded in its epidermis [W113.q01].
- A flower of a June-bearing cultivar takes about 30 days to develop into a fruit. Good growing conditions and high temperature
  shorten the period to 18 days, and cool weather extends it to 40 days or more [W100.q14].

Pollination and fruit set stand in `BOT_POLLINATION_AND_FRUIT_SET`, and the ripening of the fruit in
`BOT_FRUIT_DEVELOPMENT_AND_RIPENING`.

## Water through the plant and guttation

- Guttation occurs when the pressure in the xylem is high, the stomata are closed and hardly any water leaves the leaf, as in a humid night above 95% relative humidity at 15 degrees Celsius [W467.q08].
- Plants grown under conditions where guttation is rarely seen typically show tipburn [W467.q06]. The disorder and its measures stand in `PHY_TIP_BURN`, the calculation of transpiration in the control domain.

## Limits

- The counts of roots, the rooting depths and the days from flower to fruit are stated by W100 for open-field plants in Manitoba;
  no source read states them for a Korean cultivar, for a substrate bench or for forcing culture.
- The two sources differ on the number of stamens: 20 to 35 [W100.q09] and 20 to 25 [W109.q02]. Both values are stored.
- W100 writes `auxiliary buds` for the axillary buds; the ground record keeps its wording.
- The number of leaves, the rate of leaf emergence and the crown diameter stand in `BOT_LEAF_EMERGENCE_AND_LEAF_AREA` and `BOT_GROWTH_MEASUREMENTS`; the sources of this unit state none of them.
- No Korean official description of the morphology was read: the technical guide of the Rural Development Administration on the
  physiology of the strawberry was searched for and was not found as a page that loads.
