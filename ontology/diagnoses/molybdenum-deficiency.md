---
id: DX_MO_DEF
type: diagnosis
title: "Molybdenum deficiency"
status: draft
aliases: [DGN_MO_DEF]
sources: [PDF1, PDF2]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [NUT_MO]
  consumes: [terms]
---
# Molybdenum deficiency

## Summary

`DX_MO_DEF` is the deficiency of molybdenum. Its threshold conditions are grounded in the unit
[`../knowledge/nutrients/micro/Mo.md`](../knowledge/nutrients/micro/Mo.md) (`NUT_MO`). The diagnosis rests on knowledge
conditions and is evaluated when its observations and conditions hold. Molybdenum (Mo) is a mobile element, so the deficiency
appears first on the old, lower leaves: because the element moves well, the symptom appears on the old leaves, from spots to a
yellowish green (PDF2 p5). Its behavior with pH is the opposite of that of the other micronutrients: the deficiency appears in
acid soil (PDF2 p4 to p5).

## Conditions

- **Site of the symptom, localization by mobility (requires observation)**, `OBS_SYMPTOM_PART` (old leaf): the symptom starts on
  the old, lower leaves. Molybdenum is a mobile element; because it moves well, the symptom appears on the old leaves, from spots
  to a yellowish green (PDF2 p5).
- **Pattern of the symptom (requires observation)**, `OBS_SYMPTOM_PATTERN` (spots, chlorosis, deformation): spots on the old
  leaves, then a yellowish green; when severe, the margins of the expanded leaves roll upward, and the leaves deform into a whip
  shape (whiptail) or a cup shape (PDF2 p5).
- **pH of the supplied solution or of the substrate, the pH that induces the deficiency (opposite behavior, important)**, `FT_PH`
  (pH of the supplied solution): the deficiency is induced at a pH of 5.4 or below (acid) and occurs in acid soil, the exact
  opposite of the other micronutrients, whose deficiency occurs at a high pH (PDF2 p4 to p5) (PDF2 p54). When the pH of the
  substrate falls to 5.4 or below, the availability of Mo in the soil decreases and the uptake decreases (PDF2 p54). The
  correction raises the pH to 5.4 or above (PDF2 p54).
- **Antagonism**: a high S and a high Cu in the substrate suppress the uptake of Mo (PDF2 p54).
- **Tissue content, leaf analysis (requires observation)**, `OBS_TISSUE`: molybdenum is the essential element that is required
  in the smallest amount (a content of about 1 mg/kg or less). No separate quantitative ground exists for a threshold of the
  deficiency (PDF2 p5).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `obs:OBS_SYMPTOM_PART=old-lower-leaves & obs:OBS_SYMPTOM_PATTERN=spots-turning-yellowish-green` | mean | undetermined | n/a | n/a | none | C1 |
| C2 | supports | `obs:OBS_SYMPTOM_PATTERN=leaf-margins-rolled-upward-whiptail-or-cup` | mean | undetermined | n/a | n/a | none | C2 |
| C3 | supports | `all:supply-ph.molybdenum-low` | mean | undetermined | n/a | n/a | none | `supply-ph` |

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `supply-ph.molybdenum-low` | `supply-ph` | left | n/a | n/a | undetermined | 5.4 | source | PDF2.p054.q02 | the source checks whether the pH of the substrate is 5.4 or above and raises it when it is lower; the feature reads the supplied solution |

## Differential

- **Opposite direction of pH (important)**: the deficiencies of the other 10 elements are induced mostly in alkaline conditions
  (high pH) or at a specific threshold, and only the deficiency of Mo is induced in acid conditions (pH ≤ 5.4). A yellowish
  green of the old leaves and a whiptail deformation in an acid substrate make molybdenum deficiency the first candidate
  (PDF2 p5).
- **Whiptail of molybdenum deficiency against leaf curl** ([`DX_LEAF_CURL`](leaf-curl.md)): the rolling of the leaf margins also
  appears as the leaf curl of acid conditions with an excess of nitrogen (PDF1 p68). Molybdenum deficiency is accompanied by
  spots and a yellowish green on the old leaves (PDF2 p5).

## Measures

- **Drench**: ammonium molybdate ((NH4)6Mo7O24·4H2O, 54% Mo) at 20.20 per 100 L, or sodium molybdate (Na2MoO4·2H2O, 38% Mo) at
  14.29 per 100 L, is applied as a drench (PDF2 p54).
- **pH**: when the pH of the substrate is below 5.4, a measure that raises the pH is taken, the opposite direction to the other
  micronutrients (PDF2 p54).

## Limits

- No separate quantitative ground exists for a tissue threshold of the deficiency; the source gives only the content of about
  1 mg/kg or less (PDF2 p5).
- The amounts of ammonium molybdate and of sodium molybdate per 100 L for the drench carry no unit (PDF2 p54).
- The statements of the prose carry page references only. The rows C1 and C2 render [PDF2.p005.q06], and the row C3 renders
  [PDF2.p004.q25] and [PDF2.p054.q02].
- A new ground is added as a unit of knowledge to `grounded_in`.
- The symptoms on the old leaves have no quantitative source and stay with observation.
- The term `supply-ph.molybdenum-low` rests on a statement about the pH of the substrate, and its feature is the pH of the
  supplied solution, a proxy. The record names 5.4 as the pH from which no measure is needed, so 5.4 is the point of zero
  membership; the source gives no pH at which the membership is full, and that breakpoint is undetermined.
- A high sulfur and a high copper concentration of the substrate have no ground record and no quantity, so no row reads them.
