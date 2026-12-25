---
id: DX_WHITEFLY
type: diagnosis
title: "Whitefly risk"
status: draft
aliases: [DGN_WHITEFLY]
sources: [PDF1, W220]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [PEST_WHITEFLY, IPM_WHITEFLY_MANAGEMENT]
  consumes: [terms]
---
# Whitefly risk

## Summary

`DX_WHITEFLY` is the risk that the tobacco whitefly occurs under hot, dry conditions, with an optimum temperature of 30 °C.
The diagnosis is based on conditions of knowledge: it is evaluated when its observations and conditions hold. Its threshold
conditions are grounded in the unit [`../knowledge/pests/whitefly.md`](../knowledge/pests/whitefly.md) (`PEST_WHITEFLY`).
The pest multiplies rapidly inside a hot, dry facility [PDF1.p098.q02], and its optimum temperature for development is
around 30 °C [PDF1.p098.q03]. A feature is referenced by its entity id; its definition stands
in the registry [`../entities/features.md`](../entities/features.md).

## Conditions

- **Hot and dry, optimum temperature for development 30 °C**, `FT_DAYTEMP`: the pest multiplies rapidly inside a hot, dry
  facility and is a pest that is hard to control [PDF1.p098.q02]. The optimum temperature for development is around 30 °C
  [PDF1.p098.q03].
- **Conditions that lower the density**: the density falls at 40 °C or above, under high humidity, under strong wind and at
  low temperature [PDF1.p098.q01].
- **Lifespan and egg laying**: the adult female lives 30 to 40 days and lays 100 to 200 eggs [PDF1.p098.q04].
- **Damage on the leaves** (requires observation, `OBS_PEST`): the pest sucks mainly on young leaves [PDF1.p098.q05]. It
  sucks in groups on the underside of the leaves, which fade and, in severe cases, dry out and die [PDF1.p098.q06]. It
  excretes honeydew, and sooty mold develops [PDF1.p098.q07].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `any:air-temp.whitefly-hot & any:rh.whitefly-dry` | mean | undetermined | n/a | n/a | none | `air-temp` |
| `C2` | supports | `any:air-temp.whitefly-optimum` | mean | undetermined | n/a | n/a | none | `air-temp` |
| `C3` | opposes | `any:air-temp.whitefly-too-hot` | mean | undetermined | n/a | n/a | none | `air-temp` |
| `C4` | opposes | `any:air-temp.whitefly-cool` | mean | undetermined | n/a | n/a | none | `air-temp` |
| `C5` | opposes | `any:rh.whitefly-humid` | mean | undetermined | n/a | n/a | none | `C5` |
| `C6` | opposes | `obs:OBS_NONNUTRIENT=strong-wind` | mean | undetermined | n/a | n/a | none | `C6` |
| `C7` | supports | `obs:OBS_PEST=whiteflies-sucking-on-young-leaves` | mean | strong | elicited | PDF1.p098.q05 | mainly | `whiteflies-seen` |
| `C8` | supports | `obs:OBS_PEST=whiteflies-in-groups-on-leaf-underside` | mean | undetermined | n/a | n/a | none | `whiteflies-seen` |
| `C9` | supports | `obs:OBS_PEST=leaves-faded` | mean | undetermined | n/a | n/a | none | `leaf-damage` |
| `C10` | supports | `obs:OBS_PEST=leaves-dried-and-dead` | mean | undetermined | n/a | n/a | none | `leaf-damage` |
| `C11` | supports | `obs:OBS_PEST=sooty-mold-traces` | mean | undetermined | n/a | n/a | none | `C11` |

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.whitefly-hot` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a hot facility [PDF1.p098.q02]; the source gives no number and no phase |
| `rh.whitefly-dry` | `rh` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a dry facility [PDF1.p098.q02]; the source gives no number and no phase |
| `air-temp.whitefly-optimum` | `air-temp` | triangle | undetermined | 30 | 30 | undetermined | source | PDF1.p098.q03 | the optimum temperature for development, around 30 °C; no phase is named |
| `air-temp.whitefly-too-hot` | `air-temp` | right | undetermined | 40 | n/a | n/a | source | PDF1.p098.q01 | the density falls at 40 °C or above; no phase is named |
| `air-temp.whitefly-cool` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | the density falls at low temperature [PDF1.p098.q01]; the source gives no number and no phase |
| `rh.whitefly-humid` | `rh` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | the density falls under high humidity [PDF1.p098.q01]; the source gives no number and no phase |

## Mechanism

- **Vector of virus disease**: the pest transmits viruses when it sucks [PDF1.p098.q08]. The virus disease that it vectors is
  the unit [`../knowledge/diseases/virus.md`](../knowledge/diseases/virus.md) (`DIS_VIRUS`).

## Measures

- **Rotation of products**: the products are alternated and the pest is controlled completely at the early stage
  [PDF1.p098.q09].
- **Weeds**: weeds inside and outside the facility are removed quickly [PDF1.p098.q10].
- **Drench**: about 10 days after transplanting, an insecticide is drenched at a rate of 1 g per pyeong [PDF1.p098.q11].
- **Heavy occurrence**: in the period of heavy occurrence, the spray is applied 3 times at intervals of 4 days
  [PDF1.p098.q12].

## Measures by practice

The table states for which practice a measure of the further sources stands. A measure of the section above that names a product is used under a practice only where the register or the certifier permits it.

| practice | measure | source |
|---|---|---|
| organic | releases of Encarsia formosa into hot spots at low to moderate numbers | [W220.q38] |
| organic | narrow range oil, azadirachtin, Isaria, Beauveria or insecticidal soap | [W220.q46] |
| all | topping of old leaves in spring in summer plantings and taking the cut material out of the field | [W220.q43] [W220.q44] |

## Limits

- The source states quantitative conditions of temperature (an optimum for development around 30 °C, a fall of the density at
  40 °C or above; PDF1 p98), so a quantitative threshold of temperature has a ground. The source gives no quantitative basis
  for a threshold of humidity; it states high humidity qualitatively only.
- The vectoring of virus disease (`DIS_VIRUS`) is a causal relation. It is added by extending `grounded_in` with the unit of
  knowledge of the vectored disease.
- The area unit pyeong of [PDF1.p098.q11] is kept as the source gives it.
- The Korean originals name no observation id for this diagnosis; `OBS_PEST` is the observation of pests of the registry of
  features, and it is named here for the damage and for the count of adults that the originals require.
- Only the rows `C2` and `C3` read a number. The hot and dry facility, the low temperature and the high humidity have terms
  of the shape `word`, which are not evaluated; the wind, the pest and its damage stay with observation.
- The optimum of around 30 °C is a temperature for the development of the pest and not a statement of how often it occurs;
  the row `C2` marks a favorable temperature and confirms nothing.
- The strength of `C7` rests on the word "mainly", which the source says of the place where the pest sucks.
- The registry of terms holds no quantity for the wind, and `FT_WIND` is the wind outside the greenhouse. The source gives
  no number for the strong wind [PDF1.p098.q01]; the row `C6` reads it as an observation under `OBS_NONNUTRIENT`, the
  nearest item.
