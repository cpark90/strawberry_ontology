---
type: index
title: "Diagnoses"
---
# Diagnoses

This directory holds the diagnoses of the knowledge base, one unit per diagnosis. Every unit is a draft: it is not yet verified
against the original text of the sources and is not confirmed. Every statement of a diagnosis, of a cause and of a measure
traces back to a concrete place of a source under `reference/`. An item without a ground is named as such in the unit, and
nothing is lost silently.

## What a diagnosis unit is

A diagnosis unit defines one diagnosis and its threshold conditions on the ground of the units of knowledge under
[`../knowledge/`](../knowledge/README.md). Knowledge is fact that stands independent of any diagnosis; a diagnosis unit takes
units of knowledge as its ground (`grounded_in`) and builds its conditions from them. When new knowledge is written, a new
diagnosis or a new condition that rests on it is added here.

The diagnoses are one open set without tiers. Three layers have separate roles:

- **[`../rules/`](../rules/README.md)**: the deterministic classifier, derived from a benchmark and from cultivation knowledge.
  The benchmark is reference material and not something to be preserved, and the classifier is improved on the ground of
  knowledge. The rules are a consuming layer and invent nothing again.
- **[`../knowledge/`](../knowledge/README.md)**: the domain knowledge, grounded in the sources and independent of diagnosis.
- **`diagnoses/`** (this directory): the diagnosis conditions that rest on knowledge. A diagnosis is derived from knowledge and
  extended from it. Unlike the reverse-engineered thresholds of the rules, its conditions trace back to the sources.

## Evaluation

The evaluation mechanisms treat every diagnosis of the open set uniformly, and none ranks above another:

- **Feature-based deterministic classifier**: [`../rules/decision-tree.md`](../rules/decision-tree.md) maps the diagnoses it
  handles from the features of a farm. The units of these diagnoses, for example [anthracnose.md](anthracnose.md) and
  [cold-injury.md](cold-injury.md), support them with knowledge.
- **Evaluation by knowledge conditions**: the units of the diagnoses of diseases, pests, physiological disorders and the like
  define conditions grounded in knowledge. They are evaluated non-exclusively and without rank relative to the classifier. The
  rule of evaluation is [`../rules/extended-diagnosis-branches.md`](../rules/extended-diagnosis-branches.md): a diagnosis whose
  conditions hold is evaluated. A condition that cannot be decided from a feature and needs an observation (a symptom, a count
  of pests) is marked "requires observation" in the body of the unit.
- **Graded evidence**: the table of the section `## Conditions`, with the sections `## Terms` and `## Priors`, gives each condition
  its membership, its strength and its origin. The rule [`../rules/graded-evidence.md`](../rules/graded-evidence.md) turns the
  rows into a ranked list with ignorance, and `python3 tools/graded.py rank` computes it in parallel with the classifier.

The evaluation by conditions is independent of the classifier, so adding a diagnosis never interferes with the mapping of the
classifier.

## Form of a unit

A unit is one file `diagnoses/<name>.md` with a lower-case name with hyphens. Its head is the following:

```markdown
---
id: DX_<NAME>
type: diagnosis
title: "<English name of the diagnosis>"
status: draft
aliases: [DGN_<NAME>]
sources: [PDF1]
confidence: undetermined
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [<KNOWLEDGE_ID>]
---
```

- **`id`**: the id `DX_<NAME>` of the diagnosis. `aliases` holds a retired id of the diagnosis, for example the former id
  `DGN_<NAME>` of its conditions.
- **`sources`**: the ids of the sources that the unit cites.
- **`applies_to`**: each facet is `[undetermined]` unless a source states it.
- **`relations.grounded_in`**: the units of knowledge that support the conditions (ids `NUT_*`, `PHY_*`, `DIS_*`, `PEST_*`,
  `ENV_*`, `SUB_*`).

The body starts with one title of level 1 and holds the following sections. Summary, Conditions and Limits always exist; a
section without content is left out.

| section | content |
|---|---|
| `## Summary` | what the diagnosis is and which units of knowledge ground it, each statement with its ground id or its page |
| `## Conditions` | first a list, then the table of graded rows; one list item per condition: the feature id or the observation id it reads, the direction and the values that the source gives, and the ground id or the page; a condition that needs an observation (a symptom, a count of pests, a tissue analysis) says "requires observation" and names its `OBS_*` id |
| `## Mechanism` | the causal statements of the sources |
| `## Terms` | the graded terms that only this diagnosis uses, in the form of [`../entities/terms.md`](../entities/terms.md) |
| `## Priors` | the stages, seasons, systems, practices and cultivars that raise or lower the base rate, each with its origin |
| `## Differential` | the diagnoses with which it is confused and what separates them |
| `## Measures` | the management that the sources give |
| `## Limits` | what the unit does not cover, damaged or unverified passages, conflicts and statements without a source; `none` when nothing applies |

A feature is referenced by its entity id; the definitions of the features and of the observations stand in the registry
[`../entities/features.md`](../entities/features.md).

## Adding a diagnosis

1. Write the file `diagnoses/<name>.md` in the form above, with a new id `DX_<NAME>`.
2. Name under `grounded_in` the units of knowledge that support the conditions. When a new ground is found later, its unit of
   knowledge is added to `grounded_in`.
3. Trace every threshold back to a ground of the knowledge in the sources: the relation `grounded_in` and a citation in the
   body. A value that was reverse-engineered from a benchmark is not used here; such a value belongs to
   [`../rules/`](../rules/README.md).
4. Where no quantitative ground exists, state "no ground" in `## Limits`.
5. Run `python3 tools/kb.py validate <path>`, which requires that every target of `grounded_in` exists as a unit of knowledge,
   and then `python3 tools/kb.py index`.

The rules of authoring are [`../../docs/rules/authoring.md`](../../docs/rules/authoring.md).

## Units

The table below is generated from the heads of the units by `python3 tools/kb.py index` and is never edited by hand; a change
is made in the head of a unit, and the index is run again.

<!-- generated:diagnoses -->
| id | document | title | status |
|---|---|---|---|
| `DX_ALBINISM` | [albinism.md](albinism.md) | Albinism of fruit | draft |
| `DX_ANGULAR_LEAF_SPOT` | [angular-leaf-spot.md](angular-leaf-spot.md) | Angular leaf spot risk | draft |
| `DX_ANTHRAX` | [anthracnose.md](anthracnose.md) | Anthracnose risk | draft |
| `DX_APHID` | [aphid.md](aphid.md) | Aphid risk | draft |
| `DX_BLACK_ROOT_ROT` | [black-root-rot.md](black-root-rot.md) | Black root rot risk | draft |
| `DX_B_DEF` | [boron-deficiency.md](boron-deficiency.md) | Boron deficiency | draft |
| `DX_B_TOX` | [boron-toxicity.md](boron-toxicity.md) | Boron toxicity | draft |
| `DX_BROAD_MITE` | [broad-mite.md](broad-mite.md) | Broad mite risk | draft |
| `DX_BRONZING` | [bronzing.md](bronzing.md) | Bronzing of the fruit surface | draft |
| `DX_BUD_ROT` | [bud-rot.md](bud-rot.md) | Rhizoctonia bud rot risk | draft |
| `DX_CA_DEF` | [calcium-deficiency.md](calcium-deficiency.md) | Calcium deficiency / tip burn | draft |
| `DX_CHARCOAL_ROT` | [charcoal-rot.md](charcoal-rot.md) | Charcoal rot risk | draft |
| `DX_CHEMICAL_INJURY` | [chemical-injury.md](chemical-injury.md) | Chemical injury | draft |
| `DX_CHLOROSIS` | [chlorosis.md](chlorosis.md) | Chlorosis | draft |
| `DX_COLD` | [cold-injury.md](cold-injury.md) | Cold injury | draft |
| `DX_CU_DEF` | [copper-deficiency.md](copper-deficiency.md) | Copper deficiency | draft |
| `DX_CU_TOX` | [copper-toxicity.md](copper-toxicity.md) | Copper toxicity | draft |
| `DX_CROWN_ROT` | [crown-rot.md](crown-rot.md) | Crown rot risk | draft |
| `DX_CYCLAMEN_MITE` | [cyclamen-mite.md](cyclamen-mite.md) | Cyclamen mite risk | draft |
| `DX_DEFORM` | [deformed-fruit.md](deformed-fruit.md) | Deformed fruit disorder | draft |
| `DX_DOUBLE_SPOT` | [double-spot.md](double-spot.md) | Double spot risk | draft |
| `DX_DRIED_CALYX` | [dried-calyx.md](dried-calyx.md) | Dried calyx | draft |
| `DX_VEG_OVER` | [excessive-vegetative-growth.md](excessive-vegetative-growth.md) | Excessive vegetative growth | draft |
| `DX_FLOWER_WEEVIL` | [flower-weevil.md](flower-weevil.md) | Flower weevil risk | draft |
| `DX_FRUIT_CRACKING` | [fruit-cracking.md](fruit-cracking.md) | Fruit cracking and water soaking | draft |
| `DX_FUNGUS_GNAT` | [fungus-gnat.md](fungus-gnat.md) | Fungus gnat risk | draft |
| `DX_GAS_INJURY` | [gas-injury.md](gas-injury.md) | Gas injury in a closed house | draft |
| `DX_GRAY_MOLD` | [gray-mold.md](gray-mold.md) | Gray mold risk | draft |
| `DX_GROWTH_ARREST` | [growth-arrest.md](growth-arrest.md) | Growth arrest | draft |
| `DX_HARD_FRUIT` | [hard-fruit.md](hard-fruit.md) | Hard fruit | draft |
| `DX_HEAT_INJURY` | [heat-injury-of-flower.md](heat-injury-of-flower.md) | Heat injury of flowering and fruit set | draft |
| `DX_VEG_UNDER` | [insufficient-vegetative-growth.md](insufficient-vegetative-growth.md) | Insufficient vegetative growth | draft |
| `DX_FE_DEF` | [iron-deficiency.md](iron-deficiency.md) | Iron deficiency | draft |
| `DX_FE_TOX` | [iron-toxicity.md](iron-toxicity.md) | Iron toxicity | draft |
| `DX_LEAF_BEETLE` | [leaf-beetle.md](leaf-beetle.md) | Leaf beetle risk | draft |
| `DX_LEAF_BLIGHT` | [leaf-blight.md](leaf-blight.md) | Phomopsis leaf blight risk | draft |
| `DX_LEAF_CURL` | [leaf-curl.md](leaf-curl.md) | Leaf curl | draft |
| `DX_LEAF_NEMATODE` | [leaf-nematode.md](leaf-nematode.md) | Leaf nematode risk | draft |
| `DX_LEAF_SCORCH` | [leaf-scorch.md](leaf-scorch.md) | Leaf scorch risk | draft |
| `DX_LEATHER_ROT` | [leather-rot.md](leather-rot.md) | Leather rot risk | draft |
| `DX_LOW_SUGAR` | [low-sugar.md](low-sugar.md) | Low sugar | draft |
| `DX_LYGUS_BUG` | [lygus-bug.md](lygus-bug.md) | Lygus bug risk | draft |
| `DX_MG_DEF` | [magnesium-deficiency.md](magnesium-deficiency.md) | Magnesium deficiency | draft |
| `DX_MN_DEF` | [manganese-deficiency.md](manganese-deficiency.md) | Manganese deficiency | draft |
| `DX_MN_TOX` | [manganese-toxicity.md](manganese-toxicity.md) | Manganese toxicity | draft |
| `DX_MITE` | [mite.md](mite.md) | Mite risk | draft |
| `DX_MO_DEF` | [molybdenum-deficiency.md](molybdenum-deficiency.md) | Molybdenum deficiency | draft |
| `DX_MOTH` | [moth.md](moth.md) | Moth risk | draft |
| `DX_NEOPESTALOTIOPSIS` | [neopestalotiopsis.md](neopestalotiopsis.md) | Neopestalotiopsis risk | draft |
| `DX_N_DEF` | [nitrogen-deficiency.md](nitrogen-deficiency.md) | Nitrogen deficiency | draft |
| `DX_N_EXCESS` | [nitrogen-excess.md](nitrogen-excess.md) | Nitrogen excess | draft |
| `DX_NORMAL` | [normal-operation.md](normal-operation.md) | Normal operation | draft |
| `DX_NUTRIENT_IMBALANCE` | [nutrient-imbalance.md](nutrient-imbalance.md) | Nutrient imbalance | draft |
| `DX_P_DEF` | [phosphorus-deficiency.md](phosphorus-deficiency.md) | Phosphorus deficiency | draft |
| `DX_PHYTOPHTHORA` | [phytophthora.md](phytophthora.md) | Phytophthora risk | draft |
| `DX_PLANT_FATIGUE` | [plant-fatigue.md](plant-fatigue.md) | Plant fatigue under heavy load and low light | draft |
| `DX_POOR_COLOR` | [poor-color.md](poor-color.md) | Poor color | draft |
| `DX_K_DEF` | [potassium-deficiency.md](potassium-deficiency.md) | Potassium deficiency | draft |
| `DX_POWDERY` | [powdery-mildew.md](powdery-mildew.md) | Powdery mildew risk | draft |
| `DX_RED_STELE` | [red-stele.md](red-stele.md) | Red stele risk | draft |
| `DX_RHIZOPUS_ROT` | [rhizopus-rot.md](rhizopus-rot.md) | Rhizopus rot risk | draft |
| `DX_ROOT_POOR` | [root-development-failure.md](root-development-failure.md) | Root development failure | draft |
| `DX_ROOT_KNOT_NEMATODE` | [root-knot-nematode.md](root-knot-nematode.md) | Root-knot nematode risk | draft |
| `DX_ROOT_LESION_NEMATODE` | [root-lesion-nematode.md](root-lesion-nematode.md) | Root-lesion nematode risk | draft |
| `DX_ROOT_MITE` | [root-mite.md](root-mite.md) | Root mite risk | draft |
| `DX_ROOT_WEEVIL` | [root-weevil.md](root-weevil.md) | Root weevil risk | draft |
| `DX_SALT_INJURY` | [salt-injury.md](salt-injury.md) | Salt injury | draft |
| `DX_SAP_BEETLE` | [sap-beetle.md](sap-beetle.md) | Sap beetle risk | draft |
| `DX_SCLEROTINIA` | [sclerotinia.md](sclerotinia.md) | Sclerotinia risk | draft |
| `DX_SENSOR_FAULT` | [sensor-fault.md](sensor-fault.md) | Fault of a climate or fertigation sensor | draft |
| `DX_SLIME_MOLD` | [slime-mold.md](slime-mold.md) | Slime mold risk | draft |
| `DX_SLUG` | [slug.md](slug.md) | Slug risk | draft |
| `DX_SNAKE_EYE` | [snake-eye.md](snake-eye.md) | Snake eye risk | draft |
| `DX_NA_CL_TOX` | [sodium-chloride-toxicity.md](sodium-chloride-toxicity.md) | Sodium and chloride toxicity | draft |
| `DX_SOFT_FRUIT` | [soft-fruit.md](soft-fruit.md) | Soft fruit | draft |
| `DX_SPOTTED_WING_DROSOPHILA` | [spotted-wing-drosophila.md](spotted-wing-drosophila.md) | Spotted wing drosophila risk | draft |
| `DX_S_DEF` | [sulfur-deficiency.md](sulfur-deficiency.md) | Sulfur deficiency | draft |
| `DX_SUNSCALD` | [sunscald.md](sunscald.md) | Sunscald of fruit | draft |
| `DX_THRIPS` | [thrips.md](thrips.md) | Thrips risk | draft |
| `DX_UNPOLLINATED_FRUIT` | [unpollinated-fruit.md](unpollinated-fruit.md) | Unpollinated fruit | draft |
| `DX_VERTICILLIUM_WILT` | [verticillium-wilt.md](verticillium-wilt.md) | Verticillium wilt risk | draft |
| `DX_VIRUS` | [virus.md](virus.md) | Virus risk | draft |
| `DX_WHITE_TIP_FRUIT` | [white-tip-fruit.md](white-tip-fruit.md) | White-tip fruit | draft |
| `DX_WHITEFLY` | [whitefly.md](whitefly.md) | Whitefly risk | draft |
| `DX_WILT` | [wilt.md](wilt.md) | Wilt risk | draft |
| `DX_ZN_DEF` | [zinc-deficiency.md](zinc-deficiency.md) | Zinc deficiency | draft |
| `DX_ZN_TOX` | [zinc-toxicity.md](zinc-toxicity.md) | Zinc toxicity | draft |
<!-- /generated -->
