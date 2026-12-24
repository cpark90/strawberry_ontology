---
type: index
title: "Physiological disorders"
---
# Physiological disorders

The units of this directory hold the knowledge of the physiological disorders of the strawberry: an overview of the domain and the list of its disorders.

The units draw on two sources in the main: PDF1 (`reference/text/pdf1_clean.txt`, strawberry cultivation in general and physiological disorders, the main source, cited as `PDF1 p{N}`) and PDF3 (`reference/text/pdf3.txt`, diagnosis of nutrient deficiency, EC and pH, a supporting source, cited as `PDF3 p{N}`). The unit [poor-color.md](poor-color.md) also cites PDF2 (`reference/text/pdf2_clean.txt`), cited as `PDF2 p{N}`. The source texts carry page markers and are read-only. Every statement is grounded in the source text and carries its page. An item for which the sources give nothing is stated as "no source". Numbers, cultivar names and terms are kept as the source gives them; nothing is estimated or invented.

## Organization

Each disorder of this domain is one unit. Each unit holds the statements of the sources on its disorder, with every page citation and every "no source" mark kept. A unit of knowledge is grounded domain knowledge that is independent of diagnosis; the diagnoses and their threshold conditions are defined and extended in `../../diagnoses/`, with these units as their ground (`grounded_in`).

## Disorders

| Unit | Disorder | Id |
|---|---|---|
| [cold-injury.md](cold-injury.md) | Cold injury | `PHY_COLD_INJURY` |
| [deformed-fruit.md](deformed-fruit.md) | Deformed fruit | `PHY_DEFORM_FRUIT` |
| [plant-fatigue.md](plant-fatigue.md) | Plant fatigue | `PHY_PLANT_FATIGUE` |
| [overgrowth.md](overgrowth.md) | Overgrowth | `PHY_OVERGROWTH` |
| [tip-burn.md](tip-burn.md) | Tip burn | `PHY_TIP_BURN` |
| [root-disorder.md](root-disorder.md) | Fruiting-stage root disorder | `PHY_ROOT_DISORDER` |
| [chemical-injury.md](chemical-injury.md) | Chemical injury | `PHY_CHEMICAL_INJURY` |
| [chlorosis-chem.md](chlorosis-chem.md) | Chlorosis | `PHY_CHLOROSIS_CHEM` |
| [growth-arrest.md](growth-arrest.md) | Growth arrest | `PHY_GROWTH_ARREST` |
| [hard-fruit.md](hard-fruit.md) | Hard fruit | `PHY_HARD_FRUIT` |
| [leaf-curl.md](leaf-curl.md) | Leaf curl | `PHY_LEAF_CURL` |
| [low-sugar.md](low-sugar.md) | Low sugar | `PHY_LOW_SUGAR` |
| [poor-color.md](poor-color.md) | Poor color | `PHY_POOR_COLOR` |
| [soft-fruit.md](soft-fruit.md) | Soft fruit | `PHY_SOFT_FRUIT` |
| [unpollinated-fruit.md](unpollinated-fruit.md) | Unpollinated fruit | `PHY_UNPOLLINATED_FRUIT` |

## Disorders held in other domains

- **Salt injury**: the disorder is based on EC and is held in [`../substrate/salt-injury.md`](../substrate/salt-injury.md) (`SUB_SALT_INJURY`).
- **Nutrient imbalance**: the disorder concerns the balance of the elements and is held in [`../nutrients/nutrient-imbalance.md`](../nutrients/nutrient-imbalance.md) (`NUT_IMBALANCE`).
