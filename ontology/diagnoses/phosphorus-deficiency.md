---
id: DX_P_DEF
type: diagnosis
title: "Phosphorus deficiency"
status: draft
aliases: [DGN_P_DEF]
sources: [PDF2, PDF3]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [NUT_P]
  consumes: [terms]
---
# Phosphorus deficiency

## Summary

`DX_P_DEF` is the deficiency of phosphorus. Its threshold conditions are grounded in the unit
[`../knowledge/nutrients/macro/P.md`](../knowledge/nutrients/macro/P.md) (`NUT_P`). The diagnosis rests on knowledge conditions
and is evaluated when its observations and conditions hold. Phosphorus (P) is a mobile element, so the deficiency appears first
on the old, lower leaves: the leaves turn purple and yellow, starting from the old leaves [PDF3.p017.q02]. The lowest limit of
the leaf content for a harvest is about 0.3% (PDF2 p2).

## Conditions

- **Site of the symptom, localization by mobility (requires observation)**, `OBS_SYMPTOM_PART` (old leaf): the symptom starts on
  the old, lower leaves. Phosphorus is a mobile element; the leaves turn purple and yellow, starting from the old leaves
  [PDF3.p017.q02], and the blade of the old leaves turns purple [PDF3.p022.q01].
- **Pattern of the symptom, three features in the strawberry (requires observation)**, `OBS_SYMPTOM_PATTERN` (reddening,
  chlorosis): first, the lower leaves yellow or whiten as in nitrogen deficiency, but the yellowed part dies right after the
  yellowing, in contrast with nitrogen deficiency; second, the lower leaves are a dark green with little gloss, or purple by the
  accumulation of anthocyanin; third, the maturation of the fruit is delayed and the development of the stigma of the pistil is
  suppressed (PDF2 p2) (PDF2 p64).
- **Growth**: growth is suppressed, the development of the roots and the emergence of new leaves are poor, and the stems become
  thin (PDF2 p2) (PDF3 p22).
- **pH of the supplied solution or of the substrate, the pH that induces the deficiency**, `FT_PH` (pH of the supplied nutrient
  solution): the availability of phosphorus falls sharply under strongly acid or alkaline conditions; the target of the
  correction is about 6.0, weakly acid (PDF3 p21) (PDF3 p23). Under strongly acid conditions phosphorus binds with aluminum (Al)
  and iron (Fe) into an insoluble precipitate (PDF2 p8).
- **Availability in the soil**: the availability decreases when the share of available phosphate is low; a higher application
  of lime (Ca) and of magnesia (Mg) promotes the insolubilization of phosphate (PDF3 p21).
- **Over-wetting and antagonism**, `FT_REC` (substrate EC) and observation: a high water content of the substrate
  (over-wetting), a high nitrate nitrogen, a high iron and a high zinc restrict or suppress the uptake of P (PDF2 p42 to p43).
- **Antagonism with the trace metals**: phosphate is antagonistic to the trace metals Fe, Zn and Cu; an excess of P induces
  their deficiency (PDF2 p2) (PDF3 p5).
- **Tissue content, leaf analysis (requires observation)**, `OBS_TISSUE`: a leaf content below 0.3% P, the lowest limit for a
  harvest, points toward a deficiency; the normal content is 0.1 to 0.5% (PDF2 p2).
- **Concentration in fertigation**: in fertigation the concentration of phosphorus is not to exceed 10 to 15 ppm
  (PDF2 p42 to p43).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `obs:OBS_SYMPTOM_PART=old-lower-leaves & obs:OBS_SYMPTOM_PATTERN=leaves-purple` | mean | undetermined | n/a | n/a | none | `lower-leaf-color` |
| C2 | supports | `obs:OBS_SYMPTOM_PART=old-lower-leaves & obs:OBS_SYMPTOM_PATTERN=leaf-yellowing-then-immediate-death` | mean | undetermined | n/a | n/a | none | `lower-leaf-color` |
| C3 | supports | `obs:OBS_SYMPTOM_PART=old-lower-leaves & obs:OBS_SYMPTOM_PATTERN=leaves-dull-dark-green` | mean | undetermined | n/a | n/a | none | `lower-leaf-color` |
| C4 | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-dark-green` | mean | undetermined | n/a | n/a | none | `lower-leaf-color` |
| C5 | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-red` | mean | weak | elicited | PDF2.p002.q21 | at times | `reddening` |
| C6 | supports | `obs:OBS_SYMPTOM_PATTERN=stems-red` | mean | weak | elicited | PDF2.p002.q21 | at times | `reddening` |
| C7 | supports | `obs:OBS_SYMPTOM_PATTERN=maturity-delayed` | mean | undetermined | n/a | n/a | none | C7 |
| C8 | supports | `obs:OBS_SYMPTOM_PATTERN=pistil-stigma-underdeveloped` | mean | undetermined | n/a | n/a | none | C8 |
| C9 | supports | `obs:OBS_SYMPTOM_PATTERN=poor-growth` | mean | undetermined | n/a | n/a | none | C9 |
| C10 | supports | `obs:OBS_SYMPTOM_PATTERN=few-new-leaves` | mean | undetermined | n/a | n/a | none | C10 |
| C11 | supports | `obs:OBS_SYMPTOM_PATTERN=stem-thin` | mean | undetermined | n/a | n/a | none | C11 |
| C12 | supports | `obs:OBS_ROOT=poor-root-development` | mean | undetermined | n/a | n/a | none | C12 |
| C13 | supports | `all:supply-ph.phosphorus-strongly-acid` | mean | undetermined | n/a | n/a | none | `supply-ph` |
| C14 | supports | `all:supply-ph.phosphorus-alkaline` | mean | undetermined | n/a | n/a | none | `supply-ph` |
| C15 | supports | `obs:OBS_NONNUTRIENT=substrate-over-wet` | mean | undetermined | n/a | n/a | none | C15 |
| C16 | supports | `all:substrate-temp.phosphorus-uptake-low` | mean | undetermined | n/a | n/a | none | `substrate-temp` |
| C17 | supports | `obs:OBS_TISSUE=leaf-phosphorus-below-0-3-percent` | mean | undetermined | n/a | n/a | none | C17 |
| C18 | opposes | `obs:OBS_SYMPTOM_PATTERN=leaves-reddish-purple-after-low-temperature` | mean | undetermined | n/a | n/a | none | C18 |

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `supply-ph.phosphorus-strongly-acid` | `supply-ph` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | the availability of phosphate falls when the soil is strongly acid [PDF3.p021.q01] [PDF2.p008.q01]; the source gives no number |
| `supply-ph.phosphorus-alkaline` | `supply-ph` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | the availability of phosphate falls when the soil is alkaline [PDF3.p021.q01]; the source gives no number |
| `substrate-temp.phosphorus-uptake-low` | `substrate-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | phosphate is among the nutrients whose uptake falls most markedly when the cultivation temperature is managed low [PDF2.p018.q03]; the source gives no number and does not name the root zone |

## Differential

- **Purple of phosphorus deficiency against the reddish purple of low temperature (anthocyanin)**: the purple of the old leaves
  also appears through the fall of translocation at low temperature (proper temperature 13 °C, marked fall at 6 °C or below;
  [`DX_POOR_COLOR`](poor-color.md)). Phosphorus deficiency is accompanied by suppressed elongation together with a dark green
  and a delayed maturation (PDF2 p56) (PDF2 p65).
- **Causal factor (weak ground)**: the aluminum injury (Al toxicity) of strongly acid soil aggravates phosphorus deficiency
  through the insolubilization of phosphate within the plant; see
  [`../knowledge/nutrients/harmful/Al.md`](../knowledge/nutrients/harmful/Al.md) (PDF2 p8). The unit is a candidate to
  reinforce `grounded_in`.

## Measures

- **Fertilization and soil acidity**: phosphate is applied at a high concentration after transplanting, because the young
  seedling stage requires a high concentration, and the soil acidity is corrected to about 6.0, weakly acid (PDF3 p23).
- **Over-wetting**: the frequency of irrigation is reduced and a substrate with a low water-holding capacity is used, when
  over-wetting is the cause of the suppression (PDF2 p42 to p43).

## Limits

- The source gives the lowest limit of the leaf content for a harvest as about 0.3% and the normal content as 0.1 to 0.5%; the
  two values are kept as written (PDF2 p2).
- The ground of the aluminum injury as a causal factor is weak; the unit of aluminum is not yet in `grounded_in`.
- Apart from two ground ids, the statements of the prose carry page references only. The row C1 renders [PDF3.p017.q02] and
  [PDF3.p022.q01]; C2, C3 and C8 render [PDF2.p064.q03], C4, C5 and C6 [PDF2.p002.q21], C7 [PDF2.p064.q03] and
  [PDF2.p002.q20], C9, C10 and C12 [PDF2.p002.q20], C11 [PDF3.p022.q02], C13 [PDF3.p021.q01] and [PDF2.p008.q01], C14
  [PDF3.p021.q01], C15 [PDF2.p042.q01], C16 [PDF2.p018.q03], C17 [PDF2.p002.q22] and C18 [PDF2.p065.q03].
- A new ground is added as a unit of knowledge to `grounded_in`.
- The symptoms have no quantitative source and stay with observation. The strongly acid and the alkaline reaction and the low
  cultivation temperature are words without a number, so no feature of a farm evaluates this diagnosis; the correction target of
  about 6.0 [PDF3.p023.q01] is a target of management and no bound of the deficiency.
- The two statements on low temperature stand side by side: the uptake of phosphate falls at a low cultivation temperature
  [PDF2.p018.q03], and the reddish purple of the leaves by low temperature is no symptom of phosphorus deficiency [PDF2.p065.q03].
- High concentrations of nitrate nitrogen, iron and zinc in the substrate have no quantity in the registry, so they stay in the
  prose.
