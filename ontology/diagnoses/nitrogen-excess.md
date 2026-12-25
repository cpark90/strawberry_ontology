---
id: DX_N_EXCESS
type: diagnosis
title: "Nitrogen excess"
status: draft
aliases: [DGN_N_EXCESS]
sources: [PDF1, PDF2, PDF3]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [NUT_N]
---
# Nitrogen excess

## Summary

`DX_N_EXCESS` is the excess of nitrogen. Its conditions are grounded in the unit
[`../knowledge/nutrients/macro/N.md`](../knowledge/nutrients/macro/N.md) (`NUT_N`). The diagnosis rests on knowledge conditions
and is evaluated when its observations and conditions hold. The excess appears when the leaves hold 5% or more of their dry
weight [PDF2.p002.q03] [PDF2.p002.q04]; the normal leaf of the strawberry holds 1.5 to 3.0% (PDF2 p2). The leaves turn dark green
and the growth of the plant becomes vigorous [PDF2.p060.q01] [PDF2.p060.q03].

## Conditions

- **History of excessive fertilization (requires observation)**: an excessive application of compost or of oil cake fertilizer,
  an excessive top dressing of NK fertilizer, and an excessive spraying of amino acid nutrient products [PDF1.p056.q01]. The
  observation is the fertilizer concentration (mM) or the history of fertilization: the raw CSV of a farm holds no amount of
  nitrogen applied, so the condition is confirmed by the history and by a tissue analysis.
- **Dark green leaves, soft tissue and late maturity (requires observation)**: the leaves turn a blackish, dark green and the
  maturity is late; the tissue is soft, so the plant withstands an adverse environment poorly [PDF2.p002.q02] [PDF2.p002.q03].
  The leaves turn dark green and the growth of the plant becomes vigorous [PDF2.p060.q01] [PDF2.p060.q03]. The observation is
  the leaf color and the state of the tissue.
- **Fruit quality**: the storability and the processability of the fruit fall, and NO3- accumulates in excess, so the quality
  worsens [PDF2.p002.q03].
- **Signs in the strawberry**: the leaves turn dark green with over-nutrition, disorders occur frequently under an adverse
  environment, and the fruit is soft at the tip with a reduced storability [PDF1.p056.q03].
- **Delayed flower bud differentiation and fruit drop**: the excess of nitrogen affects the flower bud differentiation and the
  cell division at the growing point, so that flower bud differentiation is delayed or fruit drop occurs [PDF2.p060.q02]
  [PDF2.p060.q03].
- **Toxicity of ammonium nitrogen (NH4-N)**: ammonium nitrogen causes toxicity by inhibiting the activity of the roots,
  photosynthesis, the synthesis of polysaccharides and the like; the toxicity occurs when the amount of ammonium nitrogen
  applied is large [PDF2.p061.q01] [PDF2.p061.q02]. The symptom appears on the lower leaves, which droop downward and then
  gradually become necrotic [PDF2.p064.q01].
- **Proxy that raises the risk, no confirmation**, `FT_EC_SUPPLY` (EC of the supplied solution) and `FT_REC` (substrate EC): a
  high EC of the supplied solution or of the substrate raises the risk of an excessive fertilization.
- **Tissue content, leaf analysis (requires observation)**, `OBS_TISSUE`: the threshold of the excess is 5% or more of the dry
  weight of the leaf [PDF2.p002.q04]; it is confirmed only by an observation, the leaf analysis (PDF2 p2).
- **Nitrogen rate**: nitrogen has to be applied at 10 mM or more for normal growth [PDF2.p061.q03]; the statement comes from a
  comparison of the strawberry Maehyang from no nitrogen to 20 mM. A rate of 10 mM or more is the normal range, and the higher
  the share of the ammonium form, the more severe the toxicity (PDF2 p64, treatments of NO3:NH4 from 100:0 to 0:100).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-dark-green` | mean | undetermined | n/a | n/a | none | C1 |
| C2 | supports | `obs:OBS_SYMPTOM_PATTERN=vigorous-growth` | mean | undetermined | n/a | n/a | none | C2 |
| C3 | supports | `obs:OBS_SYMPTOM_PATTERN=soft-tissue` | mean | undetermined | n/a | n/a | none | C3 |
| C4 | supports | `obs:OBS_SYMPTOM_PATTERN=maturity-delayed` | mean | undetermined | n/a | n/a | none | C4 |
| C5 | supports | `obs:OBS_SYMPTOM_PATTERN=disorders-frequent-under-adverse-environment` | mean | strong | elicited | PDF1.p056.q03 | occurs heavily | C5 |
| C6 | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-tip-soft` | mean | undetermined | n/a | n/a | none | `fruit-quality` |
| C7 | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-storability-low` | mean | undetermined | n/a | n/a | none | `fruit-quality` |
| C8 | supports | `obs:OBS_SYMPTOM_PATTERN=flower-bud-differentiation-delayed` | mean | undetermined | n/a | n/a | none | `generative-growth` |
| C9 | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-drop` | mean | undetermined | n/a | n/a | none | `generative-growth` |
| C10 | supports | `obs:OBS_SYMPTOM_PART=old-lower-leaves & obs:OBS_SYMPTOM_PATTERN=leaves-droop-then-necrosis` | mean | undetermined | n/a | n/a | none | C10 |
| C11 | supports | `obs:OBS_TISSUE=leaf-nitrogen-5-percent-or-more` | mean | undetermined | n/a | n/a | none | C11 |

## Differential

- **Overlapping diagnoses (parallel, no hierarchy)**: nitrogen excess shares its causal axis with excessive vegetative growth
  ([`DX_VEG_OVER`](excessive-vegetative-growth.md)) and with soft fruit ([`DX_SOFT_FRUIT`](soft-fruit.md)). Dark green leaves,
  soft tissue and fruit that is soft at the tip let the three diagnoses be evaluated together (PDF1 p56). They are presented in
  parallel, without a hierarchy.
- **Antagonism and synergy**: nitrogen excess is antagonistic to potassium; the recommended ratio is 1N:1K (PDF3 p5). An
  excessive application of NO3- suppresses the uptake of SO4^2- (sulfur) (PDF2 p10). Under nitrogen excess the link with the
  deficiency diagnoses such as [`DX_S_DEF`](sulfur-deficiency.md) and [`DX_K_DEF`](potassium-deficiency.md) is reviewed.
- **Ground of the evaluation**: the tissue threshold (5% or more in the leaf) and the fertilizer concentration rest on an
  observation (leaf analysis, history of fertilization). As features, only a rise of the EC of the supplied solution and of the
  substrate serves, as a proxy that raises the risk; the branch stands in one place, and the threshold is not defined again.

## Measures

- **Fertilization**: an excessive basal fertilization is to be avoided, rice straw is applied to increase the slow-release
  effect, a magnesium product is sprayed on the leaves, and a calcium fertilizer is applied as a drench [PDF1.p056.q04].

## Limits

- The raw CSV of a farm holds no amount of nitrogen applied; the fertilizer concentration and the tissue content are observations.
- The Korean note "one branch in one place, redefinition of the threshold prohibited" on the EC proxy is rendered literally in
  the section Differential; it does not name the place of the branch.
- Every row stays with observation. No ground record states that a high EC of the supplied solution or of the substrate points to
  an excess of nitrogen, so the proxy named under Conditions has no row, and no feature of a farm evaluates this diagnosis.
- The history of fertilization has no observation id in the registry, so the excessive application of compost, of NK fertilizer
  and of amino acid products [PDF1.p056.q01] and the large amount of ammonium nitrogen [PDF2.p061.q01] stay in the prose.
- The row C10 renders the toxicity of ammonium nitrogen [PDF2.p064.q01], one form of the excess, and not nitrogen as a whole.
