---
type: rule
title: "Cross-signal and state branches"
status: draft
relations:
  consumes: [features]
  related_to: [rules/decision-tree, extended-diagnosis-branches, diagnosis-pipeline]
---
# Cross-signal and state branches

This rule adds three kinds of diagnostic branch: the state signals that [`decision-tree.md`](decision-tree.md) (crisp) and the
rows of the diagnoses that [`graded-evidence.md`](graded-evidence.md) evaluates (graded) do not yet use, the crossings and
mismatches between features, and the observation gates. Every branch is a non-exclusive companion evaluation: it does not change
the order or the decisions of the decision tree (R1 to R6), and it commits no mass in the graded computation until a row of a
diagnosis holds it with a strength and an origin. A threshold is written as a gap with a soft band, not as a single value; a
separation line that was observed in the benchmark data and is read in no source has the origin `assumed`. A branch without
quantitative ground stays "requires observation".

The feature ids are defined in the registry [`../entities/features.md`](../entities/features.md). The rule consumes `FT_RWC`,
`FT_CO2`, `FT_DLEAF`, `FT_DCROWN`, `FT_EC_SUPPLY`, `FT_REC`, `FT_PH`, `FT_RT`, `FT_NIGHTTEMP`, `FT_RH`, `FT_DIF`, the actuator
features (`FT_FCU_FAN`, `FT_CURTAIN`, `FT_CO2_SUPPLY` and the others) and `OBS_TISSUE`.

## 1. Unused state signals

The signals of this section are in the raw CSV of a farm and are verifiable at once.

| Signal | Branch (soft) | Diagnosis (companion) | Ground |
|---|---|---|---|
| `FT_RWC` high (over-wet) | Water content in the over-wet range (soft, observation; no separation line) | Raised risk of phytophthora (`DX_PHYTOPHTHORA`), crown rot (`DX_CROWN_ROT`) and root-zone disorder (`DX_ROOT_POOR`) | Over-wetting and insufficient ventilation (PDF1 p90); (PDF1 p85) |
| `FT_RWC` low (water shortage) | Water content in the deficient range (soft, observation; no separation line) | Raised risk of white-tip fruit and deformed fruit (`DX_DEFORM`) and of hard fruit (`DX_HARD_FRUIT`) | (PDF1 p72); (PDF1 p76) |
| `FT_CO2` low and sustained | Range that limits photosynthesis (soft, observation; the data show no sharp drop) | Reinforces low sugar (`DX_LOW_SUGAR`), poor color (`DX_POOR_COLOR`) and stagnant growth | Low CO2 leads to a shortage of photosynthates; CO2 management (PDF1 p11); (PDF1 p24) |
| `FT_DLEAF` about 0 (the new leaves stop) | Leaf emergence stopped (separation line `FT_DLEAF` about 0: core 0.00, soft band ≤ 0.25) | Growth arrest (`DX_GROWTH_ARREST`, the simji phenomenon) and root-zone disorder | The emergence of new leaves stops [PDF1.p066.q07] (PDF1 p66) |
| `FT_DCROWN` < 0 (the crown shrinks) | Decrease of the crown diameter (separation line `FT_DCROWN` < −1.0: soft band −1.9 to −0.5) | Plant fatigue that leads to insufficient vegetative growth (`DX_VEG_UNDER`), and decline of root vigor | Plant fatigue (`PHY_PLANT_FATIGUE`); root disorder (PDF1 p80) |

## 2. Cross and mismatch branches

A mismatch between the control effort or the supplied value and the state that is reached is taken as a signal. These branches
are strong for causal diagnosis: they support the diagnosis of the cause.

- **Heating failure (confirms the cause of `DX_COLD`)**: when the heating actuators (`FT_FCU_*`) signal operation and `FT_RT` or
  `FT_NIGHTTEMP` is still low, the heating is insufficient; the data then support the cause of cold injury through heating
  failure, against the night management temperature (PDF1 p2) (PDF1 p16). Observed: a high FCU operation of 45 to 90 together
  with a low `FT_RT` of about 6.5 holds only for the cold injury of rule R1.
- **Insufficient ventilation (raised risk of disease)**: when the ventilation and circulation actuators (`FT_FCU_FAN`,
  `FT_CIRC_FAN`, `FT_CURTAIN`) run and `FT_RH` is still humid, the excess moisture is not removed, and the risk of gray mold
  (`DX_GRAY_MOLD`), phytophthora and crown rot rises; ventilation and over-wetting (PDF1 p88).
- **Mismatch of supply EC and substrate EC (salt accumulation)**: when `FT_EC_SUPPLY` (the supplied solution) is normal and
  `FT_REC` (the substrate) shows a high EC, salts accumulate and the drainage is poor, which leads to salt injury
  (`DX_SALT_INJURY`) and root-zone disorder (`DX_ROOT_POOR`) (PDF1 p27) (PDF1 p39); the registry of features states that the
  supply value differs from the substrate value. The separation line is about `FT_REC` > `FT_EC_SUPPLY`: accumulation means that
  the substrate exceeds the supply, with the boundary at a gap of +0.1.
- **Deviation of the pH of the supplied solution (uptake disorder)**: when `FT_PH` deviates, the pH gate gives an uptake disorder
  of the elements; this branch consumes the pH rule of [`nutrient-localization.md`](nutrient-localization.md).
- **Deviation of the antagonism ratio (observation)**: when K:Ca:Mg of `OBS_TISSUE` departs from the balance of about 4:2:1, an
  antagonistic deficiency and nutrient imbalance (`DX_NUTRIENT_IMBALANCE`) follow; this branch requires observation, a tissue
  analysis (PDF3 p5).

## 3. Observation gates as first-class branch inputs

The knowledge diagnoses that the feature classifier cannot separate (diseases, pests, physiological disorders, elements) branch
on observation signals. The `OBS_*` items below are first-class inputs of their layers; they are defined in the section on
observation items of [`../entities/features.md`](../entities/features.md).

- **`OBS_SYMPTOM_PART`** (the part where the symptom appears): the top branch of the mobility localization, old leaves for the
  mobile elements and new leaves for the immobile elements. It is the main branching axis of the 18 element diagnoses
  ([`nutrient-localization.md`](nutrient-localization.md)) (PDF3 p6).
- **`OBS_SYMPTOM_PATTERN`** (the pattern of the symptom): the generation of candidates from symptom to cause
  ([`symptom-cause-mapping.md`](symptom-cause-mapping.md)).
- **`OBS_ROOT`**: the gate of root-zone disorder (`DX_ROOT_POOR`, `DX_PHYTOPHTHORA`, `DX_WILT`).
- **`OBS_SPRAY_HISTORY` and `OBS_NONNUTRIENT`**: the exclusion of chemical injury and of non-nutrient causes
  ([`differential-exclusion.md`](differential-exclusion.md), `DX_CHEMICAL_INJURY`).
- **`OBS_TISSUE`**: the quantitative confirmation of the deficiency or the excess of an element, by the tissue thresholds (PDF2).
- **`OBS_PEST`**: the confirmation of a pest.

## 4. Branches on temporal and spatial structure

These branches are introduced in stages.

- **Day-night difference**: `FT_DIF` (= `FT_DAYTEMP − FT_NIGHTTEMP`, defined among the derived environment values of the registry
  of features). A difference narrowed by a high night temperature leads to overgrowth (`DX_VEG_OVER`); low humidity by day with
  high humidity by night leads to powdery mildew (`DX_POWDERY`), a condition that
  [`diurnal-conditions.md`](diurnal-conditions.md) states by phase. The feature is registered as the quantity
  `day-night-difference` of [`../entities/terms.md`](../entities/terms.md) and is partly used.
- **Late sharp change (slope)**: a sharp rise of `FT_RH` or `FT_REC` in the latter part of the period marks a transition to gray
  mold and phytophthora; the mean does not catch it.
- **Variance between zones**: the variance of `FT_REC`, of the temperature and of `FT_RWC` over the zones Z1 to Z4 is the gate
  between a local and a systemic condition: a large variance means a local affected part, a small variance a systemic condition.

## Limits

- The late slope and the variance between zones of section 4 are introduced in stages after the raw time series and the raw data
  per zone are secured. At present they stay as observation and as open items, so that no signal is lost silently. At their
  introduction the thresholds are written as a gap with a soft band; their values are undetermined.
- Most thresholds of the state quantities of sections 1 and 2 (the lines for over-wet, for deficient and for a mismatch) rest on
  qualitative statements of the knowledge base, so they start as soft bands with observation alongside.
- The four separation lines with numbers (`FT_DCROWN`, `FT_DLEAF`, the EC mismatch and the heating mismatch) are values observed
  in a sample data set of 35 farms. No source states them, and they are not a general benchmark: each has the origin `assumed`
  and enters no term and no row of a diagnosis as a number of a source.
- For `FT_RWC` and `FT_CO2` the data give no separation line. They stay soft and under observation; no threshold is invented.
- The observed values of the heating mismatch (45 to 90 for the FCU, about 6.5 for `FT_RT`) and the bounds of the
  separation lines stand without a unit in the Korean original of this rule.
- The name simji phenomenon is the romanized term of the source (PDF1 p66); its established English name is undetermined.
- The name white-tip fruit renders a term of the source (PDF1 p72); its established English name is undetermined.
