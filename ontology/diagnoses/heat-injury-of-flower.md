---
id: DX_HEAT_INJURY
type: diagnosis
title: "Heat injury of flowering and fruit set"
status: draft
sources: [W477, W736, W738, W739]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [jp]
relations:
  grounded_in: [PHY_HEAT_INJURY_OF_FLOWER_AND_FRUIT]
  consumes: [terms]
---
# Heat injury of flowering and fruit set

## Summary

This diagnosis holds the conditions of poor fruit set after heat, grounded in the unit of knowledge `PHY_HEAT_INJURY_OF_FLOWER_AND_FRUIT` ([`../knowledge/physiological/heat-injury-of-flower-and-fruit.md`](../knowledge/physiological/heat-injury-of-flower-and-fruit.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- A day and night temperature of 30/25 °C reduced clusters, flowers and fruit against 23/18 °C [W738.q01].
- The germination of pollen falls from about 40 °C [W477.q01].
- The flower is sensitive 9 to 12 days before opening and on the day of opening [W739.q02]. Requires observation (`OBS_NONNUTRIENT`).
- Flowers fail to set or fruit stay small [W738.q02] [W738.q03]. Requires observation (`OBS_SYMPTOM_PATTERN`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `day:air-temp.heat-injury-day & night:air-temp.heat-injury-night` | mean | undetermined | n/a | n/a | none | `long-heat` |
| `C2` | supports | `day:air-temp.heat-injury-severe` | mean | undetermined | n/a | n/a | none | `short-heat` |
| `C3` | supports | `obs:OBS_NONNUTRIENT=hot-day-9-to-12-days-before-flowering` | mean | undetermined | n/a | n/a | none | `short-heat` |
| `C4` | supports | `obs:OBS_SYMPTOM_PATTERN=poor-fruit-set-or-small-fruit` | mean | undetermined | n/a | n/a | none | `C4` |

The ground records that state the rows: `C1` [W738.q01]; `C2` [W477.q01]; `C3` [W739.q02]; `C4` [W738.q02] [W738.q03].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.heat-injury-day` | `air-temp` | right | 23 | 30 | n/a | n/a | source | W738.q01 | day temperature of the long heat treatment |
| `air-temp.heat-injury-night` | `air-temp` | right | 18 | 25 | n/a | n/a | source | W738.q01 | night temperature of the long heat treatment |
| `air-temp.heat-injury-severe` | `air-temp` | right | undetermined | 40 | n/a | n/a | source | W477.q01 | germination of pollen falls from about 40 °C |

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | shade and fans in heat | [W736.q15] |

## Differential

- Poor pollination is a further cause of deformed fruit; see [unpollinated-fruit.md](unpollinated-fruit.md).

## Limits

- The features are means of the day; a short hot spell below the mean is not seen, which understates the risk.
- The sources name the cultivars Nyoho, Toyonoka and Donner and no Korean cultivar.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
