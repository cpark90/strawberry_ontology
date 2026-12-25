---
id: SUB_NUTRIENT_AVAIL
type: knowledge
title: "Nutrient availability"
status: draft
domain: substrate
sources: [PDF2, PDF3, W498, W499, W500, W508, W509]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, us, jp]
relations:
  related_to: [SUB_PH, SUB_LIMING_SULFUR_AND_ORGANIC_MATTER, SUB_SOIL_STANDARDS_AND_FERTILIZER_RECOMMENDATION]
---
# Nutrient availability

## Summary

The cation exchange capacity (CEC) or the anion exchange capacity (AEC) is defined as the sum of the exchangeable cations or of
the exchangeable anions, and it is expressed in me·100g^-1 [PDF2.p007.q08]. The unit holds the exchange capacities of the
substrate and of its components, the loss of availability by leaching and by insolubilization, the antagonism between elements
with the optimum ratios [PDF3.p005.q04], and the lime requirement and the buffering capacity of a mixed substrate
[PDF2.p012.q01].

## Exchange capacity

- **Definition**: the cation exchange capacity (CEC) or the anion exchange capacity (AEC) is defined as the sum of the
  exchangeable cations or of the exchangeable anions; it is usually given as the amount that 100 g of soil can adsorb, and it is
  written in me·100g^-1 [PDF2.p007.q08].
- **Order of adsorption strength**: the cations, listed in the order of the strength of their adsorption on clay particles, are
  Ca2+, Mg2+, K+, NH4+; sodium and ammonium are adsorbed more weakly than calcium and magnesium [PDF2.p007.q09].
- **CEC and the strawberry**: when the strawberry is grown in soil or in nutrient solution culture, a higher cation exchange
  capacity (CEC) is more favorable to the growth of the crop; because fertilizer is applied by fertigation, plants also grow well
  in a substrate with a low cation exchange capacity, and management is easier [PDF2.p007.q10].
- **CEC of components in me·100g^-1**: vermiculite 150, montmorillonite 100, kaolinite 10, clay soil 55 to 83, silt soil 3 to 7,
  peat moss (sphagnum) 100 to 120, and others (PDF2 p8, table 2-1).

## Leaching and insolubilization

- **Phosphorus and pH**: under strongly acid conditions phosphorus binds strongly to aluminium or iron, or precipitates in the
  form of insoluble aluminium phosphate or ferric phosphate, and the plant cannot take it up [PDF2.p008.q01].
- **Phosphorus in peat**: peat has a very low anion exchange capacity and contains almost no iron and aluminium
  [PDF2.p008.q02], so phosphorus exists in the water-soluble form; with a large amount of irrigation, however, it leaches easily
  through the drainage holes [PDF2.p008.q03].
- **Water-soluble phosphate of peat by pH**: 7% at pH 4.9, 67% at pH 5.8 and 56% at pH 6.3 (PDF2 p8).
- **Proportion of availability by kind of substrate**: in a mixed substrate of peat and sand, P is 56% in water and 66% in weak
  acid, far higher than in a substrate that contains sandy loam, with 9% in water and 16% in weak acid (PDF2 p9, table 2-2,
  water and extracting solution).
- **Loss by leaching**: a crop grown in nutrient solution culture on a bed requires frequent irrigation; water and nutrients are
  discharged together and the nutrient concentration in the substrate falls [PDF2.p009.q01].
- **Nutrients recovered in the leachate, table 2-3**: the values in % for peat with sand and for peat with vermiculite are
  NH4-N 81 and 33, NO3-N 87 and 75, P 60 and 43, and K 70 and 45. Because the cation exchange capacity of vermiculite is higher
  than that of sand, vermiculite adsorbs more cations such as K and NH4, and the initial amount leached is lower
  (PDF2 p9, p10).

## Antagonism and optimum ratios

- **Magnesium and potassium**: as growth increases with a higher application of nitrogen and phosphorus, the need for magnesium
  increases, or an antagonism arises between magnesium and potassium in the process of uptake; when the uptake of potassium
  increases, the uptake of magnesium decreases [PDF2.p010.q07].
- **Between anions**: when the application of NO3- increases and its uptake increases, the uptake of the SO4^2- ion decreases
  [PDF2.p010.q03].
- **Nitrogen and potassium**: a ratio of 1N : 1K is recommended [PDF3.p005.q02].
- **Macronutrient cations**: for the antagonism between the cations that are macronutrients, the optimum ratio is
  4K : 2Ca : 1Mg [PDF3.p005.q04].
- **Phosphate and trace metal elements**: when the phosphorus concentration of the root zone rises, zinc, iron or copper
  deficiency follows [PDF3.p005.q07].
- **Optimum ratio of horticultural crops**: an optimum ratio of 46:208:108 for horticultural crops stands on PDF2 p18.

## Lime requirement and buffering capacity

- **Buffering capacity**: a mixed substrate with a high buffering capacity requires a comparatively large amount of lime to
  raise its pH [PDF2.p012.q01].
- **Components**: the lime requirement differs widely with the components of the substrate, namely the place of extraction of
  the peat moss and sedge peat (PDF2 p12, figure 2-7).
- **Lime requirement to raise the pH by 1 unit**: about 0.9×10^0 for 75% Finnish peat moss with 25% sand, and about 2.0×10^0
  for 75% British sedge peat with 25% sand (PDF2 p13, table 2-4).
- **Base fertilizer**: when a base fertilizer is mixed in, in particular the acid fertilizer superphosphate, the pH can fall by
  about 0.5 unit (PDF2 p12).

## Related features

- **`FT_REC`**: this unit is the layer of mechanism between the substrate EC, which is the total of the salts, and the deficiency
  of the individual elements; it gives the causal background of the availability of the mineral elements of the root zone.
- **`NUT_P`, `NUT_FE`, `NUT_ZN`, `NUT_CU`**: the deficiency of these elements follows from an excess of phosphorus, from the pH
  and from insolubilization (PDF2 p8, PDF2 p18, PDF3 p5).

## Second sources

- **Phosphorus**: clay soils fix more phosphorus than sandy soils [W500.q15]. The mechanism of [PDF2.p008.q01] is the binding to
  aluminium and iron in acid soil; the second source adds the texture and does not contradict it.
- **Potassium, calcium and magnesium**: a high soil content of calcium and magnesium can lower the availability of potassium
  [W500.q14]. This agrees with the antagonism of magnesium and potassium of [PDF2.p010.q07], in the reverse direction.
- **Ratio of the cations**: the standard of Aichi for strawberry soil sets magnesium to potassium at 2.0 to 4.0 and calcium to
  magnesium at 3.0 to 6.0 [W498.q01] [W498.q02]. The ratio 4K : 2Ca : 1Mg of [PDF3.p005.q04] places potassium above calcium and
  magnesium. The standard is for the exchangeable cations of soil; the basis of the ratio of PDF3 is not stated in this unit.
  The two are not on the same axis.
- **Iron**: iron becomes more available as the soil pH falls, and too much lime can induce its deficiency [W500.q16]. This
  agrees with the statements on pH in [ph.md](ph.md).
- **Low and high pH**: in container media the nutrients dissolve so far below a pH of about 5.0 that they can become toxic to
  most plants [W509.q05]; phosphorus, iron, manganese, zinc and boron are less available at a high pH [W509.q06].
- **Leaf content and pH**: a low calcium content of strawberry leaves is often associated with acid soil and a low iron content
  with a high pH [W499.q07].
- **Exchange capacity and amendments**: the rate of sulfur for one and the same change of pH doubles from an exchange capacity
  of 5 to one of 10 meq/100 g and again to one of 20 [W508.q03] [W508.q07]. This agrees with the buffering of [PDF2.p012.q01],
  for the opposite direction of the pH.
- **Lime requirement**: table 2-4 of PDF2 is damaged. Oregon and Washington give 1 to 5 tons of lime per acre by the buffer
  value of the soil [W500.q07]; these numbers are for field soil and do not repair the table for peat.

## Limits

- **OCR damage in the optimum ratio**: the context of the ratio 46:208:108 of PDF2 p18 is partly damaged by OCR; the elements to
  which the three numbers belong are undetermined.
- **OCR damage in table 2-4**: some values of the table of the lime requirement of PDF2 p13 are damaged by OCR; the unit of the
  two values kept here is undetermined.
- **Order of adsorption**: the ground record of the order of adsorption (PDF2 p7) omits a passage after NH4+.
- **Statements cited by page only**: the statements marked with a page and no ground id have no ground record.
- **Lime requirement of peat**: no second source gives the lime requirement of a peat substrate, so the unit of the values of
  table 2-4 stays undetermined.
