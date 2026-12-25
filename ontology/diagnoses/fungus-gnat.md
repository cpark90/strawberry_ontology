---
id: DX_FUNGUS_GNAT
type: diagnosis
title: "Fungus gnat risk"
status: draft
aliases: [DGN_FUNGUS_GNAT]
sources: [PDF1, W142, W228]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [PEST_FUNGUS_GNAT, IPM_FUNGUS_GNAT_BIOLOGICAL_CONTROL]
---
# Fungus gnat risk

## Summary

`DX_FUNGUS_GNAT` is the risk that the fungus gnat occurs on a moist, dark soil surface. The diagnosis is based on conditions of
knowledge: it is evaluated when its observations and conditions hold. Its threshold conditions are grounded in the unit
[`../knowledge/pests/fungus-gnat.md`](../knowledge/pests/fungus-gnat.md) (`PEST_FUNGUS_GNAT`). The pest lays 100 to 300
eggs on moist, dark soil surface [PDF1.p097.q02]. A feature is referenced by its entity id; its definition stands in the
registry [`../entities/features.md`](../entities/features.md).

## Conditions

- **Moist, dark soil surface** (requires observation, `OBS_PEST`): the pest lays 100 to 300 eggs on moist, dark soil surface
  [PDF1.p097.q02]. It feeds on fungi, organic matter and crop tissue [PDF1.p097.q01].
- **No control in the late nursery period**: the damage surges after transplanting, in particular when the pest was not
  controlled in the late nursery period [PDF1.p031.q03].
- **Damage on the crown and the roots** (requires observation, `OBS_PEST`): the pest damages the crown and the roots and is
  hard to control with chemicals [PDF1.p097.q04]. The hatched larvae bore through the crown and feed [PDF1.p031.q04]. The stem
  base at ground level softens and disease infection is induced [PDF1.p031.q05]. The pest damages the inner tissue of the
  roots, the plant shows wilting, and disease infection follows [PDF1.p097.q06].
- **Damage in the nursery** (requires observation, `OBS_PEST`): the pest occurs often in seedling raising, where it is a cause
  of missing plants, and the early growth worsens [PDF1.p097.q05].

Conditions of further sources:

- The agency names an over-wet condition in the greenhouse [W142.q26]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `obs:OBS_NONNUTRIENT=soil-surface-moist-and-dark` | mean | undetermined | n/a | n/a | none | C1 |
| C2 | supports | `obs:OBS_SPRAY_HISTORY=no-pest-control-in-late-nursery` | mean | strong | elicited | PDF1.p031.q03 | increases sharply | C2 |
| C3 | supports | `obs:OBS_PEST=larvae-boring-in-crown` | mean | undetermined | n/a | n/a | none | C3 |
| C4 | supports | `obs:OBS_SYMPTOM_PATTERN=stem-base-softened` | mean | undetermined | n/a | n/a | none | C4 |
| C5 | supports | `obs:OBS_ROOT=inner-root-tissue-damaged & obs:OBS_SYMPTOM_PATTERN=wilting` | mean | undetermined | n/a | n/a | none | C5 |
| C6 | supports | `obs:OBS_EXTENT_TREND=missing-plants-in-nursery` | mean | undetermined | n/a | n/a | none | C6 |
| `C7` | supports | `obs:OBS_NONNUTRIENT=over-wet-greenhouse` | mean | undetermined | n/a | n/a | none | `C7` |

The ground records that state the added rows: `C7` [W142.q26].

## Mechanism

- **Aggravation of wilt**: damage by the larvae of the fungus gnat aggravates the symptoms of wilt [PDF1.p051.q03].
- **First flower cluster**: at the elongation stage of the first flower cluster the pest induces disease and makes the plant
  wilt [PDF1.p052.q03].

## Measures by practice

The table states for which practice a measure of the further sources stands. A measure of the section above that names a product is used under a practice only where the register or the certifier permits it.

| practice | measure | source |
|---|---|---|
| pesticide-free | a soil-dwelling predatory mite, 3 to 4 releases in a season | [W228.q01] [W228.q04] |
| all | yellow sticky traps near nursery benches and potato slices for the larvae | [W142.q17] [W142.q18] |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | establishment | much-higher | elicited | PDF1.p054.q07 | first entry of the list of pests at establishment |
| stage | vegetative | higher | elicited | PDF1.p054.q11 | second entry of the list of pests in early growth |
| stage | flowering | higher | elicited | PDF1.p054.q11 | second entry of the list of pests in early growth |
| system | nursery | higher | elicited | PDF1.p097.q05 | much occurrence in the raising of seedlings |

## Differential

- **Disease damage**: the damage resembles root anthracnose, shows wilting and is mistaken for disease damage
  [PDF1.p097.q03].

## Measures

- **Monitoring**: sticky traps are installed to monitor the adults [PDF1.p097.q07].
- **Water**: no place is left where water stands [PDF1.p097.q08].
- **Spray interval**: the spray is applied 2 to 3 times at intervals of 1 week [PDF1.p097.q09].
- **Drench around transplanting**: the source names one product for a drench before transplanting and three products as
  alternatives for a drench after transplanting [PDF1.p097.q10]. A product name is a regulated fact and is checked against
  the pesticide register of the country before use.
- **Before heat retention**: the pest has to be controlled with certainty by a drench before the start of heat retention
  [PDF1.p052.q04].

## Limits

- The source gives no quantitative basis for a threshold of temperature. It gives only the qualitative condition of a moist,
  dark soil surface and the number of eggs.
- The confusion with root anthracnose and the aggravation of wilt (PDF1 p51) (PDF1 p52) are causal relations. They are added
  by extending `grounded_in` with the units of knowledge of the diseases.
- The Korean term rendered as root anthracnose in [PDF1.p097.q03] is translated literally (anthracnose of the root part); the
  source does not define it further.
- The trade names of the products in [PDF1.p097.q10] are not rendered in this unit.
- Every condition of this diagnosis stays with observation; no sensor of a farm reaches it.
- The row on the missing control in the late nursery period speaks of the damage after transplanting [PDF1.p031.q03]. The words
  "increases sharply" are a wording of intensity.
- The moist, dark soil surface stands under `OBS_NONNUTRIENT`, the item that asks for the growing environment; the registry of
  features holds no item for the state of the soil surface.
