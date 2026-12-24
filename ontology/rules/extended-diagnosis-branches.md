---
type: rule
title: "Knowledge-grounded diagnosis evaluation"
status: draft
relations:
  triggers: [DX_CROWN_ROT, DX_DOUBLE_SPOT, DX_PHYTOPHTHORA, DX_SCLEROTINIA, DX_SLIME_MOLD, DX_SNAKE_EYE, DX_VIRUS, DX_WILT, DX_APHID, DX_FLOWER_WEEVIL, DX_FUNGUS_GNAT, DX_LEAF_NEMATODE, DX_MITE, DX_MOTH, DX_ROOT_LESION_NEMATODE, DX_ROOT_MITE, DX_SLUG, DX_LEAF_BEETLE, DX_THRIPS, DX_WHITEFLY, DX_CHEMICAL_INJURY, DX_CHLOROSIS, DX_GROWTH_ARREST, DX_HARD_FRUIT, DX_LEAF_CURL, DX_LOW_SUGAR, DX_NUTRIENT_IMBALANCE, DX_POOR_COLOR, DX_SALT_INJURY, DX_SOFT_FRUIT, DX_UNPOLLINATED_FRUIT, DX_N_DEF, DX_P_DEF, DX_K_DEF, DX_MG_DEF, DX_S_DEF, DX_FE_DEF, DX_MN_DEF, DX_B_DEF, DX_ZN_DEF, DX_CU_DEF, DX_MO_DEF, DX_N_EXCESS, DX_MN_TOX, DX_FE_TOX, DX_B_TOX, DX_ZN_TOX, DX_CU_TOX, DX_NA_CL_TOX]
  consumes: [features]
---
# Knowledge-grounded diagnosis evaluation

This rule defines the evaluation of diagnoses by conditions that are grounded in the knowledge base. It traces the conditions of
each diagnosis back to the knowledge (`../knowledge/`) and evaluates, in a non-exclusive way, every diagnosis whose observations
and conditions hold. It complements the deterministic classifier on features ([`decision-tree.md`](decision-tree.md)) and takes
charge above all of the diagnoses that the classifier does not confirm. The two mechanisms evaluate the diagnoses uniformly,
without tiers: a diagnosis evaluated here is not secondary to a diagnosis that the classifier maps. This evaluation runs
independently and does not change the order, the thresholds or the early exit of the classifier, so any number of diagnoses is
added without interference with the mapping of the classifier.

The conditions of the diagnoses are defined under `../diagnoses/`. The rule consumes `FT_DAYTEMP`, `FT_RH`, `FT_REC`, `FT_RT`,
`FT_PH` and further features, and the observations `OBS_*` for the diagnoses that require observation.

## 1. Method of evaluation

- **Conditions**: the conditions of each diagnosis are defined by `../diagnoses/<name>.md` on the ground of the knowledge
  (`../knowledge/`), through its relation `grounded_in`. This rule consumes those conditions and does not define the thresholds
  again; a threshold is defined in one place.
- **Two classes of evaluability**:
  - **Feature-derivable**: where the condition is judged from the features of a farm (temperature, RH, EC, soil temperature and
    others), it is evaluated automatically. Examples are the hot and humid or cool and humid conditions and the soil temperature
    of phytophthora, sclerotinia and wilt, the hot and dry condition of mites, and the high EC of salt injury.
  - **Requires observation**: where an observation that the raw CSV does not hold is needed, such as a photograph of the symptom
    or a count of pests, the diagnosis is not confirmed automatically and is issued as a prompt for a check. The items that the
    body of a diagnosis document marks "requires observation" belong here (most pests, the virus disease and others).
- **Computation**: [`graded-evidence.md`](graded-evidence.md) evaluates the rows of the table `Conditions` of each diagnosis,
  and `python3 tools/graded.py rank` carries it out. A condition holds to a degree, a row carries a strength with its origin, and
  the rows of a diagnosis accumulate over their groups into belief, disbelief and ignorance; a base rate completes the score, and
  the mass that no listed diagnosis holds is shown as the unknown. A row whose observation is not recorded is listed as a row
  that requires observation.
- **Framing**: these diagnoses are stated without asserting the name of a disease, as an evaluation of conditions and as
  "requires observation" ([`../diagnoses/README.md`](../diagnoses/README.md)).

## 2. List of diagnoses by category

The index [`../diagnoses/README.md`](../diagnoses/README.md) holds the full definitions and states of the diagnoses. The
relation `triggers` of this rule lists the diagnoses that it fires.

- **Diseases (8)**: crown rot, double spot, phytophthora, sclerotinia, slime mold, snake eye, virus disease and wilt.
- **Pests (12)**: aphids, flower weevil, fungus gnat, leaf nematode, mites, moths, root-lesion nematode, root mite, slugs, leaf
  beetle, thrips and whitefly.
- **Physiological disorders (11)**: chemical injury, chlorosis, growth arrest, hard fruit, leaf curl, low sugar, nutrient
  imbalance, poor color, salt injury, soft fruit and unpollinated fruit.
- **Element nutrition (18)**: 11 deficiencies, of nitrogen (N), phosphorus (P), potassium (K), magnesium (Mg), sulfur (S), iron
  (Fe), manganese (Mn), boron (B), zinc (Zn), copper (Cu) and molybdenum (Mo); and 7 cases of excess or toxicity, of nitrogen
  (N), manganese (Mn), iron (Fe), boron (B), zinc (Zn), copper (Cu), and sodium and chlorine (Na, Cl). The evaluation consumes
  the layers of mobility and pH localization ([`nutrient-localization.md`](nutrient-localization.md)), of symptom to cause
  ([`symptom-cause-mapping.md`](symptom-cause-mapping.md)) and of differentiation
  ([`differential-exclusion.md`](differential-exclusion.md)), and it marks the thresholds of tissue content "requires
  observation".

## 3. Relations between diagnoses and the procedure of addition

- **Overlap**: some diagnoses overlap in their range of conditions with a diagnosis that the feature classifier maps, for
  example poor color with `DX_CA_DEF` and growth arrest with `DX_COLD`. The two diagnoses are then presented in parallel, without
  a rank between them, and neither overwrites the other.
- **Addition**: when new knowledge is arranged, a diagnosis is added under `../diagnoses/` by the authoring rules
  ([`../../docs/rules/authoring.md`](../../docs/rules/authoring.md)), and its `DX_*` id is added to the relation `triggers` of
  this rule. The feature classifier is not changed.

## Limits

- A feature-derivable threshold of a knowledge-grounded diagnosis, for example the boundary of soil temperature and of hot and
  humid conditions for phytophthora and wilt, is quantified only on a quantitative statement of a source in the knowledge base.
  An item without such a statement is issued as "requires observation" only; many items, soft fruit and chemical injury among
  them, have no quantitative ground.
- The knowledge on wilt holds a disagreement of wording in the source: transmission through the soil by chlamydospores against
  the word "bacterial". The disagreement is preserved in [`../diagnoses/wilt.md`](../diagnoses/wilt.md); the kind of the pathogen
  has not been compared with the text of the PDF.
- The same sentences are suspected to be duplicated by OCR between the leaf beetle (PDF1 p99) and the flower weevil (PDF1 p100,
  PDF1 p101). A cross note stands in [`../diagnoses/leaf-beetle.md`](../diagnoses/leaf-beetle.md) and
  [`../diagnoses/flower-weevil.md`](../diagnoses/flower-weevil.md); the passages have not been compared with the text of the PDF.
