---
id: DX_THRIPS
type: diagnosis
title: "Thrips risk"
status: draft
aliases: [DGN_THRIPS]
sources: [PDF1, W220, W229, W234, W301, W596]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, us]
relations:
  grounded_in: [PEST_THRIPS, IPM_THRIPS_NATURAL_ENEMIES]
  consumes: [terms]
---
# Thrips risk

## Summary

`DX_THRIPS` is the risk that thrips occur through their rapid multiplication inside the facility. The diagnosis is based on
conditions of knowledge: it is evaluated when its observations and conditions hold. Its threshold conditions are grounded in
the unit [`../knowledge/pests/thrips.md`](../knowledge/pests/thrips.md) (`PEST_THRIPS`). Thrips multiply rapidly all year
inside the facility [PDF1.p095.q01], in 20 generations a year [PDF1.p095.q02].

## Conditions

- **Rapid multiplication inside the facility, 20 generations a year**: thrips multiply rapidly all year inside the facility,
  inhibit growth, and deformed fruit occurs [PDF1.p095.q01]. They multiply in 20 generations a year and the damage is severe
  [PDF1.p095.q02]. The adult measures 1.3 mm and is yellow [PDF1.p095.q03]. The eggs are laid in the mesophyll and the leaf
  veins [PDF1.p095.q04].
- **Frequent occurrence in spring**: the garden thrips and the western flower thrips cause the damage [PDF1.p052.q01]. Thrips
  multiply in 20 generations a year inside the facility and occur in quantity mainly in spring [PDF1.p052.q02].
- **Damage on the leaves** (requires observation, `OBS_PEST`): small spots that look scratched form along the leaf veins, and
  the leaf curls [PDF1.p095.q05]. The growth of young leaves stops, the chlorophyll is destroyed, and the leaves brown, dry
  out and die [PDF1.p095.q06].
- **Damage on the fruit** (requires observation, `OBS_PEST`): thrips parasitize the young fruit, which becomes deformed or
  gradually dries out and dies [PDF1.p095.q07]. In the period of mature fruit, the fruit browns [PDF1.p095.q08].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_PEST=garden-or-western-flower-thrips-present` | mean | undetermined | n/a | n/a | none | `thrips-seen` |
| `C2` | supports | `obs:OBS_PEST=yellow-adults-of-1-3-mm` | mean | undetermined | n/a | n/a | none | `thrips-seen` |
| `C3` | supports | `obs:OBS_PEST=scratch-like-spots-along-leaf-veins` | mean | undetermined | n/a | n/a | none | `leaf-damage` |
| `C4` | supports | `obs:OBS_PEST=leaves-curled` | mean | undetermined | n/a | n/a | none | `leaf-damage` |
| `C5` | supports | `obs:OBS_PEST=young-leaves-stunted-brown-and-dead` | mean | undetermined | n/a | n/a | none | `leaf-damage` |
| `C6` | supports | `obs:OBS_PEST=young-fruit-deformed-or-dried` | mean | undetermined | n/a | n/a | none | `fruit-damage` |
| `C7` | supports | `obs:OBS_PEST=mature-fruit-browned` | mean | undetermined | n/a | n/a | none | `fruit-damage` |
| `C8` | supports | `obs:OBS_SYMPTOM_PATTERN=poor-growth` | mean | undetermined | n/a | n/a | none | `C8` |
| `C9` | supports | `any:air-temp.thrips-hot` | mean | undetermined | n/a | n/a | none | `C9` |

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.thrips-hot` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | the damage by mites, aphids and thrips increases under management at high temperature [PDF1.p110.q15]; the source gives no number and no phase |

## Measures

- **Insect screen**: an insect screen is installed wherever possible [PDF1.p095.q09].
- **Traps**: sticky traps are installed [PDF1.p095.q10].
- **Spray interval**: the dedicated products have to be sprayed 2 to 3 times in succession at intervals of 3 to 4 days
  [PDF1.p095.q11].
- **Products**: the source names four products that are used [PDF1.p095.q12]. A product name is a regulated fact and is
  checked against the pesticide register of the country before use.

## Measures by practice

The table states for which practice a measure of the further sources stands. A measure of the section above that names a product is used under a practice only where the register or the certifier permits it.

| practice | measure | source |
|---|---|---|
| pesticide-free | Orius bugs released after planting with a habitat plant | [W229.q01] |
| pesticide-free | predatory mites released before the thrips build up | [W234.q07] |
| organic | one formulation of spinosad, azadirachtin, Isaria or Beauveria; sprays disrupt the control of spider mites | [W220.q35] [W220.q32] |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | `vegetative` | higher | elicited | PDF1.p054.q11 | third in the list of pests of early growth |
| stage | `flowering` | higher | elicited | PDF1.p054.q11 | third in the list of pests of early growth |
| stage | `fruiting` | higher | elicited | PDF1.p054.q15 | third in the list of pests of mid growth |
| stage | `harvest` | higher | elicited | PDF1.p054.q19 | fourth in the list of pests of late growth |
| season | `spring` | higher | elicited | PDF1.p052.q02 | occurs heavily, mainly in spring |

## Differential

- **Shape of the fruit**: the guideline of California states that the western flower thrips does not cause cat-facing
  [W301.q107]; a sheet of Florida states that feeding on flowers can give malformed fruit [W596.q03]. The signs that part thrips
  from pollination, cold, boron and lygus bug stand in `METHOD_DEFORMED_FRUIT_DIFFERENTIAL`.

## Limits

- The source gives no quantitative basis for a threshold of temperature or of humidity. It gives only the time of occurrence
  (spring) and the number of generations (20).
- The species rendered as garden thrips in [PDF1.p052.q01] has a Korean common name that reads literally as Taiwan thrips;
  the source gives no scientific name.
- The trade names of the four products in [PDF1.p095.q12] are not rendered in this unit.
- The Korean originals name no observation id for this diagnosis; `OBS_PEST` is the observation of pests of the registry of
  features, and it is named here for the count of adults and of marks of damage that the originals require.
- The row `C9` renders a statement that the prose does not hold: under management at high temperature the damage by thrips
  increases [PDF1.p110.q15]. Its term has the shape `word` and is not evaluated, so no sensor reads this diagnosis; the
  thrips and their damage stay with observation.
- The rapid multiplication inside the facility and the 20 generations a year describe the pest and are no condition that a
  case can meet, so they have no row.
