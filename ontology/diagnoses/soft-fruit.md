---
id: DX_SOFT_FRUIT
type: diagnosis
title: "Soft fruit"
status: draft
aliases: [DGN_SOFT_FRUIT]
sources: [PDF1]
confidence: low
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [PHY_SOFT_FRUIT]
  consumes: [terms]
---
# Soft fruit

## Summary

`DX_SOFT_FRUIT` is the disorder of soft fruit. The diagnosis is based on conditions of knowledge: it is evaluated when its
observations and conditions hold. Its conditions are grounded in the unit
[`../knowledge/physiological/soft-fruit.md`](../knowledge/physiological/soft-fruit.md) (`PHY_SOFT_FRUIT`). Through an excess
of nitrogen in the enlargement period the enlargement is fast, but the flesh softens [PDF1.p076.q04].

## Conditions

- **Excess of nitrogen in the enlargement period**: through an excess of nitrogen in the enlargement period the enlargement
  is fast, but the flesh softens [PDF1.p076.q04] [PDF1.p076.q10]. Under an excess of nitrogen, soft fruit at the tip occurs
  and storability falls [PDF1.p056.q02].
- **Shortage of calcium**: the disorder occurs when the calcium component for the regulation of growth is short
  [PDF1.p076.q05] [PDF1.p076.q10]. The calcium-deficiency disorder occurs frequently, and poor color and soft fruit increase
  [PDF1.p043.q01].
- **Excess moisture and insufficient photosynthesis**: the disorder occurs when photosynthesis is insufficient through
  excessive leaf removal or a small leaf area, and when excess moisture of the soil makes the elongation of the roots poor
  [PDF1.p076.q06] [PDF1.p076.q10].
- **High temperature**: Akihime and Seolhyang lose firmness at high temperature, and fruit that is exposed to extremely high
  temperature inside the facility softens soon [PDF1.p044.q01] [PDF1.p044.q05].
- **Delayed harvest**: the disorder occurs more frequently the longer the number of days needed to harvest the fruit
  [PDF1.p050.q05] [PDF1.p050.q12].
- **Symptom of tip soft fruit** (requires observation, `OBS_IMAGE`): the tip of the fruit softens and turns a pale white, and
  after shipping the fruit suddenly discolors and rots during distribution [PDF1.p050.q12].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_NONNUTRIENT=nitrogen-excess-in-enlargement-period` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_TISSUE=calcium-low` | mean | undetermined | n/a | n/a | none | `calcium` |
| `C3` | supports | `obs:OBS_SYMPTOM_PATTERN=calcium-deficiency-symptoms` | mean | undetermined | n/a | n/a | none | `calcium` |
| `C4` | supports | `obs:OBS_NONNUTRIENT=excessive-leaf-removal` | mean | undetermined | n/a | n/a | none | `photosynthesis` |
| `C5` | supports | `obs:OBS_SYMPTOM_PATTERN=small-leaf-area` | mean | undetermined | n/a | n/a | none | `photosynthesis` |
| `C6` | supports | `obs:OBS_NONNUTRIENT=substrate-over-wet & obs:OBS_ROOT=root-elongation-suppressed` | mean | undetermined | n/a | n/a | none | `C6` |
| `C7` | supports | `any:air-temp.soft-fruit-hot` | mean | undetermined | n/a | n/a | none | `air-temp` |
| `C8` | supports | `any:air-temp.soft-fruit-extreme-heat` | mean | undetermined | n/a | n/a | none | `air-temp` |
| `C9` | supports | `obs:OBS_NONNUTRIENT=long-days-to-harvest` | mean | strong | elicited | PDF1.p050.q05 | occurs heavily | `harvest-delay` |
| `C10` | supports | `obs:OBS_NONNUTRIENT=harvest-delayed` | mean | undetermined | n/a | n/a | none | `harvest-delay` |
| `C11` | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-tip-soft & obs:OBS_SYMPTOM_PATTERN=fruit-tip-pale-white` | mean | undetermined | n/a | n/a | none | `C11` |
| `C12` | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-discolors-and-rots-in-distribution` | mean | undetermined | n/a | n/a | none | `C12` |

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.soft-fruit-hot` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | firmness falls at high temperature, stated for Akihime and Seolhyang [PDF1.p044.q05]; the source gives no number and no phase |
| `air-temp.soft-fruit-extreme-heat` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | extremely high temperature inside the facility softens the fruit soon [PDF1.p044.q01]; the source gives no number and no phase |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | `harvest` | higher | elicited | PDF1.p054.q17 | third in the list of disorders of late growth |
| cultivar | `CV_SEOLHYANG` | higher | elicited | PDF1.p044.q05 | loses firmness at high temperature |

## Differential

- **Calcium deficiency and excessive vegetative growth**: the shortage of calcium is the core cause axis of soft fruit, so
  the diagnosis overlaps with [`DX_CA_DEF`](calcium-deficiency.md) (calcium deficiency, PDF1 p43), and the excess of nitrogen
  touches the group of excessive vegetative growth ([`DX_VEG_OVER`](excessive-vegetative-growth.md)). The outcome axis, the
  firmness of the fruit, is distinct, so soft fruit is observed as a separate diagnosis.
- **After the observation**: the diagnosis is differentiated by
  [`../rules/differential-exclusion.md`](../rules/differential-exclusion.md).

## Measures

- **Calcium fertilizer**: fertilizer that contains calcium is drenched and applied as a foliar spray [PDF1.p076.q11].
- **Tip soft fruit**: the cultivation environment is improved, and calcium and boric acid are applied as a foliar spray
  [PDF1.p050.q13].
- **Fast-acting calcium**: softening becomes severe, so a fast-acting calcium product that the source names by trade name is
  sprayed [PDF1.p046.q02]. A product name is a regulated fact and is checked against the register of the country before use.
- **Calcium product**: a calcium product for the prevention of softening and the promotion of coloring is sprayed
  [PDF1.p044.q06].

## Limits

- No source gives a quantitative threshold: the sources state no temperature or numeric criterion specific to soft fruit.
  They state only the qualitative conditions of high temperature, excess of nitrogen and excess moisture (PDF1 p76)
  (PDF1 p44) (PDF1 p56).
- The source heads the statements of [PDF1.p050.q12] and [PDF1.p050.q13] with a term that reads literally as soft fruit of
  the apex; it is rendered as tip soft fruit. The statement of [PDF1.p056.q02] stands in the source under the excess of
  nitrogen.
- The trade name of the calcium product in [PDF1.p046.q02] is not rendered in this unit.
- The Korean originals name no observation id for this diagnosis; `OBS_IMAGE` is the observation of an image of a symptom of
  the registry of features, and it is named here for the photograph of the symptom that the originals require.
- The two terms of heat have the shape `word` and are not evaluated, so no sensor reads this diagnosis; every other row
  stays with observation.
- The row `C10` renders a statement that the prose does not hold: when the harvest is late, the fruit softens soon
  [PDF1.p044.q02].
- The strength of `C9` rests on the words "occurs heavily", which the source says of tip soft fruit. In [PDF1.p043.q01] the
  same words qualify the calcium-deficiency disorder and not the soft fruit, so `C3` has no strength.
- The source names Akihime next to Seolhyang [PDF1.p044.q05]. The knowledge base holds Akihime only in a unit shared with a
  second cultivar, so no prior is stored for it.
- The registry of features holds no observation item for the history of fertilization, irrigation and management. The rows
  on that history name `OBS_NONNUTRIENT`, whose question on an unusual treatment is the nearest item.
- The rows name `OBS_SYMPTOM_PATTERN` for the form of a symptom that the prose assigns to `OBS_IMAGE`; an image is one way
  to observe it.
