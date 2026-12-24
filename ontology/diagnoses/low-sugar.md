---
id: DX_LOW_SUGAR
type: diagnosis
title: "Low sugar"
status: draft
aliases: [DGN_LOW_SUGAR]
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
  grounded_in: [PHY_LOW_SUGAR]
---
# Low sugar

## Summary

This diagnosis holds the conditions of the disorder low sugar, grounded in the unit of knowledge `PHY_LOW_SUGAR` ([`../knowledge/physiological/low-sugar.md`](../knowledge/physiological/low-sugar.md)). It is a diagnosis by knowledge conditions: it is evaluated when its observations and conditions hold. Low sugar arises because, from March to May, the temperature rises, the maturation and the harvest of the fruit come earlier, and the fruit is harvested before it has matured properly [PDF1.p050.q01]. The sugar content falls rapidly when water is in excess at irrigation [PDF1.p050.q03].

## Conditions

- **Early harvest of immature fruit**: from March to May the temperature rises and the maturation and the harvest of the fruit come earlier; the cause is that the fruit is harvested in this state before it has matured properly [PDF1.p050.q01] [PDF1.p050.q08].
- **Aged roots and fruit load**: the disorder arises as a symptom of the shortage of several components needed for fruiting, when the plant bears the load of fruit set with aged roots [PDF1.p050.q02] [PDF1.p050.q08].
- **Excess irrigation and reduced physical properties of the soil**: the sugar content falls rapidly when water is in excess at irrigation through a reduced buffering capacity of the soil and reduced physical properties of the growing medium [PDF1.p050.q03] [PDF1.p050.q08].
- **Symptoms**: requires observation. The sourness becomes strong and the sweetness becomes less; when the harvest is late, the fruit softens soon [PDF1.p044.q02].
- **Sugar content of Seolhyang**: the sugar content is 10 to 11 °Brix, and in winter the acidity is low and the juice is abundant, so the taste is good [PDF1.p006.q01].
- **Harvest stage**: harvesting fruit that is 80% colored is advantageous [PDF1.p044.q04].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_NONNUTRIENT=fruit-harvested-before-maturity` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_ROOT=aged-roots-under-fruit-load` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_NONNUTRIENT=excess-water-at-irrigation` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-sour-with-little-sweetness` | mean | undetermined | n/a | n/a | none | `C4` |

The ground records that state the conditions of the rows: `C1` [PDF1.p050.q01]; `C2` [PDF1.p050.q02]; `C3` [PDF1.p050.q03]; `C4` [PDF1.p044.q02].

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| season | spring | higher | elicited | PDF1.p050.q01 | from March to May |

## Differential

- **Poor color**: low sugar is a disorder of the axis of quality and is closely tied to the time of harvest and to the management of irrigation. An early end of maturation and excess irrigation are causes that it shares with poor color ([`DX_POOR_COLOR`](poor-color.md)).

## Measures

- **Foliar spray**: a sugar-enhancing product and a nutrient product for fruiting are applied as a foliar spray [PDF1.p050.q09].
- **Trace-component product and boric acid product**: a trace-component nutrient product for fruiting that raises the sugar content is sprayed, and a boric acid product of the kind that moves nutrients to the fruit is sprayed [PDF1.p044.q03].
- **Amino acid liquid fertilizer**: quality is improved with amino acid liquid fertilizer [PDF1.p046.q01].

## Limits

- The quantitative criteria are the sugar content of Seolhyang of 10 to 11 °Brix (PDF1 p6) and the recommendation to harvest at 80% coloring (PDF1 p44); no quantitative threshold exists for the expression of low sugar itself (no quantitative basis).
- The sugar content of 10 to 11 °Brix concerns the cultivar Seolhyang [PDF1.p006.q01]; this diagnosis gives no sugar content for other cultivars.
- The Korean originals name no observation id for the measurement of the sugar content and for the history of irrigation.
- Every condition stays with observation. The source names no number for the rise of the temperature from March to May or for the excess of water, and the sugar content has no quantity in the registry of terms. The rise of the temperature acts through the prior on the season.
- The registry of features holds no observation item for the history of fertilization, irrigation, cropping and harvest. The rows on that history name `OBS_NONNUTRIENT`, whose question on an unusual treatment is the nearest item.
