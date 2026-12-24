---
id: CERT_POSITIVE_LIST_SYSTEM
type: knowledge
title: "The positive list system for pesticide residues in Korea"
status: draft
domain: certification
sources: [W206, W207]
confidence: moderate
applies_to:
  system: [all]
  practice: [all]
  cropping_type: [all]
  stage: [all]
  cultivar: [all]
  region: [kr]
relations:
  related_to: [CERT_PESTICIDE_SAFE_USE, CERT_PREHARVEST_RESIDUE_LIMITS, CERT_EXPORT_RESIDUE_REQUIREMENTS, IPM_SPRAY_PRACTICE]
---
# The positive list system for pesticide residues in Korea

## Summary

Under the positive list system (PLS) of Korea a pesticide that has a maximum residue limit for a crop is judged by that limit,
and every other pesticide is judged by one uniform limit of 0.01 mg/kg or less [W206.q01], [W207.q02]. The Ministry of Food
and Drug Safety described the system on a page dated 2017-03-09 [W206.q09]; the Rural Development Administration described its
working in its web magazine, issue 2023-04. Both were read on 2026-12-25. For a strawberry grower the system means that a
pesticide without a residue limit for strawberry is judged at 0.01 mg/kg on the fruit [W206.q04], and that fruit which fails
at the stage of production is barred from shipping [W207.q03].

## What changed

| point | before the system | under the system | source |
|---|---|---|---|
| pesticide without a limit for the crop | judged by a provisional limit: the Codex limit of the crop, the lowest limit of a similar crop or the limit for other produce | judged at 0.01 mg/kg across the board | [W206.q02] |
| pesticide not registered for the crop | the limit set for a similar crop was applied | 0.01 ppm or less for every ingredient without a limit | [W207.q07], [W207.q02] |
| pesticide with a limit for the crop | the limit applies | the same limit applies | [W207.q02] |

## When the uniform limit applies

- The uniform limit applies where Korea has set no residue limit for the pesticide at all [W206.q04].
- It applies as well where a limit is set for some foods and the pesticide is found in another food [W206.q04]. A pesticide
  with a limit for another fruit and none for strawberry therefore falls under 0.01 mg/kg on strawberry.

## Schedule

| date | scope | source |
|---|---|---|
| 2016-12-31 | tropical fruits and the group of nuts and seeds | [W206.q03] |
| 2019-01 | all remaining produce, as planned in 2017 | [W206.q07] |
| 2019 | the system is in full operation, as stated in 2023 | [W207.q01] |

## Who sets what

- The Rural Development Administration registers a pesticide; the Ministry of Food and Drug Safety sets the residue limit
  [W206.q05].
- A pesticide meets four requirements for registration: it controls the pest or disease, it does not harm the crop, its
  residue is safe for the people and the livestock that eat the produce, and it is safe for the farming environment and the
  organisms in it [W207.q05].
- The safe-use standard and the residue limit are set in the same process, so that a grower who keeps the safe-use standard
  produces a crop that does not exceed the residue limit [W207.q06].
- The residue limit is set so that the intake through food stays within 80 percent of the acceptable daily intake; 10 percent
  each are set aside beforehand for intake from the environment and from drinking water [W206.q06], [W207.q08].
- For produce grown abroad by the rules of its country, for which Korea has no limit, an import tolerance is applied for
  [W206.q08].

## What happens to produce that fails

| stage | measure | source |
|---|---|---|
| production | ban on shipping | [W207.q03] |
| distribution | recall and stop of sale | [W207.q03] |
| import | refusal of customs clearance | [W207.q03] |

- A farmer who breaks the rule is fined up to 1,000,000 won and a pesticide dealer up to 5,000,000 won [W207.q04].
- The public-benefit direct payment is cut by up to 40 percent [W207.q04].

## Meaning for a strawberry grower

- Only a pesticide registered for strawberry and for the pest or disease in question is sprayed; the way to check the
  registration is in `CERT_PESTICIDE_SAFE_USE`.
- The uniform limit judges the residue that is found in the fruit; the two cases in which it applies name no cause of the
  residue [W206.q04].
- A grower who uses a pesticide by its safe-use standard produces fruit that does not exceed the residue limit [W207.q06].

## Limits

- The page of the ministry dates from 2017 and states the full start for January 2019 as a plan; the magazine article of 2023
  confirms the start in 2019 without the day. The fines and the cut of the direct payment are those stated in 2023 and change
  with the statutes; the articles of the statutes that set them were not read.
- No source read states how residues from drift or from a sprayer used on another crop are judged; the unit states only that
  the two cases of the uniform limit name no cause.
- The unit gives no residue limit of a single pesticide for strawberry. The limits stand in the food code of the Ministry of
  Food and Drug Safety, which was not read; the limits at the stage of production are in `CERT_PREHARVEST_RESIDUE_LIMITS`.
- No source read states how many strawberry samples fail the residue inspection in a year.
