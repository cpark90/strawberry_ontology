---
type: rule
title: "Mobility and pH localization filter"
status: draft
relations:
  consumes: [features]
  related_to: [rules/decision-tree, extended-diagnosis-branches]
---
# Mobility and pH localization filter

The features are referred to by their ids, which are defined in the registry
[`../entities/features.md`](../entities/features.md). The ground of this rule is the units under
[`../knowledge/diagnosis-method/inspection-protocol/`](../knowledge/diagnosis-method/inspection-protocol/README.md) (PDF3 p6),
the units under `../knowledge/nutrients/` and [`../knowledge/substrate/ph.md`](../knowledge/substrate/ph.md) (PDF2 p12)
(PDF1 p39). The rule consumes `OBS_SYMPTOM_PART` and `FT_PH`.

## 0. Role

This rule is a filter that narrows the candidates; it does not confirm. It narrows the set of candidate deficiencies and excesses
of elements that [`symptom-cause-mapping.md`](symptom-cause-mapping.md) made, by half each time, with the mobility of the part
where the symptom appears and with the pH of the substrate and of the supplied solution. It reduces the candidates and hands them
to the downstream differential gate ([`differential-exclusion.md`](differential-exclusion.md)); the priors by growth stage and
season ([`stage-season-prior.md`](stage-season-prior.md)) act on the base rate of each candidate in the graded evidence. It is the first localization rule of the diagnoses of deficiency and excess
of the elements (`DX_*_DEF`, `DX_*_TOX`).

## 1. Input features

- **`OBS_SYMPTOM_PART`**: the part where the symptom appears (old and lower leaves; new leaves, upper leaves and the growing
  point). It is defined in the section on observation items of [`../entities/features.md`](../entities/features.md).
- **`FT_PH`**: the pH of the supplied nutrient solution, the mean per zone of `ph_sensor` of `A_actuator`. It is defined in the
  section on fertigation sensors of [`../entities/features.md`](../entities/features.md). A feature for the pH of the substrate
  is not registered there ([`../knowledge/substrate/ph.md`](../knowledge/substrate/ph.md), on the related features); the pH of
  the supplied solution is used as a proxy.
- **`OBS_TISSUE`** (observation): the tissue content from a leaf analysis. Where it is not judged automatically, the item is
  marked "requires observation".

## 2. Mobility localization

The core principle: the deficiency of a mobile element appears from the old leaves, and the deficiency of an immobile element
from the new leaves
([`inspection-protocol/whole-plant-inspection.md`](../knowledge/diagnosis-method/inspection-protocol/whole-plant-inspection.md))
(PDF3 p6).

| IF `OBS_SYMPTOM_PART` | THEN candidate elements (mobility by part) | Candidate diagnoses | Ground |
|---|---|---|---|
| The symptom starts on the old and lower leaves | Mobile: N, P, K, Mg | `DX_N_DEF`, `DX_P_DEF`, `DX_K_DEF`, `DX_MG_DEF` (and `DX_MO_DEF`, mobile) | [`whole-plant-inspection.md`](../knowledge/diagnosis-method/inspection-protocol/whole-plant-inspection.md) (PDF3 p6) |
| The symptom starts on the new leaves, the upper leaves or the growing point | Immobile: Ca, B, Fe, Mn (and Zn, Cu) | `DX_CA_DEF`, `DX_B_DEF`, `DX_FE_DEF`, `DX_MN_DEF`, `DX_ZN_DEF`, `DX_CU_DEF` | [`whole-plant-inspection.md`](../knowledge/diagnosis-method/inspection-protocol/whole-plant-inspection.md) (PDF3 p6) |

The table below gives the detailed differentiation: the separation inside the group of the mobile elements on the old leaves.
Its ground is
[`nutrient-vs-disease/nitrogen-vs-similar-deficiency.md`](../knowledge/diagnosis-method/nutrient-vs-disease/nitrogen-vs-similar-deficiency.md)
(PDF2 p60) and
[`leaf-symptom-differential.md`](../knowledge/diagnosis-method/nutrient-vs-disease/leaf-symptom-differential.md) (PDF2 p56 to
p57).

| Detail of part and pattern | First suspicion (wording of the source) | Candidate diagnoses |
|---|---|---|
| Both the veins and the blade of the old leaves yellow (yellowing of the whole leaf) | Nitrogen (N) deficiency | `DX_N_DEF` |
| The veins of the lower leaves stay green and only the blade yellows | Magnesium (Mg) deficiency | `DX_MG_DEF` |
| Suppressed elongation with a dark green color (purple old leaves when severe) | Early phosphorus (P) deficiency | `DX_P_DEF` |
| Necrosis in the form of brown spots on the old leaves | Potassium (K) deficiency | `DX_K_DEF` |
| Gray drying and necrosis of the margins of the old leaves | Excess of salts (EC) | `DX_SALT_INJURY` |
| Extreme yellowing and whitening of the new leaves (interveinal) | Iron (Fe) deficiency (new leaves) | `DX_FE_DEF` |
| Yellowing, necrosis and deformation of the growing point and the tips of the new leaves | Calcium (Ca) or boron (B) deficiency, separated by the progress: with Ca the growing point drops off, with B the deformation deepens | `DX_CA_DEF`, `DX_B_DEF` |

## 3. pH localization

The pH of the substrate and of the supplied solution governs the availability of the elements: when the pH rises, the
availability of phosphorus, iron, manganese and boron drops sharply, and molybdenum, on the contrary, becomes deficient under
acid conditions ([`../knowledge/substrate/ph.md`](../knowledge/substrate/ph.md)) (PDF2 p12) (PDF1 p39). The diagnostic use of the
direction agrees with
[`stage-disorder-matrix/micronutrient-deficiency-principle.md`](../knowledge/diagnosis-method/stage-disorder-matrix/micronutrient-deficiency-principle.md)
(PDF2 p58). The table gives the pH that induces the deficiency of each element.

| IF `FT_PH` (supplied solution) or the pH of the substrate | THEN the availability drops sharply: candidate deficiency | Candidate diagnoses | Ground |
|---|---|---|---|
| pH > 6.6 | Uptake disorder of iron (Fe) | `DX_FE_DEF` | [`../knowledge/nutrients/micro/Fe.md`](../knowledge/nutrients/micro/Fe.md) (PDF1 p62); `ph.md` (PDF2 p12) |
| pH ≥ 7.0 | The availability of manganese, zinc, copper and boron drops sharply | `DX_MN_DEF`, `DX_ZN_DEF`, `DX_CU_DEF`, `DX_B_DEF` | [`Mn.md`](../knowledge/nutrients/micro/Mn.md), [`Zn.md`](../knowledge/nutrients/micro/Zn.md), [`Cu.md`](../knowledge/nutrients/micro/Cu.md), [`B.md`](../knowledge/nutrients/micro/B.md) (PDF3 p40) (PDF3 p38) (PDF3 p43) (PDF3 p48); `ph.md`: a rapid disorder at pH ≥ 7 and a shortage of manganese and phosphate at pH ≥ 8 (PDF1 p39) |
| pH ≤ 5.4 (acid; the behavior is the opposite) | Molybdenum (Mo) deficiency | `DX_MO_DEF` | [`Mo.md`](../knowledge/nutrients/micro/Mo.md) (PDF2 p54); `ph.md`: molybdenum is deficient under acid conditions (PDF2 p4 to p5) |
| pH ≤ 5.5 | Reduced uptake of calcium and magnesium (accompanied by leaf curl) | `DX_CA_DEF`, `DX_MG_DEF`, `DX_LEAF_CURL` | [`../knowledge/substrate/ph.md`](../knowledge/substrate/ph.md) (PDF2 p32) |

The principle on the cause of a micronutrient deficiency puts the antagonist first: when a deficiency of a micronutrient (Fe above
all) is observed, it is not concluded to be a shortage of fertilization; an excessive fertilization with the antagonistic
elements (the heavy metals Mn, Cu and Zn) is suspected first. The excess diagnoses of the elements (`DX_MN_TOX`, `DX_CU_TOX`,
`DX_ZN_TOX`) stay as parallel candidates. The ground is
[`stage-disorder-matrix/micronutrient-deficiency-principle.md`](../knowledge/diagnosis-method/stage-disorder-matrix/micronutrient-deficiency-principle.md)
(PDF2 p58).

## 4. Downstream

- **Differential gate**: the gate of [`differential-exclusion.md`](differential-exclusion.md) excludes and differentiates the
  non-nutrient causes (chemical injury, low temperature, disease) for the narrowed candidates.
- **Priors**: a prior by growth stage or by season is a level on the base rate of a diagnosis
  ([`stage-season-prior.md`](stage-season-prior.md)); it orders the candidates in the graded evidence
  ([`graded-evidence.md`](graded-evidence.md)) and confirms none. The evaluation is non-exclusive and the set is open
  ([`diagnosis-pipeline.md`](diagnosis-pipeline.md)).

## Limits

- `FT_PH` is the pH of the supplied solution, at the supply end, and can differ from the measured pH of the substrate (the
  section on fertigation sensors of [`../entities/features.md`](../entities/features.md)). The pH thresholds that induce the
  deficiency of each element (6.6, 7.0, 5.4) are stated for the pH of the substrate; the error of the pH of the supplied solution
  as a proxy is undetermined.
- The quantitative ground of the pH threshold of each element (Fe > 6.6 and the others) is traced to the units under
  `../knowledge/nutrients/micro/` and to the PDF. Whether each of those units holds the source wording of its threshold has not
  been compared; the thresholds are unverified until then.
- In the row pH ≥ 7.0, the four pages of PDF3 stand as one group after the four units, as the Korean original of this rule
  lists them; which page grounds which unit is undetermined. The units `Zn.md` and `B.md` state alkaline soil as a cause of
  deficiency on other pages (PDF3 p37) (PDF3 p46).
