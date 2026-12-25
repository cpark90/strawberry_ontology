---
id: DX_POWDERY
type: diagnosis
title: "Powdery mildew risk"
status: draft
aliases: [DGN_POWDERY]
sources: [PDF1, W220, W225, W314, W576, W584, W588, W834]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [DIS_POWDERY, DIS_POWDERY_MILDEW_EPIDEMIOLOGY, IPM_UV_LIGHT_POWDERY_MILDEW, IPM_MICROBIAL_AND_NATURAL_MATERIALS]
  consumes: [terms]
---
# Powdery mildew risk

## Summary

`DX_POWDERY` is the risk that powdery mildew occurs. Its threshold conditions are grounded in the unit
[`../knowledge/diseases/powdery-mildew.md`](../knowledge/diseases/powdery-mildew.md) (`DIS_POWDERY`). Powdery mildew occurs
under a hot, dry day together with a humid night, conditions in which temperature and humidity swing widely between day and
night. The disease occurs in quantity at air temperatures of 20 to 25 °C, when the indoor humidity is low at 60 % or below
[PDF1.p087.q01], and when the difference between day and night temperature is severe [PDF1.p087.q02].

## Conditions

The conditions are diurnal. The diagnosis is the conjunction of the conditions of the day and of the night: a dry day and a
humid night hold at the same time. A single mean humidity over the whole period cannot express it
([`../rules/diurnal-conditions.md`](../rules/diurnal-conditions.md)).

- **Day: hot and dry** (`FT_DAYTEMP`, `FT_RH` of the day): a daytime temperature of 20 to 25 °C and an indoor humidity of 60 %
  or below. The disease occurs in quantity at air temperatures of 20 to 25 °C, when the indoor humidity is low at 60 % or below
  [PDF1.p087.q01]. When hot, dry conditions lower the vigor, the disease occurs in quantity all at once [PDF1.p086.q05]. The
  damage of the hot, dry period is stated on two further pages (PDF1 p51) (PDF1 p21).
- **Night: humid, with a swing of temperature** (`FT_RH` of the night): the risk rises when the difference between day and
  night temperature is large. The disease occurs when the difference between day and night temperature is severe
  [PDF1.p087.q02].
- **Common to day and night: weak vigor and insufficient sunshine**: the disease occurs when the vigor is weak through
  insufficient sunshine [PDF1.p087.q03]. The summary table of diseases gives for powdery mildew a growth temperature of 15 to
  25 °C and transmission by air (wind) (PDF1 p110, a summary of the table).

Conditions of further sources:

- Spore germination and growth are favored by 15 to 25 °C with 75 to 98 % relative humidity (Florida) [W584.q09].
- Conidia spread at 15 to 27 °C with moderate to high humidity, and free water is not needed (North Carolina) [W588.q04].
- Rain, dew and overhead irrigation inhibit the fungus [W314.q02]. Requires observation (`OBS_NONNUTRIENT`).
- A dry day and a humid night with little sunshine, a large day and night difference and much fertilizer raise the occurrence [W576.q03]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `day:air-temp.powdery-range & day:rh.low` | mean | strong | elicited | PDF1.p087.q01 | occurs heavily | dry-day |
| C2 | supports | `all:day-night-difference.powdery-severe` | mean | undetermined | n/a | n/a | none | C2 |
| C3 | supports | `obs:OBS_NONNUTRIENT=insufficient-light & obs:OBS_SYMPTOM_PATTERN=weak-vigor` | mean | undetermined | n/a | n/a | none | weak-vigor |
| C4 | supports | `obs:OBS_NONNUTRIENT=hot-dry-weather & obs:OBS_SYMPTOM_PATTERN=weak-vigor` | mean | strong | elicited | PDF1.p087.q08 | occurs heavily | weak-vigor |
| C5 | supports | `obs:OBS_NONNUTRIENT=excessive-ventilation` | mean | undetermined | n/a | n/a | none | C5 |
| C6 | supports | `obs:OBS_SYMPTOM_PATTERN=white-powder-on-leaves` | mean | undetermined | n/a | n/a | none | white-powder |
| C7 | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-immature-and-covered-with-white-powder` | mean | undetermined | n/a | n/a | none | white-powder |
| C8 | supports | `obs:OBS_SYMPTOM_PART=old-lower-leaves & obs:OBS_SYMPTOM_PATTERN=reddish-brown-spots` | mean | undetermined | n/a | n/a | none | C8 |
| `C9` | supports | `any:air-temp.powdery-florida & any:rh.powdery-florida` | mean | undetermined | n/a | n/a | none | `dry-day` |
| `C10` | supports | `any:air-temp.powdery-spread` | mean | undetermined | n/a | n/a | none | `dry-day` |
| `C11` | opposes | `obs:OBS_NONNUTRIENT=free-water-on-leaves` | mean | undetermined | n/a | n/a | none | `C11` |
| `C12` | supports | `obs:OBS_NONNUTRIENT=dry-day-humid-night-with-little-light` | mean | undetermined | n/a | n/a | none | `C12` |

The ground records that state the added rows: `C9` [W584.q09]; `C10` [W588.q04]; `C11` [W314.q02]; `C12` [W576.q03].

The ground records that state the conditions of the rows: C1 [PDF1.p087.q01]; C2 [PDF1.p087.q02]; C3 [PDF1.p087.q03]; C4
[PDF1.p087.q08]; C5 [PDF1.p087.q07]; C6 [PDF1.p087.q09]; C7 [PDF1.p051.q17]; C8 [PDF1.p087.q10].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `day-night-difference.powdery-severe` | `day-night-difference` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a severe difference between day and night temperature [PDF1.p087.q02]; no number |
| `air-temp.powdery-florida` | `air-temp` | trapezoid | undetermined | 15 | 25 | undetermined | source | W584.q09 | mild temperatures that favor germination and growth |
| `rh.powdery-florida` | `rh` | trapezoid | undetermined | 75 | 98 | undetermined | source | W584.q09 | humidity that favors germination and growth |
| `air-temp.powdery-spread` | `air-temp` | trapezoid | undetermined | 15 | 27 | undetermined | source | W588.q04 | spread of conidia |

## Measures

- **Roof vents**: roof ventilation windows are installed to prevent high temperature [PDF1.p087.q04].
- **Leaf removal**: old leaves and diseased leaves are removed cleanly [PDF1.p087.q04].
- **Vigor**: a drench of topdressing fertilizer restores the vigor [PDF1.p087.q04].
- **Spray**: an amino acid nutrient is mixed into the spray [PDF1.p087.q04].
- **Early control**: once the disease has occurred, eradication is difficult, so it is controlled at the initial stage
  [PDF1.p051.q07].

## Measures by practice

The table states for which practice a measure of the further sources stands. A measure of the section above that names a product is used under a practice only where the register or the certifier permits it.

| practice | measure | source |
|---|---|---|
| pesticide-free | UV-B lamps at night, started before the disease | [W225.q05] [W225.q06] |
| organic | mined sulfur or insecticidal soap; no sulfur at high temperature and not within 3 weeks of oil | [W220.q49] [W220.q51] |
| pesticide-free | potassium bicarbonate controls established mildew and gives no lasting protection | [W834.q02] [W834.q03] |
| conventional | early and preventive protectants; groups are rotated because resistance exists | [W314.q07] [W314.q08] |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | vegetative | higher | elicited | PDF1.p054.q10 | third entry of the list of diseases in early growth |
| stage | flowering | higher | elicited | PDF1.p054.q10 | third entry of the list of diseases in early growth |
| stage | fruiting | higher | elicited | PDF1.p054.q14 | second entry of the list of diseases in mid growth |
| stage | harvest | much-higher | elicited | PDF1.p054.q18 | first entry of the list of diseases in late growth |
| season | warm-season | higher | elicited | PDF1.p051.q16 | occurs in the hot, dry period |
| cultivar | CV_SEOLHYANG | lower | elicited | PDF1.p030.q13, PDF1.p087.q14 | resistant; occurrence comparatively low |

## Limits

- A new ground is added by extending `grounded_in` with a further unit of knowledge.
- The condition of the night names high humidity; the ground quoted for the night is the statement on the difference between
  day and night temperature [PDF1.p087.q02], and no quoted statement of the source names the humidity of the night.
- The list of conditions cites the damage of the hot, dry period by page (PDF1 p51) (PDF1 p21); the ground records that hold it
  are [PDF1.p051.q16] and [PDF1.p021.q05].
- The list of conditions cites the growth temperature and the transmission by page (PDF1 p110); the ground record of that row of
  the summary table is [PDF1.p110.q11].
- The reading of the row C1 by day is a decision of the owner (`docs/research/legacy-record.md`): the source states the range of
  20 to 25 °C and the humidity of 60 % or below without a phase [PDF1.p087.q01]. The humid night of that decision has no row,
  because no ground record states it.
- The difference between day and night temperature has no number in the source [PDF1.p087.q02]; the row C2 is not evaluated. The
  insufficient sunshine, the vigor, the ventilation and the symptoms have no quantitative source and stay with observation.
- The growth temperature of 15 to 25 °C [PDF1.p110.q11] is a statement on the pathogen and gives no row; the range of heavy
  occurrence of 20 to 25 °C is the graded condition.
- The prior of the season reads the hot, dry period of the source [PDF1.p051.q16] as the value `warm-season`; the source names
  no month.
- The Korean handbook names low humidity by day of 60 % or below [PDF1.p087.q06], and Florida favors 75 to 98 % [W584.q09]; the two stand side by side and the rows are of one group, so the larger holds.
- The crisp rule `R5b` of [`../rules/decision-tree.md`](../rules/decision-tree.md) calls this diagnosis at a mean humidity
  above 79 % with a day above 19 °C, while row `C1` reads a dry day of 60 % or below [PDF1.p087.q01] and row `C9` a humidity of
  75 to 98 % [W584.q09]. The thresholds of the rule have the origin assumed and were tuned on synthetic data; a reader of the
  graded layer follows the rows.
