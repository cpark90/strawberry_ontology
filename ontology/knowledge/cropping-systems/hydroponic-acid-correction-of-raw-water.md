---
id: CROP_HYDROPONIC_ACID_CORRECTION_OF_RAW_WATER
type: knowledge
title: "Correcting the bicarbonate of the raw water with acid: amount, worked example and safety"
status: draft
domain: cropping-systems
sources: [W691, W692, W197]
confidence: moderate
applies_to:
  system: [elevated-hydroponic]
  practice: [undetermined]
  cropping_type: [all]
  stage: [all]
  cultivar: [all]
  region: [kr, nl, us]
relations:
  related_to: [CROP_HYDROPONIC_WATER_QUALITY, CROP_HYDROPONIC_NUTRIENT_SOLUTION_CALCULATION, CROP_HYDROPONIC_STOCK_TANKS_AND_COMPATIBILITY, CROP_HYDROPONIC_PH_AND_DRAINAGE_MONITORING, SUB_PH]
---
# Correcting the bicarbonate of the raw water with acid: amount, worked example and safety

## Summary

The amount of acid is calculated from the alkalinity of the water [W692.q12]. About 0.5 to 0.75 mmol/L of bicarbonate stays in the water as a buffer [W691.q22], and one meq/L equals about 61 mg/L [W692.q01], so the remainder is about 30 to 46 mg/L, computed here. A Korean article on Seolhyang adjusts the water to 60 to 90 mg/L [W197.q11]; the two targets stand side by side.

## Why a part of the bicarbonate stays

1. When all bicarbonate is neutralized the pH of the water falls below 5 [W691.q23].
2. Water of low alkalinity does not buffer a substrate that turns acid, above all with ammonium fertilizers [W692.q11].

## Steps

1. The laboratory result for bicarbonate in mg/L is divided by 61 to give mmol/L, which for bicarbonate equals meq/L [W692.q01].
2. The part that stays, 0.5 to 0.75 mmol/L, is subtracted [W691.q22].
3. Each remaining mmol/L takes one mmol/L of acid. Nitric acid of 60 percent weighs 105 g per mol and 1.37 kg per litre; nitric acid of 38 percent 167 g per mol and 1.24 kg per litre [W691.q24] [W691.q25].
4. The nitrate or the phosphate of the acid is counted in the recipe, and it limits the bicarbonate that can be neutralized [W691.q04].
5. The carbon dioxide that forms escapes from an open mixing tank [W691.q03].

## Worked example, computed here

The raw water holds 120 mg/L of bicarbonate and the acid is dosed through a stock tank of 1,000 L at 100 times the strength, which serves 100,000 L of drip water [W691.q33].

| step | calculation | result | ground of the factor |
|---|---|---|---|
| bicarbonate in mmol/L | 120 / 61 | 1.97 | [W692.q01] |
| to neutralize, with 0.5 left | 1.97 - 0.5 | 1.47 | [W691.q22] |
| acid for 100,000 L | 1.47 x 100,000 / 1,000 | 147 mol | [W691.q33] |
| weight of nitric acid, 60 percent | 147 x 105 / 1,000 | 15.4 kg | [W691.q24] |
| volume | 15.4 / 1.37 | 11.3 L | [W691.q24] |
| nitrate to take off the recipe | same as the acid | 1.47 mmol/L | [W691.q04] |

Only a few litres per m3 of this acid go into tank A and the remainder into tank B [W691.q37].

## Sulfuric acid, statement from the United States

| item | value | ground |
|---|---|---|
| sulfuric acid of 35 percent per meq/L and 1,000 US gallons, to pH 5.8 | 11 ounces | [W692.q02] |
| example: water of 3.5 meq/L | about 38 ounces per 1,000 US gallons | [W692.q08] |
| stock for an injector at 1:100 | 3.8 ounces per gallon of stock-tank water | [W692.q03] |
| sulfur added in the example | about 43 ppm | [W692.q10] |

## Safety and choice of acid

1. The acid is poured into the water and never the water into the acid [W692.q04].
2. Eye and hand protection, a long-sleeved shirt and long trousers are worn [W692.q05].
3. Phosphoric acid can bring too much phosphorus; nitric acid is very caustic and dangerous to handle [W692.q06]. The Dutch handbook and the Korean experiment use nitric acid [W691.q30] [W197.q06], and the American extension service names sulfuric acid as the usual one [W692.q06].

## Limits

- The Korean experiment lowered raw water of 90 mg/L to 60 mg/L with 3 mL of 60 percent nitric acid in 200 L [W197.q06]. By the factors above this dose neutralizes about 12 mg/L, computed here, and not 30 mg/L; the article does not explain the difference. A dose is therefore confirmed by a measurement of the pH and the bicarbonate after mixing.
- The American figure is given in ounces and US gallons for greenhouse crops in general, and its end point of pH 5.8 is not the end point of the Dutch rule.
- No source read states the Korean rules on the purchase and the storage of concentrated acid.
