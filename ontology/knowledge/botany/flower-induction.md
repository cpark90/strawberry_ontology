---
id: BOT_FLOWER_INDUCTION
type: knowledge
title: "Flower induction by temperature and day length"
status: draft
domain: botany
sources: [W101, W102, W103, W104, W105, W115]
confidence: moderate
applies_to:
  system: [all]
  practice: [all]
  cropping_type: [all]
  stage: [flower-induction]
  cultivar: [all]
  region: [all]
relations:
  related_to: [BOT_FLOWERING_TYPES, BOT_DORMANCY_AND_CHILLING, ENV_FLOWER_INDUCTION, ENV_NURSERY]
---
# Flower induction by temperature and day length

## Summary

A seasonal flowering strawberry initiates flower buds when the days are short and the temperature is moderate or cool; high
temperature prevents it. The unit states the limits of day length and temperature that a review gives, what Korean sources state
about the natural date of flower bud differentiation and the weight of the factors, and two treatments of nursery plants that
Korean experiments tested. The limits come from European cultivars; the Korean experiments name their cultivars.

## Conditions of induction in seasonal flowering cultivars

| factor | statement | source |
|---|---|---|
| day length | flowering is typically induced under day lengths shorter than 12 to 14 hours | [W101.q06] |
| day length | the critical limit varies and is often defined as below 12 hours | [W102.q12] |
| cool temperature | a temperature of 9 degrees Celsius complements the short-day requirement in some early cultivars adapted to the north; some cultivars lack this response | [W101.q07] |
| high temperature | temperatures above about 24 degrees Celsius typically prevent induction by short days; cultivars vary | [W101.q08] |
| optimum for initiation | several reports place the optimal temperature for flower initiation between 15 and 19 degrees Celsius | [W101.q09] |

## Weight of the factors, as Korean sources state it

- Flower bud differentiation is governed jointly by low temperature, short days and the level of nitrogen; after
  differentiation, long days promote the development of the flower bud [W104.q01].
- Temperature weighs more than day length, and day length acts as a supplement [W104.q02].
- In nature the strawberry enters flower bud differentiation, and with it dormancy, when the temperature falls and the days
  shorten in autumn [W105.q01].

## Natural date of flower bud differentiation in Korea

- In the south of Korea, flower bud differentiation takes place in nature around the middle of September [W105.q05].
- In a trial of Chungnam province the date of flower bud differentiation was 20 to 22 September for the cultivars Chodong,
  Shuko and Nyoho, 26 to 30 September for Toyonoka, Reiko and Hokowase, and 19 October for Morioka [W103.q11].
- A cultivar that differentiates earlier also flowers earlier after winter [W103.q12].
- In forcing culture the cultivars Hongsil and Maehyang are rated early in flower bud differentiation and Seolhyang medium
  [W115.q09].

## Treatments of nursery plants tested in Korea

| treatment | conditions | result | source |
|---|---|---|---|
| night cooling with a short day, cultivar Nyoho | 8 hours of natural light from 09:30 to 17:30 at 25 degrees Celsius, then 16 hours of darkness at 13 degrees Celsius | flower bud initiation was seen 14 days after the start in the automatic room and not under the hand-operated method | [W104.q04], [W104.q05], [W104.q06] |
| duration of night cooling | the period needed for flower bud differentiation is reported as about 20 days | n/a | [W104.q03] |
| storage in darkness at 13 degrees Celsius | 7, 14 or 21 days in a cool store before transplanting | after 7 days Ssanta and Maehyang showed earlier flower bud initiation than Seolhyang; after 14 days Ssanta, Daewang and Maehyang did | [W105.q06], [W105.q03], [W105.q07] |
| storage in darkness at 13 degrees Celsius | 21 days | the abstract reports no differences among the treatments | [W105.q04] |

The targets of the nursery environment stand in `ENV_FLOWER_INDUCTION` and `ENV_NURSERY`.

## Limits

- The limits of day length and temperature are values of a review for seasonal flowering cultivars, mostly European; no source
  read states them for Seolhyang or another Korean cultivar.
- The two reviews differ on the critical day length: 12 to 14 hours [W101.q06] and below 12 hours [W102.q12]. Both are stored.
- The optimum of 15 to 19 degrees Celsius [W101.q09] is a temperature of flower initiation in the cited reports; the 13 degrees
  Celsius of the Korean treatments is a set value of the night or of a dark store. The sources do not relate the two.
- The Korean sources name nitrogen as a factor and give no level of nitrogen.
- Each Korean treatment is one experiment at one site, and the dates of W103 are of cultivars grown in Korea before 2000.
- W103 gives three dates for Morioka: 19 October in its abstract [W103.q11], 18 October in its results [W103.q16] and 18 September
  in its Table 1 [W103.q19]. Its results call Morioka very late [W103.q16].
- W104 differs within itself on the hand-operated method: its abstract states no flower bud initiation after 14 days
  [W104.q05], and its Table 3 marks initiation in one of the five plants examined at 14 days [W104.q07].
- Flower induction in perpetual flowering cultivars stands in `BOT_FLOWERING_TYPES`.
