---
id: DX_ANTHRAX
type: diagnosis
title: "Anthracnose risk"
status: draft
aliases: [DGN_ANTHRAX]
sources: [PDF1, W142, W157, W562, W567, W568, W871]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [DIS_ANTHRAX, IPM_MICROBIAL_AND_NATURAL_MATERIALS]
  consumes: [terms]
---
# Anthracnose risk

## Summary

`DX_ANTHRAX` is the risk of an outbreak of anthracnose under hot, humid conditions. Its conditions are grounded in the unit
[`../knowledge/diseases/anthracnose.md`](../knowledge/diseases/anthracnose.md) (`DIS_ANTHRAX`). The optimum temperature for the
development of the disease is 23 °C, and the condition is hot and humid at around 28 °C [PDF1.p089.q02]. The summary table of
diseases gives a growth temperature of 28 to 32 °C (PDF1 p110).

## Conditions

- **Heat and humidity** (`FT_DAYTEMP`, `FT_RH`): the condition is hot and humid at around 28 °C, and the optimum temperature for
  development is 23 °C [PDF1.p089.q02]. The summary table of diseases gives for anthracnose a growth temperature of 28 to 32 °C,
  transmission by rain and wind, and a damage of +++ (PDF1 p110).
- **Persistence**: the disease occurs more when a hot, humid environment persists [PDF1.p088.q02].
- **Mid-to-high temperature with humidity**: the damage by anthracnose increases under mid-to-high temperature with humid
  conditions [PDF1.p021.q02].
- **Over-wet soil and condensation**: the disease is severe in over-wet soil, when an over-wet state is kept by water-curtain
  insulation, and when rainwater enters from the side of the greenhouse [PDF1.p089.q02]. Condensation aggravates the disease
  (PDF1 p89).
- **Nitrogen bias and residue**: the risk rises when the fertilization is biased toward nitrogen in the basal and the top
  dressing, and when plant residue and diseased fruit are abundant in the field [PDF1.p089.q01].

Conditions of further sources:

- The Korean agency names a hot, humid condition of 25 to 30 °C [W142.q03].
- The crown rot pathogens grow best above 25 °C (Florida) [W562.q01].
- A crown cut lengthwise shows a firm, reddish-brown rot [W562.q05]. Requires observation (`OBS_CROWN_CUT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `any:air-temp.anthracnose-outbreak & any:rh.excess` | mean | undetermined | n/a | n/a | none | `hot-humid-period` |
| `C2` | supports | `any:air-temp.anthracnose-optimum` | mean | undetermined | n/a | n/a | none | `hot-humid-period` |
| `C3` | supports | `any:air-temp.anthracnose-growth` | mean | undetermined | n/a | n/a | none | `hot-humid-period` |
| `C4` | supports | `any:air-temp.anthracnose-mid-to-high & any:rh.excess` | mean | moderate | elicited | PDF1.p021.q04 | increases | `hot-humid-period` |
| `C5` | supports | `any:air-temp.anthracnose-hot & any:rh.excess` | mean | undetermined | n/a | n/a | none | `hot-humid-period` |
| `C6` | supports | `all:substrate-water.anthracnose-over-wet` | mean | undetermined | n/a | n/a | none | `over-wet-soil` |
| `C7` | supports | `obs:OBS_NONNUTRIENT=water-curtain-over-wet-state` | mean | undetermined | n/a | n/a | none | `over-wet-soil` |
| `C8` | supports | `obs:OBS_NONNUTRIENT=rainwater-inflow-from-side` | mean | undetermined | n/a | n/a | none | `C8` |
| `C9` | supports | `obs:OBS_NONNUTRIENT=nitrogen-biased-fertilization` | mean | undetermined | n/a | n/a | none | `C9` |
| `C10` | supports | `obs:OBS_NONNUTRIENT=residue-and-diseased-fruit-abundant` | mean | undetermined | n/a | n/a | none | `C10` |
| `C11` | supports | `obs:OBS_SYMPTOM_PATTERN=round-leaf-spots-with-concentric-rings` | mean | undetermined | n/a | n/a | none | `C11` |
| `C12` | supports | `obs:OBS_SYMPTOM_PATTERN=sunken-fruit-spots` | mean | undetermined | n/a | n/a | none | `C12` |
| `C13` | supports | `obs:OBS_SYMPTOM_PATTERN=runner-blackish-brown-dots` | mean | undetermined | n/a | n/a | none | `C13` |
| `C14` | supports | `obs:OBS_SYMPTOM_PATTERN=petioles-reddened & obs:OBS_CROWN_CUT=crown-browned` | mean | undetermined | n/a | n/a | none | `C14` |
| `C15` | supports | `any:air-temp.anthracnose-agency & any:rh.excess` | mean | undetermined | n/a | n/a | none | `hot-humid-period` |
| `C16` | supports | `any:air-temp.anthracnose-florida` | mean | undetermined | n/a | n/a | none | `hot-humid-period` |
| `C17` | supports | `obs:OBS_CROWN_CUT=firm-reddish-brown-rot` | mean | undetermined | n/a | n/a | none | `C17` |

The ground records that state the added rows: `C15` [W142.q03]; `C16` [W562.q01]; `C17` [W562.q05].

The ground records that state the rows: `C1` [PDF1.p089.q06]; `C2` [PDF1.p089.q05]; `C3` [PDF1.p110.q06]; `C4` [PDF1.p021.q04];
`C5` [PDF1.p089.q04]; `C6` [PDF1.p089.q02]; `C7` [PDF1.p089.q02]; `C8` [PDF1.p089.q11]; `C9` [PDF1.p089.q01]; `C10`
[PDF1.p089.q12]; `C11` [PDF1.p089.q07] [PDF1.p089.q08]; `C12` [PDF1.p089.q09] [PDF1.p089.q10]; `C13` [PDF1.p030.q05]; `C14`
[PDF1.p030.q06].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.anthracnose-outbreak` | `air-temp` | triangle | undetermined | 28 | 28 | undetermined | source | PDF1.p089.q06 | the hot and humid condition at around 28 °C; no phase is named |
| `air-temp.anthracnose-optimum` | `air-temp` | triangle | undetermined | 23 | 23 | undetermined | source | PDF1.p089.q05 | the optimum temperature for the development of the disease; no phase is named |
| `air-temp.anthracnose-growth` | `air-temp` | trapezoid | undetermined | 28 | 32 | undetermined | source | PDF1.p110.q06 | the growth temperature of the pathogen in the summary table |
| `air-temp.anthracnose-mid-to-high` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | "mid-to-high temperature" [PDF1.p021.q04]; no number |
| `air-temp.anthracnose-hot` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a hot, humid environment that persists [PDF1.p089.q04]; no number |
| `substrate-water.anthracnose-over-wet` | `substrate-water` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | over-wet soil [PDF1.p089.q02]; no number |
| `air-temp.anthracnose-agency` | `air-temp` | trapezoid | undetermined | 25 | 30 | undetermined | source | W142.q03 | hot and humid condition of the agency |
| `air-temp.anthracnose-florida` | `air-temp` | right | undetermined | 25 | n/a | n/a | source | W562.q01 | growth best above 25 °C |

## Measures

- **Light and ventilation**: light admission and ventilation are kept good, and a pesticide is sprayed [PDF1.p088.q03].
- **Nursery and greenhouse**: the hot, over-wet conditions are removed during the raising of seedlings, condensation inside the
  greenhouse is prevented, and a silicate product is applied as a drench [PDF1.p089.q03].
- **Products**: the source names two products for safe spraying [PDF1.p089.q03]; a product name is a regulated fact and is
  checked against the pesticide register of the country before use.
- **Irrigation**: excessive irrigation and furrow irrigation call for caution (PDF1 p89).

## Measures by practice

The table states for which practice a measure of the further sources stands. A measure of the section above that names a product is used under a practice only where the register or the certifier permits it.

| practice | measure | source |
|---|---|---|
| pesticide-free | rain cover over the nursery, drip irrigation, watering in the morning, removal of plants around a diseased one | [W567.q04] [W562.q15] [W568.q05] [W568.q07] |
| pesticide-free | in a Korean nursery study, a calendar with Bacillus velezensis and sodium silicate; Trichoderma harzianum before planting with B. velezensis gave control similar to the chemical calendar | [W871.q03] [W871.q07] |
| conventional | weekly protectant sprays slow the spread and do not stop symptoms in an infected plant | [W562.q13] [W562.q14] |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | `establishment` | higher | elicited | PDF1.p054.q06 | second in the list of diseases of the establishment stage |
| stage | `harvest` | higher | elicited | PDF1.p054.q18 | fourth in the list of diseases of late growth |
| season | `summer` | higher | elicited | PDF1.p030.q04 | occurs heavily from July to September |
| season | `autumn` | higher | elicited | W157.q21 | requests for diagnosis highest in October |
| cultivar | `CV_SEOLHYANG` | higher | elicited | PDF1.p004.q07 | weak against anthracnose |

## Limits

- The values of the summary table of diseases (PDF1 p110) are a summary of the table; the table is collapsed in the text
  extracted by OCR.
- The environmental conditions of an outbreak such as the entry of rainwater and the over-wet state under water-curtain
  insulation are extended by adding units of knowledge to `grounded_in`.
- The two product names of the source are not rendered in this unit.
- The source states three temperatures that do not agree: 23 °C as the optimum of development [PDF1.p089.q05], around 28 °C as
  the condition of the outbreak [PDF1.p089.q06] and 28 to 32 °C as the growth temperature of the pathogen [PDF1.p110.q06]. Each
  keeps a term of its own, and the rows share one group. Rows `C2` and `C3` read the temperature alone, because their records
  name no humidity, so a dry house at 23 °C raises the score as well.
- The source gives no number for "humid"; the rows read the term `rh.excess`, whose statement on excess humidity and diseases in
  general names about 85 % [PDF1.p001.q04]. It gives no number for "mid-to-high temperature", for the persistence of the hot and
  humid state and for over-wet soil, so rows `C4` to `C6` are not evaluated.
- Rows `C7` to `C14` have no quantitative source and stay with observation. The registry holds no observation item for
  irrigation, fertilization and field hygiene; rows `C7` to `C10` place them under the unusual treatments of `OBS_NONNUTRIENT`.
- The prior of the season takes the value `summer` for July to September; September lies outside that value.
- The prior of the autumn rests on the number of requests for diagnosis to one institute of Chungnam [W157.q21], which is no
  incidence of fields.
