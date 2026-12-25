---
id: NUT_NUTRIENT_SOLUTION_CALCULATION
type: knowledge
title: "Calculation of a nutrient solution: from the target concentration to the weight of each salt"
status: draft
domain: nutrients
sources: [W722, W723]
confidence: moderate
applies_to:
  system: [elevated-hydroponic]
  practice: [all]
  cropping_type: [all]
  stage: [all]
  cultivar: [all]
  region: [us]
relations:
  related_to: [NUT_FERTILIZER_MATERIALS_AND_SALT_INDEX, CROP_HYDROPONIC_NUTRIENT_SOLUTION_RECIPES, CROP_HYDROPONIC_WATER_QUALITY, SUB_EC]
---
# Calculation of a nutrient solution: from the target concentration to the weight of each salt

## Summary

The weight of a fertilizer salt follows from five numbers: the target of the element in ppm, its content in the source water, its
share in the salt, the volume of the tank and the dilution of the injector [W722.q01] [W722.q02] [W722.q03]. The calculation starts
with calcium [W722.q06], because each salt brings a second element that is subtracted from the next target. Calcium stands in
another stock tank than phosphate and sulfate [W722.q16].

## Units

- **ppm and mg/L**: 1 ppm is 1 mg/L [W722.q05].
- **Oxide to element**: K2O times 0.83 gives K, and P2O5 times 0.44 gives P [W723.q07].
- **mmol/L to mg/L**: the value in mmol/L times the atomic weight gives mg/L; 1 mmol/L is about 14 mg/L of N, 31 of P, 39 of K, 40 of
  Ca and 24 of Mg. This is an arithmetic of this unit from the atomic weights, and it converts the recipes of the unit on nutrient
  solution recipes.

## Steps for one salt

1. The target of the element is set in ppm, and the content of the source water is subtracted [W722.q01].
2. The rest is divided by the share of the element in the salt; the result is the salt in mg/L [W722.q02].
3. The mg/L are multiplied by the litres of the tank and by the dilution factor of the injector [W722.q03].
4. The second element of the salt is calculated backwards from the mg/L and is subtracted from its own target [W722.q10].
5. Rounding comes at the end only [W722.q04].

As a formula: weight in g = (target - water) in mg/L / share x litres of the stock tank x dilution / 1000.

## Order of the salts and the worked example

The example of the University of Arizona is a tomato solution with 189 ppm N, 39 P, 341 K, 170 Ca and 48 Mg
[W722.q21]. The water holds 29 ppm of
calcium, so 141 ppm are added [W722.q07].

| order | salt | set by | salt in the final solution | brings along | ground |
|---|---|---|---|---|---|
| 1 | calcium nitrate, 19 % Ca, 15.5 % N | 141 ppm Ca | 742.1 mg/L | 115 ppm N | [W722.q08] [W722.q10] |
| 2 | potassium nitrate, 13.85 % N, 38.67 % K | the rest of N, 74 ppm | 534.3 mg/L | 206.6 ppm K | [W722.q11] |
| 3 | monopotassium phosphate, 22.78 % P, 28.75 % K | 39 ppm P | 171.2 mg/L | 49.2 ppm K | [W722.q12] |
| 4 | potassium sulfate, 44.87 % K, 18.4 % S | the rest of K, 85.2 ppm | 189.9 mg/L | 34.9 ppm S | [W722.q13] |
| 5 | magnesium sulfate heptahydrate, 9.8 % Mg, 12.9 % S | 48 ppm Mg | 489.8 mg/L | 63.2 ppm S | [W722.q14] |

- **Weight for the stock tank**: a tank of 50 US gallons (189.25 L) at a dilution of 1:200 needs 28.09 kg of calcium nitrate
  [W722.q09].
- **Phosphorus before the last potassium**: monopotassium phosphate is the only source of phosphorus in this set, so it is calculated
  before potassium sulfate [W722.q15].
- **Little calcium nitrate**: when potassium nitrate supplies all the potassium, its nitrogen restricts the calcium nitrate that can
  be added [W723.q13].

## Stock tanks

- **Separation**: above about 50 times the final concentration calcium forms insoluble precipitates with phosphate and sulfate
  [W722.q16].
- **Three tanks**: one with calcium nitrate, potassium nitrate and iron, one with the other salts, and one with the acid
  [W722.q17].

## Check

- The sum of each element over all salts and the water equals its target. In the example the potassium is 206.6 + 49.2 + 85.2 =
  341 ppm.
- The share of the element is read from the bag, because it varies with the maker [W723.q08].
- A new stock solution is checked by the EC of the diluted solution; see [`fertilization.md`](../substrate/fertilization.md).

## Limits

- The example is for a tomato and is no recipe for the strawberry. The targets for the strawberry stand in
  [`hydroponic-nutrient-solution-recipes.md`](../cropping-systems/hydroponic-nutrient-solution-recipes.md).
- The example takes the nitrogen of the calcium nitrate as one value and does not separate its ammonium.
- The acid for the bicarbonate of the water, and the nitrate or phosphate that the acid brings, are not part of the example.
- The solubility of a salt at the concentration of the stock tank is not stated in the sources read.
