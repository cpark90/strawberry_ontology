---
id: DX_MITE
type: diagnosis
title: "Mite risk"
status: draft
aliases: [DGN_MITE]
sources: [PDF1, W142, W220, W221, W222, W225, W590, W822, W916, W919]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [PEST_MITE, IPM_PREDATORY_MITES_FOR_SPIDER_MITE, IPM_UV_LIGHT_POWDERY_MILDEW, IPM_MICROBIAL_AND_NATURAL_MATERIALS]
  consumes: [terms]
---
# Mite risk

## Summary

This diagnosis holds the conditions of the risk of an occurrence of mites, which occur in quantity under hot, dry conditions, grounded in the unit of knowledge `PEST_MITE` ([`../knowledge/pests/mite.md`](../knowledge/pests/mite.md)). It is a diagnosis by knowledge conditions: it is evaluated when its observations and conditions hold. Mites occur in quantity inside a hot, dry facility [PDF1.p096.q02], and the damage has increased as high temperature persists from June to September [PDF1.p031.q07].

## Conditions

- **Hot and dry**: `FT_DAYTEMP` high and `FT_RH` dry. Mites occur in quantity inside a hot, dry facility [PDF1.p096.q01] [PDF1.p096.q02]; the occurrence is low in periods of low temperature and high humidity [PDF1.p096.q03].
- **Generations and size**: mites reproduce in 8 or more generations a year and, at 0.3 to 0.5 mm, are small and hard to observe [PDF1.p096.q04].
- **High temperature that persists from June to September**: the damage has increased as high temperature persists from June to September [PDF1.p031.q07].
- **Species**: the two-spotted spider mite is the one that mainly occurs [PDF1.p096.q05]; recently the broad mite occurs on new shoots and causes damage in which the leaves curl severely [PDF1.p096.q06]; the damage is that of the two-spotted spider mite, the cyclamen mite and the broad mite [PDF1.p031.q06].
- **Damage on the leaves**: requires observation (`OBS_PEST`). When the density rises, adults and nymphs feed in groups, so the leaves fade [PDF1.p096.q07]; countless small white spots appear on the leaf surface [PDF1.p096.q08]; the leaves become small and deformed [PDF1.p096.q09].
- **Fruit**: requires observation (`OBS_PEST`). Curved fruit and club-shaped fruit occur more often [PDF1.p096.q10].
- **Cyclamen mite**: requires observation (`OBS_PEST`). Under cyclamen mite damage, the new leaves shrivel and become deformed [PDF1.p052.q05].

Conditions of further sources:

- The optimum of development is 20 to 28 °C and the mite occurs much in a comparatively hot and dry environment [W916.q01].
- The Korean agency names a hot, dry condition of about 30 °C [W142.q19].
- Reproduction and development at 30 °C tended to be higher at 25 to 30 % relative humidity than at 85 to 95 % [W919.q01].
- The damage share was higher on a bed mulched with green film than on a bare bed in elevated hydroponics, where the air near the plants was drier [W919.q04] [W919.q02]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `any:air-temp.mite-hot & any:rh.mite-dry` | mean | strong | elicited | PDF1.p096.q02 | occurs heavily | `air-temp-and-rh` |
| `C2` | opposes | `any:air-temp.mite-cool & any:rh.mite-humid` | mean | undetermined | n/a | n/a | none | `air-temp-and-rh` |
| `C3` | supports | `obs:OBS_PEST=two-spotted-spider-mite` | mean | strong | elicited | PDF1.p096.q05 | mainly | `mites-seen` |
| `C4` | supports | `obs:OBS_PEST=adults-and-nymphs-in-groups` | mean | undetermined | n/a | n/a | none | `mites-seen` |
| `C5` | supports | `obs:OBS_PEST=leaves-faded` | mean | undetermined | n/a | n/a | none | `C5` |
| `C6` | supports | `obs:OBS_PEST=countless-small-white-spots-on-leaf-surface` | mean | undetermined | n/a | n/a | none | `C6` |
| `C7` | supports | `obs:OBS_PEST=leaves-small-and-deformed` | mean | undetermined | n/a | n/a | none | `leaf-form` |
| `C8` | supports | `obs:OBS_PEST=new-shoot-leaves-severely-curled` | mean | strong | elicited | PDF1.p096.q06 | severely | `leaf-form` |
| `C9` | supports | `obs:OBS_PEST=new-leaves-shrivelled-and-deformed` | mean | undetermined | n/a | n/a | none | `leaf-form` |
| `C10` | supports | `obs:OBS_PEST=curved-or-club-shaped-fruit` | mean | undetermined | n/a | n/a | none | `C10` |
| `C11` | supports | `any:air-temp.mite-optimum` | mean | strong | elicited | W916.q01 | occurs much | `air-temp-and-rh` |
| `C12` | supports | `any:air-temp.mite-about-30 & any:rh.mite-dry` | mean | undetermined | n/a | n/a | none | `air-temp-and-rh` |
| `C13` | supports | `any:rh.mite-low-humidity` | mean | undetermined | n/a | n/a | none | `air-temp-and-rh` |
| `C14` | supports | `obs:OBS_NONNUTRIENT=bed-mulched-with-film-and-dry-air` | mean | undetermined | n/a | n/a | none | `C14` |

The ground records that state the added rows: `C11` [W916.q01]; `C12` [W142.q19]; `C13` [W919.q01]; `C14` [W919.q04] [W919.q02].

The ground records that state the conditions of the rows: `C1` [PDF1.p096.q02]; `C2` [PDF1.p096.q03]; `C3` [PDF1.p096.q05]; `C4` [PDF1.p096.q07]; `C5` [PDF1.p096.q07]; `C6` [PDF1.p096.q08]; `C7` [PDF1.p096.q09]; `C8` [PDF1.p096.q06]; `C9` [PDF1.p052.q05]; `C10` [PDF1.p096.q10].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.mite-hot` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a hot facility; the source gives no number |
| `rh.mite-dry` | `rh` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a dry facility; the source gives no number |
| `air-temp.mite-cool` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a period of low temperature; the source gives no number |
| `rh.mite-humid` | `rh` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a period of high humidity; the source gives no number |
| `air-temp.mite-optimum` | `air-temp` | trapezoid | undetermined | 20 | 28 | undetermined | source | W916.q01 | optimum of development of the two-spotted spider mite |
| `air-temp.mite-about-30` | `air-temp` | trapezoid | undetermined | 30 | 30 | undetermined | source | W142.q19 | about 30 °C, hot and dry |
| `rh.mite-low-humidity` | `rh` | left | n/a | n/a | 30 | 85 | source | W919.q01 | reproduction higher at 25 to 30 % than at 85 to 95 % at 30 °C |

## Measures

- **Early control**: it is good to stop the multiplication early [PDF1.p096.q11]; once mites occur they are hard to eradicate, so control is done early [PDF1.p031.q08].
- **Coverage**: the spray is applied so that the underside of the leaves is covered sufficiently [PDF1.p096.q12].
- **Heavy occurrence**: under heavy occurrence, the spray has to be applied 2 to 3 times in succession at intervals of 5 days [PDF1.p096.q13].
- **Resistance**: resistance to pesticides is high, so products of different chemical groups are used [PDF1.p031.q09].
- **Products**: the source names four products that are sprayed [PDF1.p096.q14]; a product name is a regulated fact and is checked against the pesticide register of the country before use.

## Measures by practice

The table states for which practice a measure of the further sources stands. A measure of the section above that names a product is used under a practice only where the register or the certifier permits it.

| practice | measure | source |
|---|---|---|
| pesticide-free | release of Phytoseiulus persimilis, started at 1 mite or fewer per leaf; Neoseiulus californicus released at 0.1 mite per leaf in mid-October | [W222.q02] [W221.q04] |
| pesticide-free | UV-B lamps at night, ended at least 4 hours before sunrise | [W225.q07] [W225.q13] |
| organic | plant-derived or stylet oil, Beauveria bassiana and predatory mites; oil is not used from peak bloom through fruiting | [W220.q18] [W220.q19] |
| organic | egg-yolk and cooking-oil mixture, at most 0.5 % and not at 35 °C or above | [W822.q07] [W822.q05] |
| conventional | no repeated use of one product; products with other active ingredients in rotation | [W142.q21] |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | establishment | higher | elicited | PDF1.p054.q07 | second of the pests of establishment |
| stage | vegetative | much-higher | elicited | PDF1.p054.q11 | first of the pests of early growth |
| stage | flowering | much-higher | elicited | PDF1.p054.q11 | first of the pests of early growth |
| stage | fruiting | higher | elicited | PDF1.p054.q15 | second of the pests of mid growth |
| stage | harvest | much-higher | elicited | PDF1.p054.q19 | first of the pests of late growth |
| season | summer | higher | elicited | PDF1.p031.q07 | as high temperature persists from June to September |

## Limits

- No quantitative basis exists for a threshold of temperature or of humidity: the source gives only the qualitative condition "hot and dry", the time of occurrence (June to September) and the number of generations.
- The product names of [PDF1.p096.q14] are not rendered in this diagnosis; the ground record holds the original wording.
- The Korean originals name no observation id for the damage; `OBS_PEST` is the observation of pests of the registry of features, and it is named here for the count of adults and of traces of damage that the originals require.
- The terms of the hot, dry and of the cool, humid period have the shape `word` and are not evaluated, so no sensor raises or lowers this diagnosis; the damage and the mites themselves stay with observation.
- The strength of `C3` rests on the word "mainly", which the source says of the species among the mites, and that of `C8` on the word "severely", which it says of the curling of the leaves.
- The statement that occurrence is low in periods of low temperature and high humidity [PDF1.p096.q03] speaks of the season; in a heated forcing greenhouse the density rises in winter too [W590.q04]. The opposing row does not hold for a heated house.
- The row of the humidity of 25 to 30 % rests on a study of 1960 that the article of W919 cites, without a crop named.
- The optimum of 20 to 28 °C stands on a page of the agency on cucumber [W916.q01].
- Much of the damage is on the lower leaves, and at a high density the upper leaves are damaged and carry fine webbing [W916.q02].
