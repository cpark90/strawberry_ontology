---
id: DX_MG_DEF
type: diagnosis
title: "Magnesium deficiency"
status: draft
aliases: [DGN_MG_DEF]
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
  grounded_in: [NUT_MG]
  consumes: [terms]
---
# Magnesium deficiency

## Summary

This diagnosis holds the conditions of magnesium deficiency, grounded in the unit of knowledge `NUT_MG` ([`../knowledge/nutrients/macro/Mg.md`](../knowledge/nutrients/macro/Mg.md)). It is a diagnosis by knowledge conditions: it is evaluated when its observations and conditions hold. The first symptom occurs on the old leaves and moves to the upper part (PDF3 p32). The deficiency occurs at a pH of 5.5 or below (PDF1 p69), and the minimum critical value of the leaf content for harvest is 0.3% (PDF2 p3).

## Conditions

- **Site of expression (localization by mobility)**: `OBS_SYMPTOM_PART` reads old leaf; requires observation. The symptom starts on the old (lower) leaves and moves to the upper part: the first symptom occurs on the old leaves and moves to the upper part (PDF3 p32); interveinal chlorosis of the old leaves (PDF3 p17).
- **Pattern**: `OBS_SYMPTOM_PATTERN` reads interveinal chlorosis; requires observation. The old leaves show interveinal chlorosis: the areas between the veins yellow in long stretches while the veins stay comparatively green; in severe cases the tissue whitens and crumbles and brown spots form; the leaves are stiff and the veins twist (PDF2 p3) (PDF3 p17) (PDF3 p32).
- **Symptom specific to the strawberry**: requires observation. Soft fruit and white-tip fruit increase (PDF1 p69).
- **pH threshold (the pH that induces the deficiency)**: `FT_PH` (pH of the supplied solution) of 5.5 or below (acid) brings the deficiency; the target of the correction is about 6.0 or above (PDF1 p69) (PDF3 p31) (PDF3 p33). In acid soil (a low pH) the uptake rate falls, because the Al concentration rises and the uptake of Mg falls (PDF3 p31).
- **Water**: excess moisture, which suppresses transpiration, and a shortage of soil water are conditions of occurrence (PDF3 p31).
- **Antagonism**: a high level of potassium (K) and a high level of NH4 compete in uptake and bring magnesium deficiency; K and Mg compete, so a high level of K lowers Mg; Mn also competes with Mg; the optimal ratio is 4K : 2Ca : 1Mg (PDF3 p31) (PDF3 p5) (PDF2 p10). The fertilization of the growing medium with N, P and K can bring magnesium deficiency, and a high level of potassium lowers the uptake of Mg (PDF2 p10).
- **Correction of the acidity without dolomitic lime**: the acidity was corrected without dolomitic magnesia lime (CaMg(CO3)2) mixed in (PDF2 p48).
- **Growth stage**: the deficiency deepens at the peak of fruit enlargement and under an excessive fruit load, and it occurs often in the low-temperature period from December to February (PDF1 p69).
- **Tissue threshold**: `OBS_TISSUE`; requires observation (leaf analysis). The minimum critical value for harvest is 0.3% (normal 0.2 to 0.8%); a leaf Mg content below 0.3% points in the direction of deficiency (PDF2 p3).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PART=symptom-starts-on-old-leaves` | mean | undetermined | n/a | n/a | none | `old-leaf-symptom` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=interveinal-chlorosis-old-leaves` | mean | undetermined | n/a | n/a | none | `old-leaf-symptom` |
| `C3` | supports | `obs:OBS_SYMPTOM_PATTERN=whitened-and-crumbling-tissue` | mean | undetermined | n/a | n/a | none | `old-leaf-symptom` |
| `C4` | supports | `obs:OBS_SYMPTOM_PATTERN=brown-spots-between-veins` | mean | undetermined | n/a | n/a | none | `old-leaf-symptom` |
| `C5` | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-stiff-with-twisted-veins` | mean | undetermined | n/a | n/a | none | `C5` |
| `C6` | supports | `obs:OBS_SYMPTOM_PATTERN=soft-and-white-tip-fruit` | mean | undetermined | n/a | n/a | none | `C6` |
| `C7` | supports | `all:supply-ph.low` | mean | undetermined | n/a | n/a | none | `supply-ph` |
| `C8` | supports | `all:substrate-water.magnesium-shortage` | mean | undetermined | n/a | n/a | none | `substrate-water` |
| `C9` | supports | `obs:OBS_TISSUE=potassium-high` | mean | strong | elicited | PDF2.p010.q01 | in most crops | `C9` |
| `C10` | supports | `obs:OBS_NONNUTRIENT=nitrogen-phosphorus-potassium-fertilization` | mean | undetermined | n/a | n/a | none | `C10` |
| `C11` | supports | `obs:OBS_NONNUTRIENT=acidity-corrected-without-dolomitic-lime` | mean | undetermined | n/a | n/a | none | `C11` |
| `C12` | supports | `obs:OBS_NONNUTRIENT=excessive-fruit-load` | mean | undetermined | n/a | n/a | none | `C12` |
| `C13` | supports | `obs:OBS_TISSUE=magnesium-below-0-3-percent` | mean | undetermined | n/a | n/a | none | `C13` |

The ground records that state the conditions of the rows: `C1` [PDF3.p032.q01]; `C2` [PDF2.p003.q18] [PDF3.p017.q05] [PDF3.p032.q01]; `C3` [PDF2.p003.q18]; `C4` [PDF2.p003.q19]; `C5` [PDF3.p032.q01]; `C6` [PDF1.p069.q01]; `C7` [PDF1.p069.q02] [PDF2.p032.q02] [PDF3.p031.q01]; `C8` [PDF3.p031.q01]; `C9` [PDF2.p010.q01] [PDF3.p031.q02]; `C10` [PDF2.p010.q02]; `C11` [PDF2.p048.q01]; `C12` [PDF1.p069.q01]; `C13` [PDF2.p003.q22].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `substrate-water.magnesium-shortage` | `substrate-water` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a shortage of soil water; the source gives no number |

## Mechanism

- **Mobility**: magnesium (Mg) is a mobile element, so its deficiency is expressed first on the old (lower) leaves and moves to the upper part (PDF3 p32).

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| season | winter | higher | elicited | PDF1.p069.q02 | occurs much in the low-temperature period from December to February |
| stage | fruiting | higher | elicited | PDF1.p069.q01 | occurs at the peak of fruit enlargement |

## Differential

- **Magnesium deficiency against nitrogen deficiency, by the veins (marked important)**: both are expressed on the old leaves. When the veins stay green and only the leaf blade shows interveinal chlorosis, it is magnesium deficiency; when the whole leaf yellows together with the veins, it is nitrogen deficiency ([`DX_N_DEF`](nitrogen-deficiency.md)) (PDF2 p56) (PDF2 p60).
- **Magnesium deficiency against potassium deficiency**: both are expressed on the old leaves, but magnesium deficiency shows interveinal chlorosis (the inner part) and potassium deficiency shows necrosis of the leaf margin (the edge). K and Mg are mutually antagonistic, so an excess of one induces the deficiency of the other; the balance of the two is examined together (PDF2 p10).

## Measures

- **Basal fertilizer and topdressing**: magnesia lime (dolomite) is applied as basal fertilizer, and a fertilizer that contains magnesia is applied as topdressing in the fruiting period (PDF1 p61) (PDF1 p69).
- **Emergency treatment**: 1% magnesium sulfate (MgSO4) is sprayed on the leaves as an emergency treatment (1 to 2%, 3 to 5 times a week) (PDF2 p3) (PDF3 p33).
- **Soil and fertilizer**: the soil acidity is corrected to about 6.0 or above (slightly acid), and excessive fertilization with calcium and potassium is avoided, to avoid antagonism (PDF3 p33).

## Limits

- The prose of this diagnosis carries page references; the Korean originals record no ground id for it. The ground ids of the rows were read from the ground records.
- The condition on pH is headed in the original as a threshold of the pH of the supplied solution or of the substrate, it reads `FT_PH`, and its sources speak of the soil pH (PDF1 p69) (PDF3 p31); the original does not state how the three relate.
- The term rendered as white-tip fruit reads literally as a fruit with a white, powdery tip (PDF1 p69).
- The condition on the correction of the acidity without dolomitic lime (PDF2 p48) is a fragment in the original; it is translated literally.
- The shortage of soil water has no quantitative source: its term has the shape `word` and is not evaluated. The symptoms, the antagonism of potassium, the history and the tissue content stay with observation.
- The excess moisture that suppresses transpiration [PDF3.p031.q01] has no row, because the record does not state whether it means the air or the growing medium. The levels of NH4 and of Mn, which compete with Mg [PDF3.p031.q02], have no quantity in the registry of terms.
- The strength of `C9` rests on the words "in most crops", which the source says of the fall of the magnesium uptake as the potassium uptake rises [PDF2.p010.q01]; it speaks of crops in general and not of the strawberry alone.
- The registry of features holds no observation item for the history of fertilization, irrigation, cropping and harvest. The rows on that history name `OBS_NONNUTRIENT`, whose question on an unusual treatment is the nearest item.
