# Reader test of the knowledge base

Agents read the knowledge base as the readers of the customer flows and answered their own questions from `ontology/` alone. The
judgement of each is that of a single reader and no measurement. The first test ran on 2026-12-25 after the survey of D19-a, the
second on the same day after the gaps of the first were closed (D22-a). The second test wrote its questions before it opened a unit,
and another agent judged again every question that the reader had not graded `well`. The questions and the grades stand in the work
directory of the session and are not kept.

## Second test

| reader | asked | well | in part | not answered | well after the gaps were closed |
|---|---|---|---|---|---|
| A nursery raising plug plants, a packer, an exporter to Southeast Asia | 40 | 28 | 11 | 1 | 57 |
| An advisor who diagnoses a farm from signs and sensor data, an enginee | 40 | 29 | 11 | 0 | 61 |
| Growers with an organic farm, a pesticide-free farm, an open field and | 40 | 27 | 13 | 0 | 33 |
| A grower in Korea running two forcing houses, one elevated hydroponic  | 40 | 23 | 17 | 0 | 29 |
| Second reader test of the gaps handed to the authors after the first r | 56 | 4 | 52 | 0 | not judged again |

The row `first-gaps` is no reader: it puts the 56 gaps of the first test to the knowledge base again, as questions.

## First test

| reader | asked | well | in part | not answered |
|---|---|---|---|---|
| grower, forcing | 40 | 24 | 14 | 2 |
| grower, organic and open field | 40 | 16 | 17 | 7 |
| advisor, engineer and agent | 40 | 15 | 19 | 6 |
| nursery, packer, exporter, buyer and starter | 40 | 22 | 11 | 7 |

## The contradictions of the first test

Four agents took the 38 contradictions that the first test reported and compared each with the ground records and the sources:

| outcome | number | meaning |
|---|---|---|
| named-as-conflict | 31 | the sources differ; both statements stand, and the difference is named in `## Limits` |
| corrected | 6 | a unit misstated its own ground record; the unit was corrected |
| no-contradiction | 1 | the statements speak of different things; the condition was made explicit |

## What stays open after the second test

### A nursery raising plug plants, a packer, an exporter to Southeast Asia

- chain-25 — no Korean sensory or consumer-acceptance threshold for soluble solids and titratable acidity; only the United States handbook's 7 per cent minimum and 0.8 per cent maximum, and the Korean grade standard sets no minimum sugar content. A buyer cannot write a sugar clause on a Korean ground.
- chain-26 — no harvest window and no monthly share of shipments per cultivar, so January supply against April supply cannot be read off; the new By delivery month section states the gap itself.
- chain-37 — no fuel use and no heating cost per 10 ares at a given night set point; the Korean diesel figures are of one research house of 184.8 square metres, and the survey item joins water, light and heat.
- chain-33 — no yield by year of experience and no first-year yield; the lower income fifth is read as a proxy without a source.
- chain-34 — no hours by month, so the labour peak within the season is unstated, and the nursery hours of a farm that raises its own plants are not separated.
- chain-27 — no split of the shop loss between decay and mechanical injury and no count of rejected fruit by cause at a shop.
- chain-30 — no achene or receptacle cue of over-ripeness and no receiving checklist, though the question names the achenes.
- chain-10 — no action threshold for the nursery and no effect of a predatory-mite release on plug rooting; the Korean nursery rate starts in May while the plug period runs from July, and a Korean study calls predators difficult in the summer nursery.
- chain-18 — the per-day weight loss at 0 against 5 degrees Celsius is computed in the unit and stated by no source, and the trial is of a Thai cultivar over four days.
- chain-22 — no registration of a sulfur dioxide pad or of 1-methylcyclopropene for the strawberry in Korea, and no measured effect of sulfur dioxide on the decay or shelf life of the strawberry.
- chain-35 — no trial compares the disease resistance of all cultivars on one scale, so no cultivar can be named the easiest for a beginner.
- chain-17 (now well, residual) — the vent and stacking figures are of an Ontario factsheet for berry crops as a group, and no number of boxes per pallet for Korea is held.

### An advisor who diagnoses a farm from signs and sensor data, an enginee

- advisor-tool-25: no rule converts a measured volumetric water content into a change of irrigation dose or frequency; the only trigger is a forced irrigation below 60 percent relative substrate moisture on one coir slab [W186.q07]
- advisor-tool-09: species and trap monitoring are now Korean, but the thrips action threshold is still 3 to 50 per flower from the United States; none for Korean greenhouse strawberry
- advisor-tool-33: a Korean season total of uptake exists (6.5 kg N and 13.7 kg K per 10 a [W858.q08-q11]) but no removal by month; the Korean weekly table per 10 a is a supply, not an uptake
- advisor-tool-27: no nighttime vapour pressure deficit target and none by growth stage; the night rests on 3 hours at 95 percent of a United States resource, rendered as 0.09 kPa at 15 degC by an Arizona trial [W844.q04]
- advisor-tool-28: no source read states the outside temperature at which a thermal curtain replaces the heater; the Korean screen rule is a clock, 08:30 to 18:00 [W952.q03]
- advisor-tool-05: an RH of 90 percent at flowering is cited by a Korean study [W941.q02] and 93 percent with 8 hours of condensation by a Japanese manual [W948.q05], but no dew-hour or humidity trigger is validated for a Korean house
- advisor-tool-23: Hong Kong is answered in the negative with a source [W905.q01], but a quarantine pest list and a required postharvest treatment exist only for Australia, Canada, the Philippines and Brazil; the Singapore certificate stays undetermined
- advisor-tool-39: the rules that fire are now traced in a dedicated section of cold-injury.md, but the strength of rows C1 and C2 is undetermined, so the confidence is the default of graded-evidence.md and rests on no source

### Growers with an organic farm, a pesticide-free farm, an open field and

- organic-field-04: no non-chemical programme or efficacy figure for a FRUITING open-field crop under Korean rain; the rain shelter [W945.q02] carries no measured control value and W945 speaks of the forcing crop and its nursery
- organic-field-14: no shade percentage, overhead misting rule or any heat measure for an OPEN-FIELD crop; every value in control-summer-house-cooling.md is of a house or nursery house
- organic-field-15: no outdoor daily light integral for a Korean winter; targets-daily-light-integral.md states openly that the new Korean monitoring (W/m2 means, 54 and 61 per cent cover loss) cannot tell whether 10 to 12 mol per m2 and day is reached
- organic-field-30: no Korean source of tier T1 or T2 gives a bed width, a plant spacing or a density per 10 a for an open field; only house figures (8,000 to 10,000 per 10 a, 15 by 30 cm) and United States layouts stand
- organic-field-31: no trial compares plastic film with rice straw; no soil temperature under each film as a number, and no fruit-rot figure for straw
- organic-field-27: no count of daughter plants per mother plant under organic practice or for a highland nursery; the highland source gives only a ratio against the lowland site [W154.q03]
- organic-field-36: no price of certified organic or pesticide-free STRAWBERRY in Korea; the new figure (1,934 won against 1,000 won, KREI, survey 2007, report 2008-02) is for the group of fruit vegetables, at retail, and is not current
- Index gap: leaching-requirement.md is absent from ontology/knowledge/substrate/README.md and deformed-fruit-differential.md from ontology/knowledge/diagnosis-method/nutrient-vs-disease/README.md; both are reached only by a search or a cross-link from salt-injury.md and diagnoses/deformed-fruit.md
- Stale statement: ontology/knowledge/cropping-systems/salt-accumulation.md line 89 still reads that no source gives a rate of leaching water, which the new SUB_LEACHING_REQUIREMENT and salt-injury.md now contradict

### A grower in Korea running two forcing houses, one elevated hydroponic 

- forcing-23: no Korean humidity or VPD target for day or night and none by stage; only Japanese, American and Dutch values beside two Korean measurements that prescribe nothing
- forcing-25: the Korean gray mold spray programme is now solid, but no Korean FRAC-group sequence or per-group application limit exists; the rotation held is for field strawberry of the United States
- forcing-19: no optimum root-zone range for the winter of forcing culture; the soilless experiments below 18 C contradict each other and the Korean soil limit of 12 to 13 C is for soil
- forcing-31: no Korean vent set point by growth stage, no proportional band in degrees for any strawberry house, and the two Korean pages still disagree on the day maximum in harvest (20 to 23 against about 25 C)
- forcing-20: no Korean drain-EC band for coir in December and January; only a measured course near 1.0 to 1.2 dS/m and the Oita table that the unit declines to transfer
- forcing-38: no yield by month for a forcing crop, and the income survey still shows no value for the forcing item itself; only national daily market arrivals stand in its place
- forcing-03: the nursery petiole-nitrate threshold of about 50 to 60 ppm nitrate ion is Japanese (growth chamber of Saga, pot nursery of Ibaraki) and one Japanese row differentiated at 1,257 ppm under night cooling
- forcing-06: the nursery medium temperature of about 20 C, suppressed above 30 C, is one Saitama trial on Amarin, and no Korean source gives a medium or tray temperature or advises fog for daughter plants
- forcing-29: the load at which pale or poorly coloured fruit begins is still unstated, and the new numbers are Yubeni of Kumamoto for a disorder no source equates with albinism
- forcing-09: planting by region is dated only through a 2005 differentiation survey of Hampyeong, Nonsan and Jecheon on old cultivars; Damyang and Gyeongnam appear nowhere and no date is given for Seolhyang
- forcing-22: no outside temperature at which a second screen is drawn; the morning opening is now Korean (08:30 by the clock, Daegu) but the radiation rules remain Japanese and British
- housekeeping: deformed-fruit-differential.md, nursery-medium-temperature.md and leaching-requirement.md are absent from their README indexes, reachable only by search or a diagnosis link

