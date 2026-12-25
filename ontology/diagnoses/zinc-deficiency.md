---
id: DX_ZN_DEF
type: diagnosis
title: "Zinc deficiency"
status: draft
aliases: [DGN_ZN_DEF]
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
  grounded_in: [NUT_ZN]
---
# Zinc deficiency

## Summary

`DX_ZN_DEF` is the deficiency of zinc. The diagnosis is based on conditions of knowledge: it is evaluated when its
observations and conditions hold. Its threshold conditions are grounded in the unit
[`../knowledge/nutrients/micro/Zn.md`](../knowledge/nutrients/micro/Zn.md) (`NUT_ZN`). The deficiency of zinc (Zn) is
expressed as dwarfing and malformation of the new (upper) leaves, through the inhibited elongation of the leaf blades and the
internodes and the inhibited formation of IAA, and brown spots on the old leaves accompany it (PDF3 p38). A soil pH of
7.0 or above induces the deficiency (PDF3 p37), and the target of the correction is about 6.5 or below (PDF3 p39).

## Conditions

- **Site of expression (localization)**: `OBS_SYMPTOM_PART` reads dwarfed new leaves and spots on the old leaves; requires
  observation. The symptom starts as dwarfing and malformation of the new (upper) leaves, in a rosette form, and brown spots
  on the old leaves accompany it (PDF3 p38).
- **Pattern**: `OBS_SYMPTOM_PATTERN` reads dwarfing, malformation and spots; requires observation. The elongation of the leaf
  blades and of the internodes is inhibited, so that the leaves spread sideways into a rosette form; the new leaves are
  malformed and dwarfed (the formation of IAA is inhibited); small brown spots appear on the petioles and between the veins
  (on the old leaves); interveinal chlorosis appears; the color of the new leaves is pale and the veins stand out (PDF3 p38)
  (PDF1 p55).
- **pH threshold of the supplied solution or the substrate (the pH that induces the deficiency)**: `FT_PH` (pH of the supplied
  solution). A pH of 7.0 or above induces the deficiency (alkaline, an excess of lime, a high CaCO3); the target of the
  correction is about 6.5 or below, and the availability rises at low pH (PDF3 p37) (PDF3 p39) (PDF2 p5). The soil pH
  is 7.0 or above (alkaline, through an excessive application of lime fertilizers), and the concentration of CaCO3 in the
  irrigation water is high (PDF3 p37).
- **Shortage of fertilization**: an insufficient amount of fertilizer (PDF3 p37).
- **Soil and excessive fertilization**: soil of a high content of organic matter, and an excessive fertilization with Fe, Mn
  and P; a high phosphorus leads to the deficiency of Zn (PDF3 p37) (PDF3 p5).
- **Signal of antagonism**: a high phosphate (P), a high Cu and a high Fe and Mn suppress the uptake of Zn (antagonism of
  the divalent cations) (PDF2 p5) (PDF2 p55) (PDF3 p5) (PDF3 p37). When the P and the Cu of the growing medium are high, the
  uptake of Zn is suppressed (PDF2 p55). The divalent cations Ca, Mn, Cu and Fe are antagonistic, and a high phosphate (P)
  leads to the deficiency of Zn (PDF2 p5) (PDF2 p55) (PDF3 p5).
- **Threshold of the tissue content** (requires observation, `OBS_TISSUE`): the content in the plant is 20 to 100 mg/kg, the
  normal range. No separate quantitative ground exists for a threshold value of the deficiency (PDF2 p5).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_TISSUE=root-zone-phosphorus-high` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_TISSUE=calcium-manganese-copper-or-iron-high` | mean | undetermined | n/a | n/a | none | `C2` |

## Differential

- **Rosette and dwarfing of zinc deficiency against the malformation of boron deficiency**: both show malformed new leaves.
  The mark of Zn is the shortening of the internodes and the rosette (dwarfing); the mark of B is the death and the bending
  of the apex. The group of witches' broom (tufted growth) is a common candidate of the deficiencies of B and of Zn
  (PDF2 p22). The grounds are the units [`Zn.md`](../knowledge/nutrients/micro/Zn.md) and
  [`B.md`](../knowledge/nutrients/micro/B.md) (PDF3 p38) (PDF3 p47).
- **Principle of the cause of a micronutrient deficiency**: an excessive fertilization with phosphate is the representative
  cause of the deficiency of Zn. Before a shortage of fertilization is concluded, an excess of the antagonists P and Cu is
  suspected first (PDF3 p5) (PDF2 p58). The ground is the unit `NUT_ZN` and the unit
  [`micronutrient-deficiency-principle.md`](../knowledge/diagnosis-method/stage-disorder-matrix/micronutrient-deficiency-principle.md).

## Measures

- **Spray**: zinc sulfate (ZnSO4) is sprayed at 400 g per 10 ha; on acid sandy soil a 0.2 to 0.5% solution is sprayed on the
  leaves (PDF3 p39).
- **Drench**: zinc sulfate (36%) is drenched at 3.76 per 100 L, which equals a Zn concentration of 13.90 ppm; the recovery
  follows within 1 to 2 weeks (PDF2 p55).
- **Soil and fertilizer**: the soil pH is corrected to about 6.5 or below, nitrate nitrogen is changed to the ammonium
  form, and the excessive application of lime fertilizers and of phosphate is forbidden (PDF3 p39) (PDF1 p55).

## Limits

- The statements of this diagnosis carry page references; the Korean originals record no ground id for them.
- No source gives a threshold value of the tissue content for the deficiency; only the normal range of 20 to 100 mg/kg is
  given (PDF2 p5).
- The amount of zinc sulfate of the drench reads 3.76 per 100 L in the original, without a unit of mass (PDF2 p55).
- The rate of the spray reads 400 g per 10 ha in the original; the unit of area is kept as written (PDF3 p39).
- The condition on pH is headed in the original as a threshold of the pH of the supplied solution or of the substrate, it
  reads `FT_PH`, and its source speaks of the soil pH (PDF3 p37); the original does not state how the three relate.
- The Korean term rendered as witches' broom is glossed in the original with a word that reads literally as tufted growth
  (PDF2 p22).
- The conditions and the measures are cited to several pages each; the originals do not assign each statement to one page.
- A new ground is added as a unit of knowledge to `grounded_in`.
- Only two conditions have a ground record: `C1` renders [PDF3.p005.q07], and `C2` renders [PDF2.p005.q14] and
  [PDF2.p005.q15]. The symptoms (PDF3 p38) (PDF1 p55), the soil pH of 7.0 or above and the shortage of fertilization (PDF3
  p37) and the antagonism in the growing medium (PDF2 p55) have no ground record and therefore no row.
- No sensor reads this diagnosis: the pH of 7.0 or above stands in no ground record of zinc, so no term holds it. The record
  on a pH of 7 or above [PDF1.p039.q04] names manganese and iron and is not stretched to zinc.
- The record of `C1` speaks of the phosphorus concentration of the root zone, and that of `C2` of an antagonism in the
  uptake. The registry of features holds no item for an analysis of the growing medium; both rows name `OBS_TISSUE`, the
  nearest item.
