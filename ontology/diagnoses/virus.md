---
id: DX_VIRUS
type: diagnosis
title: "Virus risk"
status: draft
aliases: [DGN_VIRUS]
sources: [PDF1]
confidence: low
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [DIS_VIRUS]
  consumes: [terms]
---
# Virus risk

## Summary

`DX_VIRUS` is the risk that virus disease occurs, vectored by aphids and through the infection of young plants. The diagnosis
is based on conditions of knowledge: it is evaluated when its observations and conditions hold. Its threshold conditions are
grounded in the unit [`../knowledge/diseases/virus.md`](../knowledge/diseases/virus.md) (`DIS_VIRUS`). Infection takes place
when a virus-carrying aphid sucks sap [PDF1.p081.q01], and young plants with weak immunity are infected [PDF1.p081.q02].

## Conditions

- **Aphid vector** (requires observation, `OBS_PEST`): infection takes place when a virus-carrying aphid sucks sap
  [PDF1.p081.q01]. The white aphid in particular is a pest of multiple infection [PDF1.p082.q01]. The growth temperature is
  20 to 30 °C: the row of the summary table of diseases for virus disease gives a virus as pathogen and a growth temperature
  of 20 to 30 [PDF1.p110.q05].
- **Infection of young plants; diseased residue and seed**: young plants with weak immunity are infected [PDF1.p081.q02]. In
  the summary table of diseases the primary transmission is by diseased residue and seed, the secondary transmission is by
  aphids, seed aphids and sap, and the degree of damage is +++ [PDF1.p110.q05].
- **Viruses**: four viruses occur: strawberry mottle virus, strawberry mild yellow edge virus, strawberry crinkle virus and
  strawberry vein banding virus [PDF1.p081.q03].
- **Confirmation** (requires observation): the infection is confirmed with a virus diagnostic kit [PDF1.p081.q04].
- **Symptoms on the leaves and the plant** (requires observation, `OBS_IMAGE`): establishment is poor and patterns form on
  the leaves [PDF1.p081.q05]. The leaves shrink and curl, and growth declines [PDF1.p081.q06]. The leaf tips become pointed
  [PDF1.p081.q07]. The difference in elongation between plants becomes large [PDF1.p081.q08].
- **Symptoms on the fruit** (requires observation, `OBS_IMAGE`): even when fruit sets, the fruit does not elongate
  [PDF1.p081.q09]. The fruit becomes deformed or small, and the yield decreases [PDF1.p081.q10].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_PEST=virus-carrying-aphids-present` | mean | undetermined | n/a | n/a | none | `aphids-seen` |
| `C2` | supports | `obs:OBS_PEST=white-aphids-present` | mean | undetermined | n/a | n/a | none | `aphids-seen` |
| `C3` | supports | `any:air-temp.virus-growth` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_STAGE=young-plants` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `obs:OBS_NONNUTRIENT=diseased-residue-left-in-place` | mean | undetermined | n/a | n/a | none | `primary-transmission` |
| `C6` | supports | `obs:OBS_NONNUTRIENT=diseased-seed-used` | mean | undetermined | n/a | n/a | none | `primary-transmission` |
| `C7` | supports | `obs:OBS_MICROBE_TEST=virus-kit-positive` | mean | undetermined | n/a | n/a | none | `C7` |
| `C8` | supports | `obs:OBS_SYMPTOM_PATTERN=poor-establishment` | mean | undetermined | n/a | n/a | none | `C8` |
| `C9` | supports | `obs:OBS_SYMPTOM_PATTERN=patterns-on-leaves` | mean | undetermined | n/a | n/a | none | `leaf-symptom` |
| `C10` | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-shrunken-and-curled` | mean | undetermined | n/a | n/a | none | `leaf-symptom` |
| `C11` | supports | `obs:OBS_SYMPTOM_PATTERN=leaf-tips-pointed` | mean | undetermined | n/a | n/a | none | `leaf-symptom` |
| `C12` | supports | `obs:OBS_SYMPTOM_PATTERN=poor-growth` | mean | undetermined | n/a | n/a | none | `growth` |
| `C13` | supports | `obs:OBS_EXTENT_TREND=uneven-elongation-between-plants` | mean | undetermined | n/a | n/a | none | `growth` |
| `C14` | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-not-elongating` | mean | undetermined | n/a | n/a | none | `fruit-symptom` |
| `C15` | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-deformed-or-small` | mean | undetermined | n/a | n/a | none | `fruit-symptom` |

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.virus-growth` | `air-temp` | trapezoid | undetermined | 20 | 30 | undetermined | source | PDF1.p110.q05 | the growth temperature of virus disease in the summary table; no phase is named |

## Differential

- **After the observation**: the diagnosis is differentiated by
  [`../rules/differential-exclusion.md`](../rules/differential-exclusion.md).

## Measures

- **Planting material**: virus-free plants from tissue culture are used [PDF1.p082.q02].
- **Aphid control**: aphids are controlled throughout the whole growing period [PDF1.p082.q03].
- **Netting**: where possible, the crop is covered with cheesecloth netting in March and April [PDF1.p082.q04].
- **Ventilation**: ventilation windows and ventilation fans are installed inside the facility [PDF1.p082.q05].
- **Mitigating agents**: an appropriate virus-mitigating agent is used [PDF1.p083.q01].

## Limits

- The only numeric criterion is the growth temperature of 20 to 30 °C of virus disease in the summary table of diseases
  (PDF1 p110); it is a summary of a table row.
- The Korean originals name no observation id for this diagnosis; `OBS_PEST` and `OBS_IMAGE` are the observations of the
  registry of features, and they are named here for the observation of the vector aphids and for the photograph of the
  symptom that the originals require.
- The cell of the secondary transmission in the summary table reads literally aphids, seed aphids, sap [PDF1.p110.q05]; how
  its words divide is undetermined.
- The four names of the viruses are rendered by the established English names that correspond to the Korean names of the
  source; the source gives no Latin or English name.
- The statement on the white aphid [PDF1.p082.q01] is translated literally; the source does not explain the term multiple
  infection.
- The conditions of management, among them virus-free plants, the cover of cheesecloth netting and the mitigating agents,
  are extended by adding units of knowledge to `grounded_in`.
- The row `C3` reads the growth temperature of the summary table. The source does not state that the disease occurs more
  often in this range, and most warm periods lie in it, so the row separates this diagnosis from few others; the vector, the
  kit and the symptoms stay with observation.
- The registry of features holds no item for a virus diagnostic kit. The row `C7` names `OBS_MICROBE_TEST`, the nearest
  item. The source states that the kit confirms the infection [PDF1.p081.q04]; the list of expressions holds no level for
  that wording, so the strength stays `undetermined`.
- Whether an aphid carries a virus is not visible; the row `C1` presupposes that the carrier is known.
- The registry of features holds no observation item for the history of fertilization, irrigation and management. The rows
  on that history name `OBS_NONNUTRIENT`, whose question on an unusual treatment is the nearest item.
- The rows name `OBS_SYMPTOM_PATTERN` for the form of a symptom that the prose assigns to `OBS_IMAGE`; an image is one way
  to observe it.
