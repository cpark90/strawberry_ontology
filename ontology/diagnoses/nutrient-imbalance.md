---
id: DX_NUTRIENT_IMBALANCE
type: diagnosis
title: "Nutrient imbalance"
status: draft
aliases: [DGN_NUTRIENT_IMBALANCE]
sources: [PDF1, PDF3]
confidence: low
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [NUT_IMBALANCE]
  consumes: [terms]
---
# Nutrient imbalance

## Summary

`DX_NUTRIENT_IMBALANCE` is the disorder of an excess or a shortage of nutrients. Its conditions are grounded in the unit
[`../knowledge/nutrients/nutrient-imbalance.md`](../knowledge/nutrients/nutrient-imbalance.md) (`NUT_IMBALANCE`). The diagnosis
rests on knowledge conditions and is evaluated when its observations and conditions hold. Deficiency symptoms appear when the EC
of the substrate is 0.30 dS/m or less by the saturation extract method [PDF3.p003.q01]. The optimal ratio is 4K : 2Ca : 1Mg
[PDF3.p005.q01], and for nitrogen and potassium the ratio 1N : 1K is recommended [PDF3.p005.q02].

## Conditions

- **Low EC, the deficiency range** (`FT_REC` deficient): deficiency symptoms appear when the EC of the substrate is low, at
  0.30 dS/m or less by the saturation extract method [PDF3.p003.q01].
- **Lower uptake through root-zone temperature and water**: when the soil temperature is too high, the vigor of the roots falls
  and the uptake falls; when water is scarce, the uptake of the macronutrients nitrogen and potassium is small, and the uptake of
  calcium, whose mobility is weak, falls [PDF1.p026.q01].
- **Biased uptake through antagonism, the excess range**: when the optimal ratio between the elements breaks down, the biased
  uptake through antagonism causes an excess or a shortage. The optimal ratio is 4K : 2Ca : 1Mg [PDF3.p005.q01], and for
  nitrogen and potassium the ratio 1N : 1K is recommended [PDF3.p005.q02]; the two ratios are the numeric criteria
  [PDF3.p005.q03]. The excess range requires observation of the tissue content, `OBS_TISSUE`.
- **Symptoms of the deficiency or excess of each element (requires observation)**: the symptoms of each element such as
  calcium, boron, iron and magnesium trace back to the summary table by element (PDF1 p55). A shortage of calcium gives
  yellowing of the upper leaves, shriveling, browning and death, and poor establishment at high temperature [PDF1.p055.q01]. A
  deficiency of boron gives a stop of growth and an atrophy of the growing point, browning and death, a root disorder and leaf
  curl [PDF1.p055.q02]. A deficiency of iron gives a yellowish white discoloration of the new leaves except the veins, and
  deformed (constricted) fruit [PDF1.p055.q03]. A deficiency of magnesium gives interveinal yellowing and rolled leaf tips
  [PDF1.p055.q04].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `all:substrate-ec.low` | mean | undetermined | n/a | n/a | none | `substrate-ec` |
| C2 | supports | `all:substrate-temp.nutrient-uptake-high` | mean | undetermined | n/a | n/a | none | `substrate-temp` |
| C3 | supports | `obs:OBS_NONNUTRIENT=substrate-dry` | mean | undetermined | n/a | n/a | none | C3 |

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `substrate-temp.nutrient-uptake-high` | `substrate-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | the vigor of the roots and the uptake fall when the soil temperature is too high [PDF1.p026.q01]; the source gives no number |

## Differential

- **Position among the diagnoses**: this diagnosis stands above the deficiencies and excesses of the single elements, as a
  summary reference. The single elements are subdivided into [`DX_CA_DEF`](calcium-deficiency.md) (calcium deficiency) and the
  units under [`../knowledge/nutrients/`](../knowledge/nutrients/README.md) (`NUT_N`, `NUT_K`, `NUT_CA`, `NUT_MG`, `NUT_B`,
  `NUT_FE` and others). This diagnosis observes a compound excess or shortage that is not confirmed as any single diagnosis.

## Measures

- **Balanced fertilization**: the fertilization is balanced by keeping the ratios of antagonism, 4K : 2Ca : 1Mg
  [PDF3.p005.q01] and 1N : 1K [PDF3.p005.q02].
- **Measures by element**: the detailed measures for each element trace back to their place in the source: nitrogen (PDF1 p56),
  phosphorus (PDF1 p57), potassium (PDF1 p58), boron (PDF1 p59) (PDF1 p71), calcium (PDF1 p60) (PDF1 p70), magnesium (PDF1 p61)
  (PDF1 p69), iron (PDF1 p62), zinc (PDF1 p63), manganese (PDF1 p64) and copper (PDF1 p65).

## Limits

- The symptoms of the single elements are a summary of the table of PDF1 p55; the detailed measures are not held in this unit.
- The excess range is not decided from the features of a farm; it requires observation of the tissue content.
- The term `substrate-ec.low` rests on the saturation extract method [PDF3.p003.q02], and the feature is the reading of a sensor in
  the substrate; the two methods of measurement differ.
- The soil temperature that is too high and the scarce water have no quantitative source [PDF1.p026.q01]: the first is a word
  that the computation does not evaluate, the second stays with observation.
- The optimal ratios [PDF3.p005.q01] [PDF3.p005.q02] have no row: the record names the optimum and no bound of a disorder, and the
  registry holds no quantity for a ratio of elements.
- The symptoms of calcium, boron, iron and magnesium [PDF1.p055.q01] [PDF1.p055.q02] [PDF1.p055.q03] [PDF1.p055.q04] are
  statements on single elements. They stand as evidence with the diagnoses of those elements and have no row here.
