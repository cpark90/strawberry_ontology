---
id: DX_FE_TOX
type: diagnosis
title: "Iron toxicity"
status: draft
aliases: [DGN_FE_TOX]
sources: [PDF1, PDF2, PDF3]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [NUT_FE]
---
# Iron toxicity

## Summary

This diagnosis holds the conditions of iron toxicity (iron excess), grounded in the unit of knowledge `NUT_FE` ([`../knowledge/nutrients/micro/Fe.md`](../knowledge/nutrients/micro/Fe.md)). It is a diagnosis by knowledge conditions: it is evaluated when its observations and conditions hold. The excess follows an excessive supply of iron, such as the spraying of iron supplements at high concentration and the excessive drenching of the liquid fertilizer for fruiting [PDF1.p062.q01]. The excess symptom first appears on the lower leaves [PDF2.p077.q01], and growth begins to be inhibited at iron fertilization concentrations of 0.5 mM or more [PDF2.p077.q02].

## Conditions

- **History of an excessive supply of iron**: an excessive supply of iron, such as the spraying of iron supplements at high concentration and the excessive drenching of the liquid fertilizer for fruiting [PDF1.p062.q01]. Requires observation: the fertilization concentration (mM) or a tissue analysis (`OBS_TISSUE`), and the history of iron fertilization. The raw CSV of a farm holds no amount of iron fertilization, so the condition is confirmed by the history and by a tissue analysis.
- **Browning of the margins and the veins of the lower leaves**: the margins of the lower leaves turn brown, dark brown spots appear along the veins of the lower leaves, and the young leaves turn yellowish white overall [PDF1.p062.q02] [PDF1.p062.q04]. In the cultivar Seolhyang (4 mM treatment) the excess symptom first appears on the lower leaves [PDF2.p077.q01]; in the cultivar Maehyang it appears as browning of the margins of the leaf blades of the lower leaves [PDF2.p078.q01]. Requires observation (`OBS_SYMPTOM_PART`, `OBS_SYMPTOM_PATTERN`): browning of the lower leaves, brown spots along the veins, yellowish-white discoloration of the young leaves.
- **Inhibited elongation and browning of the roots**: under iron excess the elongation of the roots is inhibited and the roots turn brown [PDF1.p062.q03] [PDF1.p062.q04]. Requires observation (`OBS_ROOT`): the elongation and the color of the roots.
- **Leaf scorch**: a drench of iron at high concentration carries the risk of leaf scorch (burning of the leaves); after a drench, water is sprinkled to wash the leaves so as to prevent leaf scorch by iron [PDF3.p011.q01].
- **Proxy (raises the risk, confirms nothing)**: when the EC of the supplied solution (`FT_EC_SUPPLY`), the pH of the supplied solution (`FT_PH`) and the substrate EC (`FT_REC`) are high, the risk of an excess of a micronutrient rises. The threshold rests on the fertilization concentration (mM), so the diagnosis is confirmed by observation only.
- **Fertilization concentration**: growth begins to be inhibited at iron fertilization concentrations of 0.5 mM or more; when peat moss with a high buffering capacity is used as the growing medium, growth is not inhibited even at an iron fertilization concentration of 2.0 mM [PDF2.p077.q02]. The threshold therefore changes with the buffering capacity of the growing medium. In the 4 mM treatment the lower leaves of Seolhyang and of Maehyang turn brown, with a difference of severity between the cultivars (PDF2 p77) (PDF2 p78).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_NONNUTRIENT=iron-supplement-spray-high-concentration` | mean | undetermined | n/a | n/a | none | `iron-supply-history` |
| `C2` | supports | `obs:OBS_NONNUTRIENT=fruiting-liquid-fertilizer-over-drenched` | mean | undetermined | n/a | n/a | none | `iron-supply-history` |
| `C3` | supports | `obs:OBS_SYMPTOM_PART=symptom-starts-on-lower-leaves` | mean | undetermined | n/a | n/a | none | `lower-leaf-symptom` |
| `C4` | supports | `obs:OBS_SYMPTOM_PATTERN=lower-leaf-margin-browning` | mean | undetermined | n/a | n/a | none | `lower-leaf-symptom` |
| `C5` | supports | `obs:OBS_SYMPTOM_PATTERN=dark-brown-spots-along-veins-lower-leaves` | mean | undetermined | n/a | n/a | none | `lower-leaf-symptom` |
| `C6` | supports | `obs:OBS_SYMPTOM_PATTERN=leaf-scorch-after-iron-drench` | mean | undetermined | n/a | n/a | none | `C6` |

The ground records that state the conditions of the rows: `C1` [PDF1.p062.q01]; `C2` [PDF1.p062.q01]; `C3` [PDF2.p077.q01]; `C4` [PDF1.p062.q02] [PDF2.p078.q01]; `C5` [PDF1.p062.q02]; `C6` [PDF3.p011.q01].

## Differential

- **Direction of the antagonism (the opposite causation)**: an excess of heavy metals (Mn, Cu, Zn) and an excess of phosphate induce iron deficiency, not iron excess (PDF2 p4). Under circumstances of an excess of Mn, Cu or Zn, [`DX_FE_DEF`](iron-deficiency.md) is evaluated in parallel and not `DX_FE_TOX`; the excess of Fe itself arises when iron is supplied directly in excess.

## Measures

- **Supply of iron**: excessive spraying of iron supplements is avoided, and the iron content is checked by a water analysis [PDF1.p062.q05].
- **After a drench**: after a drench, water is sprinkled to wash the leaves, which prevents leaf scorch (PDF3 p11).

## Limits

- No ground exists for a threshold of the tissue content of excess: the tissue threshold of the knowledge (a leaf content of 40 ppm or less, PDF2 p75) is the criterion of deficiency, and the tissue threshold of excess stays undeterminable.
- The Korean originals name the observation `OBS_TISSUE` only; `OBS_SYMPTOM_PART`, `OBS_SYMPTOM_PATTERN` and `OBS_ROOT` are the observations of the registry of features that the symptoms of the leaves and of the roots correspond to.
- The statement on the 4 mM treatment of Seolhyang and Maehyang and the statement on the direction of the antagonism carry page references only.
- Two symptoms of the prose have no row: the yellowish-white discoloration of the whole young leaves [PDF1.p062.q06] and the inhibited, brown roots [PDF1.p062.q03]. The table of PDF1 p62 lists both in its column of iron shortage and not in its column of excess, which names the two symptoms of the lower leaves and poor growth overall.
- Every condition stays with observation; no sensor reads one. The iron fertilization concentration in mM [PDF2.p077.q02] has no quantity in the registry of terms, and the proxy by the EC and the pH has no ground record; neither has a row.
- The registry of features holds no observation item for the history of fertilization, irrigation, cropping and harvest. The rows on that history name `OBS_NONNUTRIENT`, whose question on an unusual treatment is the nearest item.
