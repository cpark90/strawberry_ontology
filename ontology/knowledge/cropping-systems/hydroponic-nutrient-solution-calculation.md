---
id: CROP_HYDROPONIC_NUTRIENT_SOLUTION_CALCULATION
type: knowledge
title: "Calculating a strawberry nutrient solution from ions to fertilizer weights"
status: draft
domain: cropping-systems
sources: [W690, W691, W697, W884]
confidence: moderate
applies_to:
  system: [elevated-hydroponic]
  practice: [undetermined]
  cropping_type: [all]
  stage: [all]
  cultivar: [all]
  region: [nl, kr]
relations:
  related_to: [CROP_HYDROPONIC_NUTRIENT_SOLUTION_RECIPES, CROP_HYDROPONIC_STOCK_TANKS_AND_COMPATIBILITY, CROP_HYDROPONIC_ACID_CORRECTION_OF_RAW_WATER, CROP_HYDROPONIC_ION_CORRECTION_FROM_ANALYSIS, CROP_HYDROPONIC_WATER_QUALITY, NUT_NUTRIENT_SOLUTION_CALCULATION, CROP_HYDROPONIC_TANK_SHEETS_KOREA]
---
# Calculating a strawberry nutrient solution from ions to fertilizer weights

## Summary

A recipe in mmol/L becomes a list of fertilizers in a fixed order: acid, chloride, calcium, ammonium, phosphate, magnesium, sulfate and last potassium with nitrate [W691.q30]. The sum of the cations and the sum of the anions in milliequivalents are equal, and a tenth of either sum estimates the EC [W690.q01] [W690.q02]. The worked example takes the strawberry solution for inert substrate of a Dutch handbook of 2016, of EC 1.6, and arrives at 78 kg of calcium nitrate, 42 kg of potassium nitrate, 37 kg of magnesium sulfate, 10 kg of monopotassium phosphate and 3 kg of monoammonium phosphate for 1,000 L of each stock solution at 100 times the strength [W691.q42] [W691.q50] [W691.q51] [W691.q52] [W691.q53].

## Before the calculation

1. The nutrients that the raw water already holds are subtracted from the solution [W691.q21]. The iron of the raw water is the exception and is not counted [W691.q69].
2. The acid that the bicarbonate of the raw water needs comes first, since its nitrate or phosphate counts in the recipe [W691.q30] [W691.q04].
3. Weight becomes mole by a division by the molecular weight [W690.q03].

## Order of the fertilizers

| step | ion to complete | fertilizer | ground |
|---|---|---|---|
| 1 | calcium | calcium nitrate, as much as the calcium needs | [W690.q04] |
| 2 | ammonium | ammonium nitrate, beyond what solid calcium nitrate brings | [W690.q05] |
| 3 | phosphate | monopotassium or monoammonium phosphate | [W690.q06] [W691.q26] [W691.q29] |
| 4 | magnesium | magnesium sulfate | [W690.q07] |
| 5 | remaining sulfate | potassium sulfate | [W690.q08] |
| 6 | remaining potassium and nitrate | potassium nitrate, which closes the balance | [W690.q09] |

The lecture of Wageningen checks the order on a solution of 1.0 NH4, 10 K, 3 Ca, 1.5 Mg, 14.5 NO3, 2.0 SO4 and 1.5 H2PO4 in mmol/L, whose cations and anions each sum to 20 me/L [W690.q10].

## Weights used

| fertilizer | g per mol | ground |
|---|---|---|
| calcium nitrate, solid, with ammonium nitrate and crystal water | 1,080, or 216 per mol of calcium | [W691.q31] |
| potassium nitrate | 101.1 | [W691.q27] |
| monopotassium phosphate | 136.1 | [W691.q26] |
| monoammonium phosphate | 115 | [W691.q29] |
| magnesium sulfate, seven parts of crystal water | 246.4 | [W691.q28] |

## Worked example: strawberry on inert substrate

The solution holds, in mmol/L, NH4 1.0, K 4.8, Ca 3.6, Mg 1.5, NO3 12, S 1.5 and P 1.0 [W691.q49] [W691.q43] [W691.q44] [W691.q45] [W691.q46] [W691.q47] [W691.q48]. The column of the calculation is computed here by the rule of the source; the last column is the recipe that the source prints for 1,000 L of a solution concentrated 100 times.

| step | mmol/L | calculation, g per 1,000 L of drip water | kg per tank at 100 times | printed by the source | ground |
|---|---|---|---|---|---|
| calcium nitrate, solid | Ca 3.6, with it NH4 0.72 and NO3 7.92 | 3.6 x 216 = 778 | 77.8 | 78 kg | [W691.q50] [W691.q31] |
| monoammonium phosphate | NH4 0.28, P 0.28 | 0.28 x 115 = 32 | 3.2 | 3 kg | [W691.q53] [W691.q29] |
| monopotassium phosphate | P 0.72, K 0.72 | 0.72 x 136.1 = 98 | 9.8 | 10 kg | [W691.q51] [W691.q26] |
| magnesium sulfate | Mg 1.5, S 1.5 | 1.5 x 246.4 = 370 | 37.0 | 37 kg | [W691.q52] [W691.q28] |
| potassium nitrate | K 4.08, NO3 4.08 | 4.08 x 101.1 = 412 | 41.2 | 7 kg in tank A and 35 kg in tank B | [W691.q50] [W691.q51] [W691.q27] |

1. Check of the balance, computed here: the cations sum to 1.0 + 4.8 + 7.2 + 3.0 = 16 me/L and the anions to 12 + 3.0 + 1.0 = 16 me/L; a tenth is 1.6, the EC that the source prints for this solution [W690.q02] [W691.q42].
2. One mol of the solid calcium nitrate brings 5 mol of calcium, 11 mol of nitrate and 1 mol of ammonium by its formula; the ammonium of 0.72 in the first row follows from it [W691.q31].
3. The factor of 100 means that 1 m3 of stock solution serves 100 m3 of drip water [W691.q33]. A tank of another volume scales the weights in proportion.

## Trace elements

The need in µmol/L is multiplied by the atomic weight and divided by the content of the element in the fertilizer [W691.q32]. For iron of 30 µmol/L [W691.q63] and a chelate of 6 percent the calculation, made here, is 30 x 55.85 / 0.06 = 27.9 g per 1,000 L, or 2,793 g per tank at 100 times, which equals the printed weight [W691.q52].

| fertilizer, strawberry on inert substrate | g per 1,000 L of stock at 100 times | ground |
|---|---|---|
| iron chelate, 6 percent | 2,793 | [W691.q52] |
| manganese EDTA, 12.8 percent | 429 | [W691.q53] |
| zinc EDTA, 14.8 percent | 309 | [W691.q54] |
| borax, 11.3 percent boron | 96 | [W691.q54] |
| copper EDTA, 14.8 percent | 32 | [W691.q55] |
| sodium molybdate, 39.6 percent | 12 | [W691.q55] |

## Changing one ion

No ion changes alone. A rise of potassium needs an anion with it or a cut of another cation [W690.q12]. The lecture shows two ways: an equal amount of nitrate, which raises the EC, or less calcium, magnesium and ammonium, which shifts the ratio of potassium to calcium by more than the rise itself [W690.q13] [W690.q14].

## Limits

- This unit calculates in mmol/L for a strawberry recipe; the unit on the calculation from ppm holds the method for salts, tank and injector on a tomato example.
- The recipe of the example is calculated from the basic solution without the acid, the raw water or a correction from an analysis; a recipe for a farm starts from its own water test.
- The handbook is an initiative of fertilizer companies, a laboratory and a research institute (tier T3); the method agrees with the lecture of Wageningen University and Research (tier T2). The strawberry recipe stands on the handbook alone.
- The lecture converts 3 mmol/L of calcium nitrate with 181 g per mol to 54.3 kg per 1,000 L of stock [W690.q11] and prints 52.3 kg in its next table; this unit does not use that table. The weight of 181 is another form of the salt than the 216 g per mol of calcium of the handbook, so the label of the bag decides.
- The example is Dutch. The guide of the Rural Development Administration read here prints tank weights for tomato and not for strawberry [W697.q09]; Korean weights for Seolhyang at 1,000 L and 100 times stand in `CROP_HYDROPONIC_TANK_SHEETS_KOREA` [W884.q01].
- The Korean solutions for strawberry in the unit on recipes are weaker than this Dutch solution; the order of the calculation holds for them, the weights do not.
