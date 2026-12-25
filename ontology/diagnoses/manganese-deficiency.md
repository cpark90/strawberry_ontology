---
id: DX_MN_DEF
type: diagnosis
title: "Manganese deficiency"
status: draft
aliases: [DGN_MN_DEF]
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
  grounded_in: [NUT_MN]
  consumes: [terms]
---
# Manganese deficiency

## Summary

This diagnosis holds the conditions of manganese deficiency, grounded in the unit of knowledge `NUT_MN` ([`../knowledge/nutrients/micro/Mn.md`](../knowledge/nutrients/micro/Mn.md)). It is a diagnosis by knowledge conditions: it is evaluated when its observations and conditions hold. When manganese is deficient, the symptom appears on the young leaves, which contrasts with magnesium (PDF2 p4). A soil pH of 7.0 or above induces the deficiency (PDF3 p40), and the target of the correction is about 6.5 or below (PDF3 p42).

## Conditions

- **Site of expression (localization by mobility)**: `OBS_SYMPTOM_PART` reads new leaf; requires observation. The symptom starts on the new (upper) leaves, those most recently fully expanded, and moves to the upper and the lower parts (PDF2 p4) (PDF3 p41).
- **Pattern**: `OBS_SYMPTOM_PATTERN` reads interveinal chlorosis; requires observation. The leaf keeps its green and only the areas between the veins turn yellow (interveinal chlorosis, the veins stay green); as it worsens, the yellowed parts become necrotic; small yellow spots appear (PDF2 p4) (PDF3 p41).
- **pH threshold (the pH that induces the deficiency)**: `FT_PH` (pH of the supplied solution) of 7.0 or above (alkaline) induces the deficiency; the target of the correction is about 6.5 or below (PDF3 p40) (PDF3 p42). The soil acidity is 7.0 or above (alkaline) through an excessive application of lime fertilizers, and the concentration of CaCO3 in the irrigation water is high (PDF3 p40).
- **Shortage of fertilization**: the amount of fertilizer applied is insufficient (PDF3 p40).
- **Antagonism**: an excessive amount of phosphate fertilizer, an excessive fertilization with iron, copper and the like, and an excessive application of organic matter (formation of complexes) are conditions of occurrence (PDF3 p40). The uptake of Mn is inhibited when the Ca level, the Mg level or the levels of Cu, Fe and Zn of the growing medium are high; a high level of P, however, promotes the uptake of Mn (PDF2 p53). Mn and Fe are mutually antagonistic (PDF3 p34) (PDF3 p40).
- **Tissue threshold**: `OBS_TISSUE`; requires observation. No ground exists for a criterion of the tissue content (the quantitative criteria of the unit `NUT_MN`). At an observation the content is compared by a leaf analysis, and the threshold value stays undetermined.

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PART=symptom-starts-on-young-leaves` | mean | undetermined | n/a | n/a | none | `young-leaf-symptom` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=interveinal-chlorosis-young-leaves` | mean | undetermined | n/a | n/a | none | `young-leaf-symptom` |
| `C3` | supports | `obs:OBS_SYMPTOM_PATTERN=yellowed-areas-necrotic` | mean | undetermined | n/a | n/a | none | `young-leaf-symptom` |
| `C4` | supports | `obs:OBS_SYMPTOM_PATTERN=small-yellow-spots-on-leaves` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `all:supply-ph.high` | mean | undetermined | n/a | n/a | none | `supply-ph` |

The ground records that state the conditions of the rows: `C1` [PDF2.p004.q22] [PDF3.p041.q01]; `C2` [PDF2.p004.q22] [PDF3.p041.q01]; `C3` [PDF3.p041.q01]; `C4` [PDF2.p004.q22]; `C5` rests on the record `PDF1.p039.q04`, as the section Limits states.

## Mechanism

- **Mobility**: the deficiency of manganese (Mn) is expressed first on the new (upper) leaves, a behavior like that of an immobile element. When manganese is deficient, the symptom appears on the young leaves, which contrasts with magnesium (PDF2 p4).

## Differential

- **Manganese deficiency against iron deficiency (marked important)**: both show interveinal chlorosis of the new leaves and are very similar. Iron deficiency is induced at pH > 6.6 and manganese deficiency at pH ≥ 7.0, and Mn and Fe are mutually antagonistic: an excess of one induces the deficiency of the other. The two are told apart by the pH and by the composition of the antagonistic elements ([`DX_FE_DEF`](iron-deficiency.md)) (PDF3 p34) (PDF3 p40).
- **Principle of the cause of a micronutrient deficiency**: for manganese deficiency, too, an excessive fertilization with the antagonistic elements (Fe, Cu, Zn) is suspected first (PDF2 p58). The ground is the unit [`micronutrient-deficiency-principle.md`](../knowledge/diagnosis-method/stage-disorder-matrix/micronutrient-deficiency-principle.md).

## Measures

- **Fertilization**: MnSO4 is dissolved at 500 g/100 L and sprayed on the leaves (75 to 105 L/ha); as a basal fertilizer MnSO4 is applied to the soil at 0.5 kg/300m (PDF3 p42).
- **Soil and fertilizer**: the soil acidity is corrected to about 6.5 or below, nitrate nitrogen is changed to the ammonium form, and excessive fertilization with iron, calcium and magnesium is avoided (PDF3 p42).

## Limits

- The prose of this diagnosis carries page references; the Korean originals record no ground id for it. The ground ids of the rows were read from the ground records.
- No source gives a criterion of the tissue content of manganese; the threshold value stays undetermined.
- The basal rate of MnSO4 reads 0.5 kg/300m in the original; the unit of area is kept as written (PDF3 p42).
- The condition on pH is headed in the original as a threshold of the pH of the supplied solution or of the substrate, it reads `FT_PH`, and its source speaks of the soil acidity (PDF3 p40); the original does not state how the three relate.
- The original calls the behavior of manganese "like that of an immobile element" and does not class manganese as immobile.
- The row `C5` reads the term `supply-ph.high` of the registry, whose basis is the ground record `PDF1.p039.q04`: from a pH of 7 or above, manganese and iron run short. The head field `sources` of this diagnosis does not hold `PDF1`. The statement on the soil acidity (PDF3 p40) has no ground record.
- The symptoms stay with observation. The shortage of fertilization, the antagonisms and the organic matter (PDF3 p40) (PDF2 p53) have no ground record and therefore no row, and the tissue content has no criterion.
