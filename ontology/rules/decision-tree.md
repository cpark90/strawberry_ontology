---
type: rule
title: "Diagnosis decision tree"
status: draft
relations:
  triggers: [DX_COLD, DX_VEG_OVER, DX_VEG_UNDER, DX_ROOT_POOR, DX_CA_DEF, DX_DEFORM, DX_ANTHRAX, DX_POWDERY, DX_GRAY_MOLD, DX_NORMAL]
  consumes: [features]
---
# Diagnosis decision tree

A feature is referenced by its entity id; its definition stands in the registry [`../entities/features.md`](../entities/features.md).

The rule consumes the features `FT_RT`, `FT_DAYTEMP`, `FT_NIGHTTEMP`, `FT_DH`, `FT_LASTH`, `FT_REC`, `FT_REC_MAX`, `FT_RH`,
`FT_RWC` and `FT_PH`; `FT_PH` is read by the knowledge branches of section 1B. The head names the registry under `consumes`,
because a single feature is not a node of the graph; the features are therefore listed here.

## 1. Crisp tree: from features to a diagnosis

The order matters. The tree is evaluated from top to bottom and the first match decides (early exit). The tree can be improved and
extended by cultivation knowledge; a change of the order changes the result of the classification. For example,
`FT_REC > 0.9 dS/m` stands in R3 and in R4, and R3 is evaluated first.

A feature is a value per farm (the mean of its zones). The substrate EC is used both as the mean of the zones (`FT_REC`) and as
the maximum of the zones (`FT_REC_MAX`).

The thresholds of R1 to R6 were tuned on the answers of the benchmark and are read in no source: each has the origin `assumed`.
The tree is kept as a regression benchmark on synthetic data, which `python3 tools/classifier_check.py` runs; a match with the
benchmark shows that the tree is unchanged and is no evidence about a real farm. No term and no row of a diagnosis takes a number
from this table.

| rank | condition | diagnosis | signal |
|---|---|---|---|
| R1 | `FT_RT < 9 °C` or `FT_DAYTEMP < 13 °C` | `DX_COLD` | low temperature of the root zone or of the air |
| R2 | `FT_DH > 5.5 cm` and `FT_LASTH > 33 cm` | `DX_VEG_OVER` | rapid increase of the plant height, tall plants |
| R3 | `FT_DH < 0 cm` and `FT_LASTH < 14 cm` (stagnation of growth) | branches R3a and R3b | n/a |
| R3a | under R3: `FT_REC > 0.9 dS/m` | `DX_ROOT_POOR` | accompanied by a rise of the EC |
| R3b | under R3: otherwise | `DX_VEG_UNDER` | normal EC; low temperature or low CO2 |
| R4 | `FT_REC > 0.9 dS/m` or `FT_REC_MAX > 1.8 dS/m` (disorder by high EC) | branches R4a and R4b | n/a |
| R4a | under R4: `FT_DAYTEMP > 20 °C` | `DX_DEFORM` | high temperature, low water content |
| R4b | under R4: otherwise | `DX_CA_DEF` | high EC without high temperature |
| R5 | disease by high humidity and air temperature (evaluated in the order below) | branches R5a, R5b and R5c | n/a |
| R5a | under R5: `FT_RH > 85 %` and `FT_DAYTEMP > 23.5 °C` | `DX_ANTHRAX` | hot and humid |
| R5b | under R5: `FT_RH > 79 %` and `FT_DAYTEMP > 19 °C` | `DX_POWDERY` | moderate temperature and humid |
| R5c | under R5: `FT_RH > 76 %` and `FT_DAYTEMP < 18 °C` | `DX_GRAY_MOLD` | cool and humid |
| R6 | otherwise | `DX_NORMAL` | normal operation |

Notes on the tree:

- **R3 and R4**: `FT_REC > 0.9 dS/m` is the same threshold in both, but the condition of entry (stagnation of growth or not)
  differs, and so does the result. Under R3 (stagnation of growth) a high EC gives `DX_ROOT_POOR`; under R4 (no stagnation) a high
  EC gives `DX_CA_DEF` or `DX_DEFORM`.
- **R5a, R5b, R5c**: the three are evaluated in this order and the first match decides. The bands of the daytime temperature
  `FT_DAYTEMP` are separated (`> 23.5 °C`, `> 19 °C`, `< 18 °C`) so that the threshold intervals do not overlap. The interval
  `18 °C ≤ FT_DAYTEMP ≤ 19 °C` with high humidity therefore matches no disease and falls to R6.

## 1B. Knowledge branches over features

Besides the ten diagnoses that R1 to R6 decide crisply, the diagnoses for which the knowledge holds a quantitative threshold are
mapped onto the farm features. These branches are not early exit: they change neither the order nor the decisions of R1 to R6.
After the classification they name, in parallel, the diagnoses whose condition is derivable from features. Each threshold of
this section carries a page reference to a source PDF. A qualitative condition that needs an observation is handed over to
[`extended-diagnosis-branches.md`](extended-diagnosis-branches.md).

The crisp branches are not the graded layer. [`graded-evidence.md`](graded-evidence.md) reads the rows of the diagnoses, whose
terms hold the numbers of the ground records with their origins, and gives belief, disbelief and ignorance for each diagnosis in
place of one decision. A case in a blind zone of the crisp thresholds, such as the one of R5, therefore still receives a ranked
list, with a notice for each value inside a transition and with the mass that no listed diagnosis holds.

### 1B-1. Disease branches by temperature, humidity and root-zone temperature

The grounds are the table of disease temperatures (PDF1 p110) and the relation of temperature and humidity to disease (PDF1 p21).

| condition (feature) | diagnosis | ground |
|---|---|---|
| `FT_DAYTEMP` 28 to 32 °C and `FT_RH` humid (> 85) | anthracnose (`DX_ANTHRAX`) | (PDF1 p89) (PDF1 p110) |
| `FT_DAYTEMP` about 20 °C (20 to 28) and `FT_RH` humid and excess moisture (`FT_RWC` high) | phytophthora (`DX_PHYTOPHTHORA`) | (PDF1 p90) (PDF1 p110) |
| `FT_DAYTEMP` about 20 °C and `FT_RH` humid (cool and humid) | sclerotinia (`DX_SCLEROTINIA`), gray mold (`DX_GRAY_MOLD`) | (PDF1 p88) (PDF1 p86) (PDF1 p110) |
| `FT_DAYTEMP` > 28 °C and `FT_RH` humid and `FT_RT` > 16 °C | wilt (`DX_WILT`) | (PDF1 p84) (PDF1 p51) |
| `FT_DAYTEMP` < 25 °C and `FT_RH` humid (condensation on the new shoots) | crown rot (`DX_CROWN_ROT`) | (PDF1 p85) |
| `FT_DAYTEMP` 28 to 30 °C (the optimum temperature for the development of spores) | double spot (`DX_DOUBLE_SPOT`) | (PDF1 p92) |
| `FT_DAYTEMP` 15 to 25 °C and `FT_RH` low (< 60), with a large difference between day and night | powdery mildew (`DX_POWDERY`, diurnal) | (PDF1 p87); [`diurnal-conditions.md`](diurnal-conditions.md) |

### 1B-2. Nutrient branches by pH and EC

The branches read `FT_PH`, a proxy of the substrate pH, and the substrate EC `FT_REC`.

| condition (feature) | diagnosis | ground |
|---|---|---|
| `FT_PH` > 6.6 | iron deficiency (`DX_FE_DEF`) | (PDF1 p62) (PDF2 p4) |
| `FT_PH` ≥ 7.0 | manganese, zinc, copper and boron deficiency (`DX_MN_DEF`, `DX_ZN_DEF`, `DX_CU_DEF`, `DX_B_DEF`) | (PDF3 p37) (PDF3 p40) (PDF3 p43) (PDF3 p48) |
| `FT_PH` < 5.5 | calcium and magnesium deficiency (`DX_CA_DEF`, `DX_MG_DEF`), leaf curl (`DX_LEAF_CURL`) | (PDF2 p32) (PDF1 p68) |
| `FT_PH` ≤ 5.4 | molybdenum deficiency (`DX_MO_DEF`; deficient under acid conditions, the opposite behaviour) | (PDF2 p54) |
| `FT_REC` ≤ 0.30 dS/m | the deficiency range (`DX_NUTRIENT_IMBALANCE`, deficiency side) | (PDF3 p3) |
| `FT_REC` > 1.5 (ordinary soil) or > 1.0 (sandy soil), or `FT_REC_MAX` high | salt injury (`DX_SALT_INJURY`) | (PDF1 p27) (PDF1 p39) |

`FT_PH` is a proxy: it is the pH of the supplied nutrient solution, not a measured pH of the substrate
([`../entities/features.md`](../entities/features.md), section 2.6, fertigation sensors). A threshold of the tissue content cannot be judged
from the raw data, so it is marked "requires observation" with `OBS_TISSUE`. An element without a quantitative ground, such as a
pH-specific threshold of the deficiency of N, P, K or S, is not put into these branches; it is evaluated by the part that shows the
symptom and by mobility ([`nutrient-localization.md`](nutrient-localization.md)).

## 2. Relation to the evaluation by knowledge conditions

R1 to R6 are the path that maps the diagnoses which this deterministic feature classifier handles. The diagnoses that are evaluated
by knowledge conditions, such as diseases, pests and physiological disorders, stand neither above nor below this classifier:
after the classification, [`extended-diagnosis-branches.md`](extended-diagnosis-branches.md) evaluates them non-exclusively by
their knowledge conditions, so that every diagnosis is treated uniformly.

## Limits

- The tree R1 to R6 was derived by reverse engineering from a synthetic benchmark of 35 farms, together with cultivation knowledge.
  The benchmark is reference material and not something to be preserved; the tree can be improved on the ground of knowledge.
- Every threshold of R1 to R6 is a value tuned on the answers of the benchmark, with the origin `assumed`: the bounds of
  `FT_RT`, `FT_DAYTEMP`, `FT_DH`, `FT_LASTH`, `FT_REC`, `FT_REC_MAX` and `FT_RH` in the table of section 1 stand in no ground
  record. A wide interval of values reproduces the same benchmark, and the stated value is one choice inside it
  ([`../../docs/research/legacy-record.md`](../../docs/research/legacy-record.md)).
- The interval `18 °C ≤ FT_DAYTEMP ≤ 19 °C` with high humidity is a blind zone of R5: the tree sends it to R6 (`DX_NORMAL`).
  Whether the benchmark holds a farm in this interval, and which diagnosis it carries there, is not verified.
- The grounds of section 1B are page references; no ground id is recorded for them.
- The thresholds of `FT_REC` for salt injury (> 1.5 and > 1.0) are written without a unit, and the levels "humid" and "high" of
  `FT_RH`, `FT_RWC` and `FT_REC_MAX` in section 1B carry a number only where the table states one.
