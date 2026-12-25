---
type: rule
title: "Non-nutrient exclusion and differential gate"
status: draft
relations:
  consumes: [features]
  related_to: [rules/decision-tree, extended-diagnosis-branches]
---
# Non-nutrient exclusion and differential gate

The features are referred to by their ids, which are defined in the registry
[`../entities/features.md`](../entities/features.md). The ground of this rule is the units under
[`../knowledge/diagnosis-method/nutrient-vs-disease/`](../knowledge/diagnosis-method/nutrient-vs-disease/README.md) (PDF2 p56 to
p60) and under
[`../knowledge/diagnosis-method/differential-checklist/`](../knowledge/diagnosis-method/differential-checklist/README.md)
(PDF3 p7). The rule consumes `OBS_SPRAY_HISTORY`, `OBS_NONNUTRIENT`, `OBS_ROOT`, `OBS_CROWN_CUT` and `OBS_MICROBE_TEST`.

## 0. Role

This rule is a gate of exclusion and differentiation before a confirmation. Before a nutrient disorder is concluded, the gate
excludes the non-nutrient causes and tells a nutrient disorder from a disease. It does not confirm a candidate: when a
non-nutrient cause is positive, the gate raises the diagnosis of that cause among the candidates and lowers the nutrient
candidates. It does not overwrite them; they stay in parallel. The gate consumes the candidates of the upstream rules
([`symptom-cause-mapping.md`](symptom-cause-mapping.md), [`nutrient-localization.md`](nutrient-localization.md)). A finding of
the gate that is recorded returns to the graded evidence ([`graded-evidence.md`](graded-evidence.md)) as an observation of the
rows that read it; the priors by growth stage and season ([`stage-season-prior.md`](stage-season-prior.md)) act there on the
base rate of each candidate and not on the outcome of this gate.

## 1. Input features

The definitions stand in [`../entities/features.md`](../entities/features.md): the observation items in its section on
observation items, the temperatures in its sections on the environment and on the root zone.

- **`OBS_SPRAY_HISTORY`**: the history of recent sprays of pesticides, growth regulators and herbicides, drift included.
- **`OBS_ROOT`**: the symptoms of the roots (browning, rot, absence of fine roots, decline of vigor).
- **`OBS_SYMPTOM_PATTERN`**: used to judge whether wilting accompanies the symptom.
- **`FT_RT`, `FT_DAYTEMP`, `FT_NIGHTTEMP`**: the low-temperature signal that is compared when a heating failure (low temperature)
  is excluded.

## 2. Nutrient disorder versus disease

| Gate rule (IF ... THEN) | Direction of the judgment | Candidate diagnoses | Ground |
|---|---|---|---|
| IF yellowing is accompanied by wilting THEN diseases and pests come first (nitrogen deficiency shows no wilting) | Excludes a nutrient deficiency | A disease (`DX_WILT` and others) before `DX_N_DEF` | [`nutrient-vs-disease/nitrogen-vs-soilborne-wilt.md`](../knowledge/diagnosis-method/nutrient-vs-disease/nitrogen-vs-soilborne-wilt.md) (PDF2 p60) |
| IF the lower leaves yellow and `OBS_ROOT` shows browning of the vessels THEN a filamentous fungus (Fusarium) comes first; with galls on the roots THEN the root-knot nematode | Excludes a nutrient deficiency | A disease (filamentous fungus) and the root-knot nematode (observation; a diagnosis that is not registered) before `DX_N_DEF` | [`nitrogen-vs-soilborne-wilt.md`](../knowledge/diagnosis-method/nutrient-vs-disease/nitrogen-vs-soilborne-wilt.md) (PDF2 p60) |
| IF nitrogen excess and the symptoms of a disease are confused THEN the cut crown is observed: a stele that turns reddish brown indicates root rot (nitrogen excess does not show it); brown lesions on the petiole with browning of the vessels indicate yellows (a filamentous fungus) | Decisive differentiation (observation) | `DX_N_EXCESS` versus root rot and yellows | [`nitrogen-excess-vs-vascular-disease.md`](../knowledge/diagnosis-method/nutrient-vs-disease/nitrogen-excess-vs-vascular-disease.md) (PDF2 p60) |
| IF it is unclear whether the pathogen is a bacterium or a fungus THEN a simple test is made: milky-white threads of bacteria that stream out of a cut crown immersed in water indicate bacterial wilt (a bacterium); mycelium that grows in a plastic bag within 1 to 2 days indicates yellows (a filamentous fungus) | Separates the pathogens (observation) | A bacterial disease versus a disease by a filamentous fungus | [`bacterial-vs-fungal-test.md`](../knowledge/diagnosis-method/nutrient-vs-disease/bacterial-vs-fungal-test.md) (PDF2 p60) |
| IF the details of the leaf symptom are read (green veins with a yellowing blade = Mg; yellowing of the whole leaf = N; suppressed elongation with dark green = P; brown spots on the old leaves = K; gray drying = EC excess; yellowing and deformation of the growing point = Ca, B; interveinal yellowing of the new leaves = Fe, B) | Differentiates the elements | `DX_MG_DEF`, `DX_N_DEF`, `DX_P_DEF`, `DX_K_DEF`, `DX_SALT_INJURY`, `DX_CA_DEF`, `DX_B_DEF`, `DX_FE_DEF` | [`leaf-symptom-differential.md`](../knowledge/diagnosis-method/nutrient-vs-disease/leaf-symptom-differential.md) (PDF2 p56 to p57) |

## 3. Checklist for the exclusion of non-nutrient causes

Before a nutrient disorder is concluded, a positive item of the checklist below brings its non-nutrient cause to the front of the
review. The ground is
[`differential-checklist/README.md`](../knowledge/diagnosis-method/differential-checklist/README.md) (PDF3 p7).

| IF the checklist item is positive | THEN the cause reviewed first | Candidate diagnoses | Ground |
|---|---|---|---|
| `OBS_SPRAY_HISTORY`: a recent spray of a pesticide, a growth regulator, a surfactant or a herbicide (drift from a neighbor included) | Chemical injury, herbicide damage | `DX_CHEMICAL_INJURY`, `DX_CHLOROSIS` | [`pesticide-history.md`](../knowledge/diagnosis-method/differential-checklist/pesticide-history.md) (PDF3 p7) |
| The cultivation environment (temperature, humidity, light) is abnormal | Environmental stress | `DX_COLD` and `DX_NORMAL` are evaluated again | [`cultivation-environment.md`](../knowledge/diagnosis-method/differential-checklist/cultivation-environment.md) (PDF3 p7) |
| A recent sudden change of the weather | Stress of a sudden change | The environment diagnoses are evaluated again | [`sudden-weather.md`](../knowledge/diagnosis-method/differential-checklist/sudden-weather.md) (PDF3 p7) |
| Exposure to air pollution of the surroundings (O3, SO2) | Damage by air pollution | The non-nutrient cause (pollution) comes first | [`air-pollutants.md`](../knowledge/diagnosis-method/differential-checklist/air-pollutants.md) (PDF3 p7) |
| A history of failure of the heating equipment of the facility (with a low-temperature signal of `FT_RT` or `FT_DAYTEMP`) | Low temperature, cold injury | `DX_COLD` | [`heating-failure.md`](../knowledge/diagnosis-method/differential-checklist/heating-failure.md) (PDF3 p7) |
| Use of equipment or machines that emit ethylene | Physiological disorder by ethylene | The diagnoses related to ethylene, such as `DX_DEFORM` and `DX_GROWTH_ARREST` | [`ethylene-equipment.md`](../knowledge/diagnosis-method/differential-checklist/ethylene-equipment.md) (PDF3 p7) |
| Diseases or pests are present | Disease, pest | The disease and pest diagnoses of [`extended-diagnosis-branches.md`](extended-diagnosis-branches.md) | [`pest-disease.md`](../knowledge/diagnosis-method/differential-checklist/pest-disease.md) (PDF3 p7) |
| An unusual special treatment | Atypical cause | Reviewed case by case | [`unusual-treatment.md`](../knowledge/diagnosis-method/differential-checklist/unusual-treatment.md) (PDF3 p7) |

## 4. Micronutrient deficiency: excess of an antagonist first

IF a deficiency of a micronutrient (Fe above all) is observed THEN it is not concluded to be a shortage of fertilization; an
excessive fertilization with the antagonistic elements (the heavy metals Mn, Cu and Zn) is suspected first. The excess diagnoses
of the elements (`DX_MN_TOX`, `DX_CU_TOX`, `DX_ZN_TOX`) stay in parallel with the deficiency candidates. The ground is
[`stage-disorder-matrix/micronutrient-deficiency-principle.md`](../knowledge/diagnosis-method/stage-disorder-matrix/micronutrient-deficiency-principle.md)
(PDF2 p58).

## 5. Root gate

IF `OBS_ROOT` shows one of the items browning or rot, a crumbly stem, curling and reddening of the leaves, a decline of vigor with
a plant that is pulled out easily, no fine roots, salt injury without excessive fertilization, or wilting by day and night (by
day above all) THEN a root-zone disorder is suspected and the case passes to a check of the root zone (`FT_RT`, `FT_RWC`,
`FT_REC`). The candidate is `DX_ROOT_POOR`. The ground is
[`root-symptom-checklist/root-observation-items.md`](../knowledge/diagnosis-method/root-symptom-checklist/root-observation-items.md)
(PDF1 p107).

## 6. Downstream

A candidate that the exclusion and the differentiation leave standing is confirmed or ruled out by the observations that its
diagnosis names. The priors of [`stage-season-prior.md`](stage-season-prior.md) are levels on the base rate of a diagnosis; they
order the candidates in the graded evidence and act only through the mass that the evidence leaves uncommitted. No gate
overwrites the result of another layer: the evaluation is non-exclusive and the set is open, as the orchestration of the layers
in [`diagnosis-pipeline.md`](diagnosis-pipeline.md) states.

## Limits

- The cut of the crown, the simple test of bacterium versus fungus and many items of the checklist are observations (a treatment
  in the field, an interview). They are not judged automatically from the raw CSV of a farm. Where such an observation is not
  provided, the item is marked "requires observation".
- The root-knot nematode is named as a candidate by observation; no diagnosis is registered for it.
- The disease names root rot, yellows and bacterial wilt render the Korean names of the source (PDF2 p60). The rule does not
  state whether yellows is the disease of `DX_WILT`.
