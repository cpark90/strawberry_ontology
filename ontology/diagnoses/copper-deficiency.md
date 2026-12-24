---
id: DX_CU_DEF
type: diagnosis
title: "Copper deficiency"
status: draft
aliases: [DGN_CU_DEF]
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
  grounded_in: [NUT_CU]
---
# Copper deficiency

## Summary

`DX_CU_DEF` is the deficiency of copper. Its conditions are grounded in the unit
[`../knowledge/nutrients/micro/Cu.md`](../knowledge/nutrients/micro/Cu.md) (`NUT_CU`). The deficiency appears as whitening and
twisting of the apex and of the young leaves: whitening appears at the apex, and the young leaves yellow and then twist in a
ring into a screw-shaped coil [PDF2.p004.q05]. The diagnosis rests on knowledge conditions and is evaluated when its
observations and conditions hold. A deficiency appears at a leaf content of 3 ppm copper or less (PDF2 p85).

## Conditions

- **Site of the symptom (requires observation)**, `OBS_SYMPTOM_PART` (apex, new leaf): the symptom starts at the apex and on the
  young leaves; whitening appears at the apex and the young leaves yellow [PDF2.p004.q02] [PDF2.p004.q05].
- **Pattern of the symptom (requires observation)**, `OBS_SYMPTOM_PATTERN` (whitening, twisting): the apex whitens; the young
  leaves yellow and then twist in a ring into a screw-shaped coil [PDF2.p004.q05]; the elongation of the internodes is
  suppressed and the plant takes a bushy form (PDF2 p4) (PDF3 p44).
- **pH of the supplied solution or of the substrate**, `FT_PH`: a soil pH of 7.0 or above (alkaline, through an
  excessive application of lime fertilizer) and a high concentration of CaCO3 in the irrigation water induce the deficiency
  (PDF3 p43). The target of the correction is a pH of about 6.5 or below (PDF3 p45).
- **Insufficient fertilization**: the amount of fertilizer applied is insufficient (PDF3 p43).
- **Antagonism**: a soil with a high content of organic matter and an excessive fertilization with Fe, Mn and P reduce the
  amount of Cu in the plant (PDF3 p43). A high content of Fe, Mn and Zn and a high content of Mo in the substrate suppress the
  uptake of Cu (PDF2 p51). An excess of phosphate acts as an antagonist (PDF1 p57) (PDF3 p5).
- **Tissue content (requires observation)**, `OBS_TISSUE`: the deficiency appears at a leaf content of 3 ppm Cu or less; the
  content in the plant is 1 to 20 mg/kg (PDF2 p85).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=apex-whitening` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=young-leaves-yellow & obs:OBS_SYMPTOM_PATTERN=leaves-twisted-into-spiral` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_TISSUE=copper-3-ppm-or-below` | mean | undetermined | n/a | n/a | none | `C3` |

The ground records that state the rows: `C1` [PDF2.p004.q05]; `C2` [PDF2.p004.q05]; `C3` [PDF2.p085.q04].

## Differential

- **Screw-shaped twisting under deficiency and under toxicity**: spiral twisting appears as a symptom of copper excess as well
  ([`DX_CU_TOX`](copper-toxicity.md)) (PDF1 p65). The deficiency shows whitening of the apex; the excess shows an extreme
  suppression of root elongation together with browning of the tips of the lower leaves (PDF2 p4 against PDF2 p85 and
  PDF2 p87).
- **Cause of a micronutrient deficiency**: for a copper deficiency too, an excess of the antagonistic elements (Fe, Mn, Zn, Mo)
  and an excess of phosphate are suspected first (PDF2 p51); the units under
  [`../knowledge/diagnosis-method/`](../knowledge/diagnosis-method/README.md) state the same principle (PDF2 p58).

## Measures

- **Copper sulfate**: copper sulfate (CuSO4) is applied at 0.5 to 1 kg per 10 a on acid soil and at 2 to 4 kg on soil rich in
  organic matter or on neutral soil (PDF3 p45).
- **Drench**: copper sulfate at 3.70 per 100 L (= 9.36 ppm Cu) or more is prohibited; the leaves are washed after the
  treatment (PDF2 p51).
- **Soil**: the soil pH is corrected to about 6.5 or below, nitrate nitrogen is changed to the ammonium form, and an
  excessive application of lime fertilizer is prohibited (PDF3 p45).

## Limits

- The amount of copper sulfate per 100 L for the drench carries no unit (PDF2 p51).
- The antagonism by phosphate is cited to PDF1 p57 in the conditions of occurrence and to PDF3 p5 in the numeric criteria of
  the merged statements.
- Apart from two ground ids, the statements of the prose list carry page references only.
- All rows stay with observation; the only number is the leaf content of 3 ppm, which needs a leaf analysis [PDF2.p085.q04].
- The soil pH of 7.0 or above, the insufficient fertilization and the antagonism of Fe, Mn, Zn and Mo carry page references only
  and give no row. The records on a high concentration of phosphorus [PDF3.p005.q08] speak of the root zone [PDF3.p005.q07], for
  which the registry holds no quantity.
- The record on the suppressed internodes and the bushy form speaks of cereals [PDF3.p044.q01] and gives no row for the
  strawberry.
