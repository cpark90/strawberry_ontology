---
id: DX_N_DEF
type: diagnosis
title: "Nitrogen deficiency"
status: draft
aliases: [DGN_N_DEF]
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
  consumes: [terms]
---
# Nitrogen deficiency

## Summary

`DX_N_DEF` is the deficiency of nitrogen. Its threshold conditions are grounded in the unit
[`../knowledge/nutrients/macro/N.md`](../knowledge/nutrients/macro/N.md) (`NUT_N`). The diagnosis rests on knowledge conditions
and is evaluated when its observations and conditions hold. Nitrogen (N) is a mobile element, so the deficiency appears first on
the old, lower leaves: when nitrogen is short, it moves from the lower leaves to the new leaves above, so the deficiency occurs
first on the lower leaves [PDF2.p002.q01]. The normal leaf of the strawberry holds 1.5 to 3.0% N of its dry weight (PDF2 p2).

## Conditions

- **Site of the symptom, localization by mobility (requires observation)**, `OBS_SYMPTOM_PART` (old leaf): the symptom starts on
  the old, lower leaves. Nitrogen is a mobile element: it is moved again from the old leaves to the new leaves, and the old
  leaves yellow first [PDF2.p002.q01]. Nitrogen deficiency shows as the yellowing of the old leaves [PDF3.p017.q01]. The early
  symptom of nitrogen deficiency stands on the lowest old leaves (PDF2 p16). As the deficiency advances, the lower leaves drop
  (PDF2 p16).
- **Pattern of the symptom (requires observation)**, `OBS_SYMPTOM_PATTERN` (chlorosis): the lower leaves are a paler green than
  the new leaves, then yellow (chlorosis) from the tip, then become necrotic and drop. Some strawberry cultivars turn red (the
  calyx turns red) (PDF2 p2) (PDF2 p16) (PDF3 p20).
- **Signs specific to the strawberry**: poor elongation of the flower cluster and small fruit (PDF1 p56); poor growth, thin
  stems, and poor flowering and flower set (PDF2 p2) (PDF2 p16).
- **Shortage and loss of fertilizer**: the amount of fertilizer is short, or the fertilizer is lost by leaching, volatilization
  and erosion (PDF3 p19).
- **Uptake and fruit load**: the uptake by the roots is insufficient, or the fruit set is excessive or occurs all at one time
  (PDF1 p56).
- **Lower uptake at low temperature**, `FT_RT` (root-zone temperature): when the cultivation temperature is low, the uptake of
  nitrate nitrogen (NO3-N) decreases (PDF2 p18).
- **Antagonism**: an excessive application of potassium (K) lowers the uptake through the antagonism of N and K; the recommended
  ratio is 1N:1K (PDF3 p5).
- **Tissue content, leaf analysis (requires observation)**, `OBS_TISSUE`: a leaf content below 1.5% N points toward a
  deficiency; the normal leaf of the strawberry holds 1.5 to 3.0% N of its dry weight (PDF2 p2).
- **pH**: no pH-specific threshold induces the deficiency; nitrogen is governed by the conditions of fertilization and uptake,
  not by pH. The uptake falls at low temperature (PDF2 p18).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `obs:OBS_SYMPTOM_PART=old-lower-leaves & obs:OBS_SYMPTOM_PATTERN=leaf-yellowing` | mean | undetermined | n/a | n/a | none | `lower-leaf-color` |
| C2 | supports | `obs:OBS_SYMPTOM_PART=old-lower-leaves & obs:OBS_SYMPTOM_PATTERN=leaf-yellowing-from-tip-then-necrosis` | mean | undetermined | n/a | n/a | none | `lower-leaf-color` |
| C3 | supports | `obs:OBS_SYMPTOM_PATTERN=lower-leaves-paler-green-than-new-leaves` | mean | undetermined | n/a | n/a | none | `lower-leaf-color` |
| C4 | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-red` | mean | undetermined | n/a | n/a | none | `reddening` |
| C5 | supports | `obs:OBS_SYMPTOM_PATTERN=calyx-red` | mean | undetermined | n/a | n/a | none | `reddening` |
| C6 | supports | `obs:OBS_SYMPTOM_PATTERN=poor-growth` | mean | undetermined | n/a | n/a | none | C6 |
| C7 | supports | `obs:OBS_SYMPTOM_PATTERN=growth-disorders-frequent` | mean | strong | elicited | PDF1.p056.q06 | occurs heavily | C7 |
| C8 | supports | `obs:OBS_SYMPTOM_PATTERN=poor-flowering-and-flower-set` | mean | strong | elicited | PDF2.p002.q13 | generally | C8 |
| C9 | supports | `obs:OBS_SYMPTOM_PATTERN=poor-flower-cluster-elongation-and-small-fruit` | mean | undetermined | n/a | n/a | none | C9 |
| C10 | supports | `obs:OBS_SYMPTOM_PATTERN=stem-thin` | mean | undetermined | n/a | n/a | none | `stem` |
| C11 | supports | `obs:OBS_SYMPTOM_PATTERN=stem-thick-and-hard` | mean | undetermined | n/a | n/a | none | `stem` |
| C12 | supports | `obs:OBS_NONNUTRIENT=excessive-fruit-load` | mean | undetermined | n/a | n/a | none | `fruit-load` |
| C13 | supports | `obs:OBS_NONNUTRIENT=fruit-set-all-at-one-time` | mean | undetermined | n/a | n/a | none | `fruit-load` |
| C14 | supports | `all:substrate-temp.nitrogen-uptake-low` | mean | undetermined | n/a | n/a | none | `substrate-temp` |

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `substrate-temp.nitrogen-uptake-low` | `substrate-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | the uptake of nitrate nitrogen falls when the cultivation temperature is managed low [PDF2.p018.q03]; the source gives no number and does not name the root zone |

## Differential

- **Nitrogen deficiency against a disease**: nitrogen deficiency is not accompanied by wilting. Yellowing together with wilting
  makes a disease or a pest the first suspect. The ground stands in the units under
  [`../knowledge/nutrients/`](../knowledge/nutrients/README.md) and in the diagnosis method (PDF2 p60).
- **Nitrogen deficiency against magnesium deficiency, by the veins**: when the veins of the old leaves yellow together with the
  blade, the cause is nitrogen deficiency; when the veins stay green and only the blade yellows between the veins, the cause is
  magnesium deficiency ([`DX_MG_DEF`](magnesium-deficiency.md)) (PDF2 p56) (PDF2 p60).

## Measures

- **Fertilization**: the amount of fertilizer and the number of applications are increased (PDF3 p17).
- **Strawberry**: NK fertilizer is drenched as top dressing, fermented amino acid liquid fertilizer is drenched and sprayed on
  the leaves, and the soil is plowed deeply after a proper amount of compost is applied (PDF1 p56).

## Limits

- Apart from two ground ids, the statements of the prose carry page references only. The row C1 renders [PDF2.p002.q14] and
  [PDF3.p017.q01], C2 and C4 [PDF2.p002.q14], C3 and C10 [PDF2.p016.q07], C5 and C11 [PDF3.p020.q01], C6 [PDF2.p002.q13],
  [PDF1.p056.q06] and [PDF3.p020.q01], C7 and C9 [PDF1.p056.q06], C8 [PDF2.p002.q13], C12 and C13 [PDF1.p056.q07] and C14
  [PDF2.p018.q03].
- A new ground is added as a unit of knowledge to `grounded_in`.
- The symptoms and the fruit load have no quantitative source and stay with observation, and the low cultivation temperature is a
  word without a number, so no feature of a farm evaluates this diagnosis.
- The record of the leaf content [PDF2.p002.q16] gives 1.5 to 3.0% as the content of normally growing leaves. It states no
  threshold of the deficiency, so the reading of a content below 1.5% under Conditions has no row.
- The sources disagree on the stem: one states that it becomes thin [PDF2.p016.q07], the other that it becomes thick and hard
  [PDF3.p020.q01]. Both rows stand side by side in one group.
- The history of fertilization has no observation id in the registry, so the shortage of fertilizer, the loss of fertilizer and
  the excess of potassium stay in the prose.
