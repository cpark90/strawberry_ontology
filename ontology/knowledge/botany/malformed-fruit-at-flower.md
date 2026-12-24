---
id: BOT_MALFORMED_FRUIT_AT_FLOWER
type: knowledge
title: "Causes of malformed fruit at the level of the flower"
status: draft
domain: botany
sources: [W100, W107, W108, W109, W110, W111, W112]
confidence: moderate
applies_to:
  system: [all]
  practice: [all]
  cropping_type: [all]
  stage: [flowering, fruiting]
  cultivar: [all]
  region: [kr, us, ca]
relations:
  related_to: [BOT_POLLINATION_AND_FRUIT_SET, BOT_POLLINATOR_BEES, PHY_DEFORM_FRUIT, PHY_UNPOLLINATED_FRUIT, PHY_COLD_INJURY]
---
# Causes of malformed fruit at the level of the flower

## Summary

A strawberry fruit is malformed where a group of its achenes is not fertilized, because the receptacle under those achenes does
not grow. The unit orders the causes that act on the flower: too few visits of pollinators, cold at flowering, weak pollen,
damage by bumblebees, a disease of the stigma and cold during the formation of the flower bud. It names the problems that look
alike and the measures the sources state.

## Mechanism

- Malformations are caused by areas of unfertilized, physiologically inactive achenes [W110.q05].
- Fertilized achenes produce auxin, which mediates the accumulation of gibberellic acid [W110.q04].

## Signs

- Small misshapen fruit, flowers that do not develop into fruit, and small and normal seeds on the same fruit [W111.q01].

## Causes

| cause | what happens at the flower | source |
|---|---|---|
| too few visits of pollinators | cool or wet weather discourages bees; fertilization is poor or partial, and the fruit is misshapen or a nubbin | [W100.q10] |
| too few visits of pollinators | in a greenhouse, falling temperature and light lower the activity of the pollinator colony, and malformed fruit can increase | [W108.q01] |
| no pollinator | without a pollinator 58.7% of the fruit was malformed in a Korean greenhouse trial, against 7.7% with honeybees and 5.5% with bumblebees | [W107.q15] |
| cold at flowering | a temperature below about 60 degrees Fahrenheit can prevent the pollination of some achenes, and the fruit is distorted (catfaced) | [W112.q02] |
| frost at flowering | a temperature below freezing turns the stamens black; a flower with blackened stamens does not develop into a fruit | [W100.q11] |
| severity and stage | low temperature can kill flowers or lead to misshapen fruit, depending on its severity and on the stage of the flower | [W112.q01] |
| weak pollen | low temperature and low light in a winter greenhouse lower the vitality of the pollen | [W109.q06] |
| weak pollen | the daytime mean of a winter greenhouse, about 20 degrees Celsius, lies below the 25 to 30 degrees Celsius at which pollen germinates best | [W109.q04] |
| cold, dry autumn | cold, dry weather in autumn can disturb the development of the flower bud and lead to fruit with multiple tips in the following spring | [W112.q01] |
| too many bumblebees | with many workers and few flowers the bees tear open buds before opening to collect pollen | [W107.q07] |
| too many bumblebees | excessive visits can blacken the receptacle and cause malformed fruit | [W108.q05] |
| flower mold | the disease develops on the stigma and raises the share of malformed fruit | [W108.q07] |
| covers over the crop | the problem occurs during frost and cold, wet weather in early spring, and where row covers stay on for a long time | [W111.q03] |

## Problems that look alike

- A deficiency of a micronutrient such as boron, damage to the flowers by insects (thrips, mites, tarnished plant bug) and
  botrytis can also give misshapen fruit [W111.q02].
- Damage by low temperature looks identical to the catfacing by lygus bugs. Lygus damage appears in late spring and early
  summer, and the symptoms of low temperature in early to middle spring [W112.q03].

## Measures the sources state

- In the open field bees are brought in at 10% bloom, row covers are kept off by day while the plants bloom, and pesticide
  sprays are avoided during bloom [W111.q04].
- In a greenhouse, a cluster that carries many malformed fruit after a spell of low temperature and low light is removed, and
  the vigour of the plant is managed so that the next flowers set fruit [W108.q06].
- The management of the pollinator colonies stands in `BOT_POLLINATOR_BEES`.

## Limits

- The temperature of 60 degrees Fahrenheit, which is 15.6 degrees Celsius by conversion, is stated by a page for home plantings
  in California; no source read states a threshold of air temperature for malformed fruit in a Korean greenhouse. The Korean
  guidance states the temperature at which bees stop working, in `BOT_POLLINATOR_BEES`.
- The share of malformed fruit without a pollinator comes from the Korean guidance page of W107, which names a result of 2006
  as its origin; the details of that trial were not read.
- The causes that act on the plant and not on the flower, such as nutrition, stand in `PHY_DEFORM_FRUIT`; this unit does not
  rank the causes against each other, and no source read gives their frequencies.
- The sources name boron and insects as look-alikes and give no sign that tells them apart at the fruit, except the season for
  lygus bugs.
