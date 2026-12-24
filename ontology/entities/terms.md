---
type: registry
title: "Quantities and graded terms"
status: draft
---
# Quantities and graded terms

## Summary

This registry holds the quantities that a condition reads and the terms that grade them. A term is a fuzzy set over one quantity:
a value belongs to it with a degree between 0 and 1. A row of a diagnosis names a term with a phase of the day, as
`night:rh.excess`. The form of a term and the rule of origin are stated in [`../ONTOLOGY.md`](../ONTOLOGY.md), section Uncertainty,
and the computation in [`../rules/graded-evidence.md`](../rules/graded-evidence.md). A term that only one diagnosis uses stands in
a table of the same form under the heading `## Terms` of that diagnosis.

## Quantities

A quantity is measured over the period of a case. The columns `day`, `night` and `all` name the feature of
[`features.md`](features.md) that holds its value in that phase: the mean of the phase, and for `height-gain` and `plant-height`
the change over the period and the last observation of the period. `min` and `max` bound the values a breakpoint can take.
`margin` is the default `D-MARGIN`: the distance at which the computation places a breakpoint that no source gives; it has the
origin `assumed`, and a quantity with the margin `undetermined` evaluates only terms whose breakpoints are all stated. A quantity
stands here only for a feature of the registry that a condition of a source reads.

| quantity | unit | day | night | all | min | max | margin |
|---|---|---|---|---|---|---|---|
| `air-temp` | °C | `FT_DAYTEMP` | `FT_NIGHTTEMP` | n/a | -20 | 50 | 2 |
| `rh` | % | `FT_DAY_RH` | `FT_NIGHT_RH` | `FT_RH` | 0 | 100 | 5 |
| `day-night-difference` | °C | n/a | n/a | `FT_DIF` | 0 | 30 | undetermined |
| `co2` | ppm | n/a | n/a | `FT_CO2` | 0 | 5000 | undetermined |
| `substrate-temp` | °C | n/a | n/a | `FT_RT` | -5 | 45 | 1 |
| `substrate-ec` | dS/m | n/a | n/a | `FT_REC` | 0 | 10 | 0.2 |
| `substrate-water` | % | n/a | n/a | `FT_RWC` | 0 | 100 | undetermined |
| `supply-ec` | dS/m | n/a | n/a | `FT_EC_SUPPLY` | 0 | 10 | 0.2 |
| `supply-ph` | pH | n/a | n/a | `FT_PH` | 0 | 14 | 0.2 |
| `height-gain` | cm | n/a | n/a | `FT_DH` | -50 | 50 | undetermined |
| `plant-height` | cm | n/a | n/a | `FT_LASTH` | 0 | 100 | undetermined |

## Terms

The degree of a `trapezoid` rises from `a` to `b`, is 1 from `b` to `c` and falls to 0 at `d`; a `triangle` has `b` equal to `c`.
A term `right` ("x or above") is 0 up to `a` and 1 from `b`; a term `left` ("x or below") is 1 up to `c` and 0 from `d`. A term
`word` has no number and is not evaluated. Each number of a row stands in the record of one of the ground ids of its `basis`.

A term is a set over its quantity, and the row of a diagnosis chooses the phase. A term whose statement names the day or the
night carries the phase in its name (`air-temp.day-optimum`, `air-temp.night-high`) and is read only in that phase; a term whose
statement names no phase serves both. A term stands for the statement of its basis and is not stretched to another statement:
a row uses it only when the row renders that statement.

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.gray-mold-range` | `air-temp` | trapezoid | undetermined | 15 | 20 | undetermined | source | PDF1.p086.q06 | the range in which gray mold occurs mainly |
| `air-temp.powdery-range` | `air-temp` | trapezoid | undetermined | 20 | 25 | undetermined | source | PDF1.p087.q01 | the range of heavy occurrence of powdery mildew |
| `air-temp.low` | `air-temp` | left | n/a | n/a | 5 | undetermined | source | PDF1.p002.q01, PDF1.p016.q11 | growth stops at 5 °C or below, and from 5 °C or below cold injury sets in; neither statement names a phase |
| `air-temp.high` | `air-temp` | right | undetermined | 30 | n/a | n/a | source | PDF1.p002.q03 | growth stops at a high temperature of 30 °C or above; the statement names no phase |
| `air-temp.day-optimum` | `air-temp` | trapezoid | undetermined | 23 | 26 | undetermined | source | PDF1.p016.q08 | the optimal temperature of growth by day is 23 to 26 °C; a term of the phase day |
| `air-temp.day-high` | `air-temp` | right | 28 | 30 | n/a | n/a | source | PDF1.p015.q08, PDF1.p002.q03 | the day is ventilated so that it does not exceed 28 °C, a statement on early growth; growth stops at 30 °C or above; a term of the phase day |
| `air-temp.night-optimum` | `air-temp` | trapezoid | 5 | 8 | 10 | undetermined | source | PDF1.p008.q01, PDF1.p016.q12 | the lowest limit of the winter night is 5 °C and the night is managed at 8 to 10 °C; a second statement names 5 to 10 °C as adequate, so the lower edge runs from 5 to 8; a term of the phase night |
| `air-temp.night-high` | `air-temp` | right | undetermined | 17 | n/a | n/a | source | PDF1.p048.q01 | a night temperature of 17 °C or above under management that promotes growth; the statement stands under excess runners; a term of the phase night |
| `rh.excess` | `rh` | right | 85 | undetermined | n/a | n/a | source | PDF1.p001.q04 | the source names about 85 % as the night level and excess as what lies beyond it |
| `rh.low` | `rh` | left | n/a | n/a | 60 | undetermined | source | PDF1.p087.q01 | indoor humidity of 60 % or below |
| `rh.dry` | `rh` | left | n/a | n/a | 50 | 60 | source | PDF1.p022.q12, PDF1.p021.q09, PDF1.p021.q10 | the humidity falls to 50 % or below under strong sunshine, which calls for caution; nutrients move at 60 to 80 %, and below that range growth is suppressed |
| `rh.adequate` | `rh` | trapezoid | undetermined | 60 | 80 | undetermined | source | PDF1.p021.q01, PDF1.p021.q09 | a relative humidity of 60 to 80 % gives good flowering and fertilization and the movement of nutrients; no phase is named |
| `substrate-temp.low` | `substrate-temp` | left | n/a | n/a | 12 | 13 | source | PDF1.p017.q01 | the low limit of the soil temperature is 12 to 13 °C, at which growth turns abnormal |
| `substrate-temp.optimum` | `substrate-temp` | trapezoid | undetermined | 18 | 20 | undetermined | source | PDF1.p017.q03 | the optimal temperature of the growth of the underground part is 18 to 20 °C |
| `substrate-temp.high` | `substrate-temp` | right | undetermined | 30 | n/a | n/a | source | PDF1.p017.q07 | the high limit of the soil temperature is 30 °C, at which growth is disturbed |
| `substrate-ec.low` | `substrate-ec` | left | n/a | n/a | 0.30 | undetermined | source | PDF3.p003.q02 | deficiency symptoms appear at an EC of the substrate of 0.30 dS/m or below, measured by the saturated-extract method |
| `substrate-ec.high` | `substrate-ec` | right | 1.2 | 1.5 | n/a | n/a | source | PDF1.p039.q01, PDF1.p038.q03 | roots turn brown from 1.2; the limit of the salt concentration is about 1.5 |
| `supply-ph.low` | `supply-ph` | left | n/a | n/a | 5.5 | undetermined | source | PDF2.p032.q02 | a pH of the substrate of 5.5 or below is named as the risk, and a pH that is too low as a cause of calcium and magnesium deficiency; the feature reads the supplied solution |
| `supply-ph.optimum` | `supply-ph` | trapezoid | undetermined | 5.6 | 6.3 | undetermined | source | PDF2.p012.q02 | the optimal pH range of a light substrate is about 5.6 to 6.3; the feature reads the supplied solution |
| `supply-ph.high` | `supply-ph` | right | undetermined | 7 | n/a | n/a | source | PDF1.p039.q04 | from a pH of 7 or above disorders occur heavily and manganese and iron run short, a statement on the supply management of elevated beds |

## Limits

- The margins are defaults of this project and no statement of a source.
- The source `PDF1` writes "EC" without a unit and without the place of measurement; the terms of `substrate-ec` read it as the EC
  of the substrate in dS/m. The statement [PDF1.p039.q01] stands on a page whose heading is the supply management of elevated
  beds [PDF1.p039.q02], so it can concern the supplied solution; which of the two it means is undetermined.
- The source `PDF1` states the temperatures of the root zone as soil temperatures; the terms of `substrate-temp` read them on the
  temperature of the substrate.
- The term `substrate-ec.low` rests on a measurement by the saturated-extract method [PDF3.p003.q02], and the feature is the
  reading of a sensor in the substrate; the two methods of measurement differ.
- The terms `supply-ph.low` and `supply-ph.optimum` rest on statements about the pH of the substrate. No feature measures the pH
  of the substrate, and `FT_PH` is the pH of the supplied solution, so a row that reads these terms reads a proxy.
- The statements [PDF1.p008.q01] and [PDF1.p016.q12] disagree on the night between 5 and 8 °C: the first manages the night at 8
  to 10 °C above a limit of 5 °C, the second names 5 to 10 °C as adequate. The term `air-temp.night-optimum` keeps both numbers as
  the ends of its lower edge.
- The lower breakpoint of `air-temp.day-high` comes from a statement on the early period of growth [PDF1.p015.q08]; the source
  names no limit of the day for the other periods.
- The statement of `air-temp.night-high` stands under excess runners [PDF1.p048.q01]. The source states no number for a night
  temperature that causes overgrowth; it states in words that a high night temperature on cloudy days makes overgrowth more
  severe [PDF1.p042.q03].
- The terms `rh.low` and `rh.dry` grade the same quantity by two statements: 60 % or below in the statement on powdery mildew
  [PDF1.p087.q01], and 50 % or below with the range of 60 to 80 % in the statements on the management of humidity
  [PDF1.p022.q12] [PDF1.p021.q09]. Each serves the rows that render its statement.
- The registry holds no term of an adequate EC of the substrate, because no record states such a range. The range 0.90 to 1.10
  of [PDF3.p016.q01] stands in a table of EC classes by method of measurement, and the units that cite it read its class as
  wilting and yellowing of the leaf margins.
- The registry holds no term over `day-night-difference`, `co2`, `substrate-water`, `supply-ec`, `height-gain` and
  `plant-height`. A term over one of them stands with the diagnosis whose statement it renders. The source names 25 cm as the
  standard of the plant height [PDF1.p042.q01], and no record states a number for a gain of the plant height.
- The features are means over the whole period of a case. A condition that needs the shortest or the longest value of a phase has
  no feature yet.
