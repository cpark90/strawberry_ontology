---
id: DX_K_DEF
type: diagnosis
title: "Potassium deficiency"
status: draft
aliases: [DGN_K_DEF]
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
  grounded_in: [NUT_K]
  consumes: [terms]
---
# Potassium deficiency

## Summary

`DX_K_DEF` is the deficiency of potassium. Its threshold conditions are grounded in the unit
[`../knowledge/nutrients/macro/K.md`](../knowledge/nutrients/macro/K.md) (`NUT_K`). The diagnosis rests on knowledge conditions
and is evaluated when its observations and conditions hold. Potassium (K) is a mobile element, so the deficiency appears first on
the old, lower leaves: the margins of the old leaves become necrotic in the form of spots, and the necrosis then spreads
gradually inward (PDF3 p17). A leaf content of 1.5% or more is needed for normal growth in the harvest period (PDF2 p3).

## Conditions

- **Site of the symptom, localization by mobility (requires observation)**, `OBS_SYMPTOM_PART` (old leaf): the symptom starts on
  the old, lower leaves. Potassium is a mobile element; the margins of the old leaves become necrotic in the form of spots, and
  the necrosis then spreads gradually inward (PDF3 p17). The blade of the old leaves browns in the form of spots (PDF3 p25).
- **Pattern of the symptom (requires observation)**, `OBS_SYMPTOM_PATTERN` (necrosis, spots): the tip of the old leaves turns
  yellow, the leaf margin yellows, and it then dies brown, with a look of having been scorched by fire; the symptom has a
  direction, it spreads from the margin inward (PDF2 p3) (PDF3 p24). In another type, a large dark brown spot forms at the
  junction of the petiole and the blade of the lower leaves and then becomes necrotic (PDF2 p3).
- **Sign specific to the strawberry**: sponge fruit, with a soft fruit and a lower quality (PDF2 p69) (PDF1 p58).
- **Shortage of fertilizer and fruit load**: the amount of top dressing in the fruiting period is short, the fruit set is
  excessive, or the uptake by the roots is insufficient (PDF1 p58).
- **Lower uptake at low temperature**, `FT_RT` (root-zone temperature): under management at low temperature the uptake falls
  markedly; it falls the most, together with that of phosphate (PDF2 p18). Low temperature in winter lowers the uptake of K and
  the movement of carbohydrates and leads to sponge fruit, which occurs in quantity on the south face of the ridge (PDF2 p69).
- **Antagonism**: a high Mg, a high Ca, a high NH4-N (above the permitted range of 30 to 40 ppm) and a high Na in the substrate
  suppress the uptake of K (PDF2 p44). K and Mg compete, so a high Mg can cause a deficiency of K (PDF2 p10). The optimal ratio
  is 4K:2Ca:1Mg (PDF3 p5).
- **Tissue content, leaf analysis (requires observation)**, `OBS_TISSUE`: a leaf content below 1.5% K, the lower limit of the
  normal in the harvest period, points toward a deficiency; 1.5% or more is needed for normal growth in the harvest period, and
  the normal content is 0.5 to 3% (PDF2 p3).
- **pH**: no pH-specific threshold induces the deficiency; the sharp fall of the uptake at low temperature is the key
  environmental factor (PDF2 p18) (PDF2 p69).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `obs:OBS_SYMPTOM_PART=old-lower-leaves & obs:OBS_SYMPTOM_PATTERN=leaf-margin-necrosis-in-spots` | mean | undetermined | n/a | n/a | none | `leaf-margin` |
| C2 | supports | `obs:OBS_SYMPTOM_PART=old-lower-leaves & obs:OBS_SYMPTOM_PATTERN=leaf-margin-yellowing-then-scorched-brown` | mean | undetermined | n/a | n/a | none | `leaf-margin` |
| C3 | supports | `obs:OBS_SYMPTOM_PART=old-lower-leaves & obs:OBS_SYMPTOM_PATTERN=leaf-blade-brown-spots` | mean | undetermined | n/a | n/a | none | C3 |
| C4 | supports | `obs:OBS_SYMPTOM_PART=old-lower-leaves & obs:OBS_SYMPTOM_PATTERN=large-dark-brown-spot-at-petiole-junction` | mean | undetermined | n/a | n/a | none | C4 |
| C5 | supports | `obs:OBS_SYMPTOM_PATTERN=sponge-fruit` | mean | undetermined | n/a | n/a | none | C5 |
| C6 | supports | `obs:OBS_NONNUTRIENT=excessive-fruit-load` | mean | undetermined | n/a | n/a | none | C6 |
| C7 | supports | `all:substrate-temp.potassium-uptake-low` | mean | undetermined | n/a | n/a | none | `substrate-temp` |
| C8 | supports | `obs:OBS_TISSUE=potassium-below-1-5-percent-at-harvest` | mean | undetermined | n/a | n/a | none | C8 |

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `substrate-temp.potassium-uptake-low` | `substrate-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | potassium is among the nutrients whose uptake falls most markedly when the cultivation temperature is managed low [PDF2.p018.q02]; the source gives no number and does not name the root zone |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| season | `winter` | higher | elicited | PDF2.p069.q01 | in winter, in protected cultivation |

## Differential

- **Marginal necrosis of potassium deficiency against an excess of EC (salt injury)**: a gray or brown drying of the margins of
  the old leaves also appears through an excess of the substrate EC ([`DX_SALT_INJURY`](salt-injury.md)). Potassium deficiency
  is accompanied by a history of low temperature and of a shortage of top dressing and by the sign of sponge fruit (PDF2 p56).
- **Potassium deficiency against magnesium deficiency**: both appear on the old leaves; potassium shows as necrosis of the
  leaf margin, and magnesium as interveinal chlorosis in the interior of the leaf. A fertilization with a high concentration of
  Mg can induce a deficiency of K, so the balance of K and Mg is reviewed together. The ground stands in the units
  [`K.md`](../knowledge/nutrients/macro/K.md) and [`Mg.md`](../knowledge/nutrients/macro/Mg.md) (PDF2 p10).

## Measures

- **Fertilization**: potassium sulfate (K2SO4) is applied, NK fertilizer is drenched in the fruit-setting period, the amount of
  potassium top dressing is increased, and K is applied at a high concentration after transplanting (PDF1 p58) (PDF3 p25).
- **Soil acidity**: the soil acidity is corrected to about 6.0, weakly acid (PDF3 p25).

## Limits

- The statements of the prose carry page references only. The row C1 renders [PDF3.p017.q04], C2 and C4 [PDF2.p003.q12], C3
  [PDF3.p025.q01], C5 [PDF2.p069.q01], C6 [PDF1.p058.q01], C7 [PDF2.p018.q02] and C8 [PDF2.p003.q14].
- A new ground is added as a unit of knowledge to `grounded_in`.
- The symptoms and the fruit load have no quantitative source and stay with observation, and the low cultivation temperature is a
  word without a number, so no feature of a farm evaluates this diagnosis.
- The record of the content [PDF2.p003.q14] speaks of the dry matter of the plant at harvest, while the prose reads it on the leaf.
- The concentrations of magnesium, calcium, ammonium nitrogen and sodium in the substrate have no quantity in the registry, and
  the history of fertilization has no observation id; both stay in the prose.
