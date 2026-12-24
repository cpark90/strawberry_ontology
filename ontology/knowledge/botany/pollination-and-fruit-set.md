---
id: BOT_POLLINATION_AND_FRUIT_SET
type: knowledge
title: "Pollination and fruit set"
status: draft
domain: botany
sources: [W100, W102, W109, W110, W113]
confidence: moderate
applies_to:
  system: [all]
  practice: [all]
  cropping_type: [all]
  stage: [flowering, fruiting]
  cultivar: [all]
  region: [all]
relations:
  related_to: [BOT_PLANT_ORGANS, BOT_POLLINATOR_BEES, BOT_MALFORMED_FRUIT_AT_FLOWER, PHY_UNPOLLINATED_FRUIT]
---
# Pollination and fruit set

## Summary

The receptacle of a strawberry grows only where the achenes on it are fertilized, so the number and the spread of fertilized
achenes decide the set, the size and the shape of the fruit. The unit states how the flower is pollinated, what fertilized
achenes do, what one field experiment measured for pollination by bees against wind and self-pollination, and the temperatures
of pollen germination that a Korean study reports for Seolhyang and Maehyang.

## How the flower is pollinated

- The stamens bear the pollen, which is carried to the pistils before fertilization and fruit development take place
  [W100.q10].
- Most cultivars are self-compatible. The stigmas become receptive before the anthers of the same flower release pollen, which
  favours cross-pollination [W110.q01].
- A Korean study states that the strawberry can pollinate itself, that flowers with missing or degenerate stamens have become
  more frequent, and that growers use bees for cross-pollination [W109.q03].

## What fertilized achenes do

- Fruit set requires a sufficient share of fertilized achenes, because the achenes produce auxin [W102.q14].
- The growth of the receptacle depends on auxin from the achenes [W113.q02].
- The level of the auxin IAA in the fruit rises quickly after fertilization, peaks at the small green stage and falls to a low
  level at the white stage [W102.q15].
- Fertilized achenes produce auxin, which mediates the accumulation of gibberellic acid; unfertilized achenes have no
  physiological function [W110.q04].

## Pollination by bees against wind and self-pollination

A field experiment with nine cultivars compared flowers open to bees, flowers open to wind only and self-pollinated flowers
[W110.q09].

| measure | bees against wind | bees against self-pollination | source |
|---|---|---|---|
| number of fertilized achenes per fruit | about 26.8% more | about 61.7% more | [W110.q02] |
| commercial value per fruit | 38.6% more | 54.3% more | [W110.q08] |
| fruit marketable after 4 days in storage | 40.4% against 29.4% | 40.4% against none | [W110.q10] |

- Fruit from flowers pollinated by bees was heavier, had fewer malformations, reached higher commercial grades, was redder and
  firmer and had a lower ratio of sugar to acid [W110.q03].
- The experiment counted fertilized achenes by blending the fruit in water: fertilized achenes sink, and aborted achenes float
  [W110.q07].

## Pollen and temperature

| point | statement | source |
|---|---|---|
| best temperature of germination | 25 to 30 degrees Celsius; the daytime mean of a winter greenhouse, about 20 degrees Celsius, lies below it | [W109.q04] |
| optimum by cultivar, on a medium | 30 degrees Celsius for Seolhyang and 25 degrees Celsius for Maehyang; Seolhyang germinated at a higher rate | [W109.q05] |
| keeping of vitality | pollen keeps its vitality long under cool, dry conditions and degenerates quickly under hot, humid conditions | [W109.q07] |
| winter greenhouse | low temperature and low light lower the vitality of pollen and slow the pollinators, and fruit set becomes unstable | [W109.q06] |

The use of bees in a Korean greenhouse stands in `BOT_POLLINATOR_BEES`, and the malformed fruit that follows from incomplete
fertilization in `BOT_MALFORMED_FRUIT_AT_FLOWER`.

## Limits

- The comparison of bees, wind and self-pollination is one open-field experiment with European cultivars and mainly wild bees;
  no source read repeats it for a Korean cultivar or for a greenhouse. The Korean rates of fruit set with honeybees and
  bumblebees stand in `BOT_POLLINATOR_BEES`.
- W110 calculated the shelf life in its figure from firmness values and published data on the loss of firmness in storage
  [W110.q11], so the shares of marketable fruit after 4 days rest on firmness.
- The optima of pollen germination were measured on a medium in the laboratory. No source read states the lowest temperature at
  which pollen germinates on the stigma, or the number of hours a stigma stays receptive.
- The statement on degenerate stamens in W109 cites no source and names no cultivar.
