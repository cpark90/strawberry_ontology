---
type: rule
title: "Symptom-to-cause candidate mapping"
status: draft
relations:
  consumes: [features]
  related_to: [rules/decision-tree, extended-diagnosis-branches]
---
# Symptom-to-cause candidate mapping

The features are referred to by their ids, which are defined in the registry
[`../entities/features.md`](../entities/features.md). Each row of this rule is traced to the units under
[`../knowledge/diagnosis-method/symptom-cause-table/`](../knowledge/diagnosis-method/symptom-cause-table/README.md), which hold
table 4-1 of PDF2 (`about_strawberry2.pdf`). The rule consumes `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN`.

## 0. Role

This rule is a generator of candidates; it does not confirm. It takes the observed symptom (its part and its pattern) as input
and makes the set of candidate diagnoses of the cause. The principle of its use is the method of exclusion (PDF2 p21): the table
from symptom to cause is not the answer but a list of candidates; the items without relation are removed one after another, the
most likely item is checked repeatedly, and without certainty the diagnosis returns to the table and checks the item of second
rank
([`../knowledge/diagnosis-method/symptom-cause-table/README.md`](../knowledge/diagnosis-method/symptom-cause-table/README.md))
(PDF2 p21). This rule does not overwrite the confirmations of [`decision-tree.md`](decision-tree.md) (the feature classifier)
and of [`extended-diagnosis-branches.md`](extended-diagnosis-branches.md) (the evaluation by knowledge conditions); it
complements them. The downstream rules consume the narrowed candidates: the localization filter and then the differential gate
([`diagnosis-pipeline.md`](diagnosis-pipeline.md)).

## 1. Input features

- **`OBS_SYMPTOM_PART`**: the part where the symptom appears (old and lower leaves; new and upper leaves; the whole above-ground
  part; growth and elongation; flowering and propagation).
- **`OBS_SYMPTOM_PATTERN`**: the pattern of the symptom (wilting, yellowing, whitening, reddening, necrosis, epinasty or curling,
  deformation, spots).
- **Definition**: the two items are defined in the section on observation items of
  [`../entities/features.md`](../entities/features.md) and require observation. An item that the raw CSV does not hold is not
  confirmed automatically; it is issued as a candidate only, so that no signal is lost silently.

## 2. Candidate rules by part

Each row reads: IF `OBS_SYMPTOM_PART` = the part AND `OBS_SYMPTOM_PATTERN` = the pattern THEN the set of candidate diagnoses. The
names of the elements and conditions among the candidate causes are the wording of the unit of knowledge that grounds the row; the
diagnosis ids connect the set of candidates to the registered diagnoses. The candidate causes of a row are separated by
semicolons.

### 2.1 Old and lower leaves

The mobile elements dominate on this part. The ground is
[`symptom-cause-table/lower-leaf-mobile.md`](../knowledge/diagnosis-method/symptom-cause-table/lower-leaf-mobile.md) (PDF2 p21 to
p22, table 4-1).

| Pattern | Candidate causes (wording of the source) | Set of candidate diagnoses |
|---|---|---|
| Wilting | Damage to the roots or the crown; excessive EC of the substrate; vascular disease; poor aeration; transpiration larger than uptake; low pH; dense planting | `DX_ROOT_POOR`, `DX_SALT_INJURY`, the wilt diseases (`DX_WILT`) |
| Whitening, yellowing, reddening | Fe or Mn toxicity; N, K, P or Mg deficiency; weak light; ethylene; herbicide | `DX_N_DEF`, `DX_K_DEF`, `DX_P_DEF`, `DX_MG_DEF`, `DX_FE_TOX`, `DX_MN_TOX`, `DX_CHLOROSIS`, `DX_CHEMICAL_INJURY` |
| Reddening (the leaves turn red) | Low temperature; P or Zn deficiency; rot of the roots; over-wetting | `DX_COLD`, `DX_P_DEF`, `DX_ZN_DEF`, `DX_ROOT_POOR`, `DX_POOR_COLOR` |
| Necrosis of the margins | Excessive EC; Fe, Mg or Mn toxicity or deficiency; drought | `DX_SALT_INJURY`, `DX_FE_TOX`, `DX_MN_TOX`, `DX_MG_DEF`, `DX_ROOT_POOR` |
| Epinasty, curling | Excessive EC; P, Mg, K, S or Cu deficiency; K, Ca, S or Zn deficiency; excess of ammonium or K | `DX_LEAF_CURL`, `DX_SALT_INJURY`, `DX_K_DEF`, `DX_MG_DEF`, `DX_N_EXCESS` |
| Spot necrosis (excessively large old leaves) | Drought; high temperature; toxicity of a pesticide at high concentration; over-wetting; herbicide | `DX_CHEMICAL_INJURY`, `DX_ROOT_POOR` |

### 2.2 New and upper leaves

The immobile elements dominate on this part. The ground is
[`symptom-cause-table/new-leaf-immobile.md`](../knowledge/diagnosis-method/symptom-cause-table/new-leaf-immobile.md) (PDF2 p22,
table 4-1).

| Pattern | Candidate causes (wording of the source) | Set of candidate diagnoses |
|---|---|---|
| Whitening, yellowing | Fe, B, Ca or Cu deficiency; high pH; damage to the roots; over-wetting; suppressed growth | `DX_FE_DEF`, `DX_B_DEF`, `DX_CA_DEF`, `DX_CU_DEF`, `DX_ROOT_POOR` |
| Spot necrosis | Ca, Cu or B deficiency; low temperature; ammonium toxicity | `DX_CA_DEF`, `DX_CU_DEF`, `DX_B_DEF`, `DX_COLD`, `DX_N_EXCESS` |
| Epinasty, curling | Ca, Zn or B deficiency; high EC; strong light | `DX_CA_DEF`, `DX_ZN_DEF`, `DX_B_DEF`, `DX_SALT_INJURY` |
| Deformation (twisting) | Ca or B deficiency; high EC; excess of mineral elements; ethylene; herbicide; strong light | `DX_CA_DEF`, `DX_B_DEF`, `DX_DEFORM`, `DX_SALT_INJURY`, `DX_CHEMICAL_INJURY` |

### 2.3 Whole above-ground part

The ground is [`symptom-cause-table/whole-shoot.md`](../knowledge/diagnosis-method/symptom-cause-table/whole-shoot.md) (PDF2 p22,
table 4-1).

| Pattern | Candidate causes (wording of the source) | Set of candidate diagnoses |
|---|---|---|
| Irregular yellowing, large spot necrosis | Mn or Zn deficiency; high temperature; drought; pesticide toxicity; ethylene; herbicide | `DX_MN_DEF`, `DX_ZN_DEF`, `DX_CHEMICAL_INJURY` |
| Spot necrosis over the whole part | Pesticide toxicity; a plant disease (a virus, rust) | `DX_CHEMICAL_INJURY`, `DX_VIRUS` |
| Curling into the form of a ring | N, P, K, S, Ca or B deficiency; EC high or low; damage to the roots; poor aeration; excess of a growth regulator | `DX_NUTRIENT_IMBALANCE`, `DX_K_DEF`, `DX_CA_DEF`, `DX_B_DEF`, `DX_SALT_INJURY`, `DX_ROOT_POOR` |

### 2.4 Growth, elongation and lateral branches

The ground is
[`symptom-cause-table/growth-elongation.md`](../knowledge/diagnosis-method/symptom-cause-table/growth-elongation.md) (PDF2 p22 to
p23, table 4-1).

| Pattern | Candidate causes (wording of the source) | Set of candidate diagnoses |
|---|---|---|
| Delayed growth (normal appearance) | Deficiency from a shortage of fertilization; rot of the roots; low temperature; excess of a growth regulator; aged seedlings | `DX_NUTRIENT_IMBALANCE`, `DX_ROOT_POOR`, `DX_COLD`, `DX_VEG_UNDER` |
| Over-elongation (internodes, petioles) | Excessive fertilization (ammonium above all); high temperature; weak light; dense planting; aging | `DX_N_EXCESS`, `DX_VEG_OVER` |
| Excessive lateral branches (witches' broom) | B or Zn deficiency; a pathogen; ethylene; herbicide | `DX_B_DEF`, `DX_ZN_DEF`, `DX_CHEMICAL_INJURY`, `DX_VIRUS` |
| Damage to the crown | Rot of the roots; excessive EC; P, Fe, Ca, B or Cu deficiency; over-wetting; high temperature of the root zone; drought; a fungus | `DX_ROOT_POOR`, `DX_CROWN_ROT`, `DX_SALT_INJURY`, `DX_P_DEF`, `DX_FE_DEF`, `DX_CA_DEF`, `DX_B_DEF`, `DX_CU_DEF` |

### 2.5 Flowering, floral organs and propagation

The ground is
[`symptom-cause-table/flowering-reproduction.md`](../knowledge/diagnosis-method/symptom-cause-table/flowering-reproduction.md)
(PDF2 p23, table 4-1).

| Pattern | Candidate causes (wording of the source) | Set of candidate diagnoses |
|---|---|---|
| Poor flowering, petals that do not unfold | Unsuitable conditions of flowering (light, low temperature); ethylene; growth regulator; drought; juvenile phase; excess of N; poor aeration | `DX_UNPOLLINATED_FRUIT`, `DX_N_EXCESS` |
| Flower buds that turn brown or wilt | High night temperature; ethylene; fertilizer toxicity; poor aeration; drought; Ca deficiency | `DX_DEFORM`, `DX_CA_DEF` |
| Florets (related to harvest) | High EC; high N (ammonium) just before harvest; excess or shortage of irrigation; low fertilizer concentration | `DX_SALT_INJURY`, `DX_N_EXCESS`, `DX_NUTRIENT_IMBALANCE` |

## 3. Downstream of the set of candidates

- **Localization**: [`nutrient-localization.md`](nutrient-localization.md) narrows the candidates of the old-leaf and new-leaf
  parts by half, with the mobility and the pH.
- **Exclusion**: the gate of [`differential-exclusion.md`](differential-exclusion.md) excludes and differentiates the
  non-nutrient causes (pesticide, ethylene, herbicide, low temperature, disease).
- **Prior**: a prior by growth stage or by season is a level on the base rate of a diagnosis
  ([`stage-season-prior.md`](stage-season-prior.md)); it orders the candidates in the graded evidence and is no confirmation.
- **No overwriting**: no layer overwrites the confirmation of another layer. The evaluation is non-exclusive and the set is
  open, as the orchestration of the layers in [`diagnosis-pipeline.md`](diagnosis-pipeline.md) states.

## Limits

- `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN` are inputs by observation (a photograph of the symptom, an observation in the
  field). They are not judged automatically from the raw CSV of a farm, and the form in which a case provides them (images
  counted by `FT_IMG_COUNT`, or a description) is undetermined. Where they are not provided, no candidates are generated and only
  the result of the feature classifier is used.
- The cells of candidate causes are short forms of the rows of the units of knowledge. Table 4-1 of the source is damaged by OCR;
  the damaged passages are named in the section Limits of each unit.
- In the row on necrosis of the margins (section 2.1), the Korean original of this rule writes toxicity and deficiency of Fe, Mg
  and Mn as one item. The unit `lower-leaf-mobile.md` holds Fe, Mg or Mn toxicity and a deficiency of an element that is not
  legible in the source.
- In the last row of section 2.1, the name of the symptom is rendered literally (spot necrosis, excessively large old leaves);
  its meaning is not established.
- In the last row of section 2.5, the name of the symptom is rendered literally (florets, related to harvest); the symptom that
  the row describes is not established.
