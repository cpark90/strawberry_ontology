---
id: DX_ZN_TOX
type: diagnosis
title: "Zinc toxicity"
status: draft
aliases: [DGN_ZN_TOX]
sources: [PDF1, PDF2]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [NUT_ZN]
  consumes: [terms]
---
# Zinc toxicity

## Summary

`DX_ZN_TOX` is the excess of zinc. The diagnosis is based on conditions of knowledge: it is evaluated when its observations
and conditions hold. Its conditions are grounded in the unit
[`../knowledge/nutrients/micro/Zn.md`](../knowledge/nutrients/micro/Zn.md) (`NUT_ZN`). At low pH the availability of zinc
rises and its uptake increases [PDF2.p005.q01]. The excess inhibits growth, induces iron deficiency and brings the yellowing
and the death of the whole leaf [PDF1.p055.q05]. The diagnosis is confirmed only by an observation: the fertilizer
concentration (mM), a tissue analysis and the history of zinc fertilization.

## Conditions

- **Low pH and excessive fertilization (requires observation)**, `OBS_TISSUE`: at low pH the availability of zinc rises and
  its uptake increases [PDF2.p005.q01]; under acid conditions the availability of zinc is raised. The excess arises when
  fertilizers that contain zinc or compound micronutrient products are applied in excess, an excessive supply. The
  observation is the fertilizer concentration (mM) or a tissue analysis, and the history of zinc fertilization: the raw CSV
  data of a farm hold no amount of zinc fertilization, so the condition is confirmed by the history and by a tissue analysis.
- **Induced deficiency of iron and manganese, interveinal chlorosis and yellowing of the whole leaf (requires
  observation)**, `OBS_SYMPTOM_PATTERN`: an excess of zinc induces the deficiency of iron and of manganese, so that
  interveinal chlorosis appears, and it proceeds to the yellowing and the death of the whole leaf. The excess inhibits
  growth, induces iron deficiency and brings the yellowing and the death of the whole leaf [PDF1.p055.q05]. In the cultivar
  Maehyang, interveinal chlorosis and the symptoms of iron and manganese deficiency appear from the 2.0 mM treatment on
  [PDF2.p080.q01] [PDF2.p080.q03]. In the cultivar Keumhyang, the symptom that appears at 1.0 mM is that of iron deficiency;
  in the 2.0 mM treatment the early symptoms of iron and manganese deficiency appear, and in the 3.0 mM and 4.0 mM
  treatments the symptoms of calcium deficiency are expressed at the same time as those of iron and manganese deficiency
  [PDF2.p080.q04]. The observation is the interveinal chlorosis, the yellowing of the whole leaf and the symptoms of the
  deficiency of Fe and Mn.
- **Browning and blackening of the margins of the lower leaves (requires observation)**, `OBS_SYMPTOM_PART` (lower leaf):
  as the fertilizer concentration rises, the margins of the lower leaves brown and blacken inward, and the symptom spreads
  in the form of spots. In Maehyang, browning appears as spots or along the whole leaf margin, and together with it
  blackening appears inward from the margin [PDF2.p080.q02] [PDF2.p080.q03]. In the cultivar Seolhyang, at fertilizer
  concentrations of 1.0 mM or more, browning appears at the margins of the lower leaves [PDF2.p081.q01] [PDF2.p081.q02].
- **Proxy indicators (they raise the risk and confirm nothing)**, `FT_EC_SUPPLY`, `FT_PH`, `FT_REC`: when the EC of the
  supplied solution, the pH of the supplied solution and the EC of the substrate are high, the risk of an excess of
  micronutrients grows. The availability of zinc, however, grows at low pH (PDF2 p5), so the proxy of the pH can point in
  another direction and is used for reference only. The threshold is based on the fertilizer concentration (mM), so the
  condition is confirmed by observation only.
- **Tissue content**: the content in the plant is about 20 to 100 mg/kg [PDF2.p005.q02], the normal range. No ground exists
  for a tissue threshold of the excess.

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `all:supply-ph.zinc-available` | mean | moderate | elicited | PDF2.p005.q01 | increases | `supply-ph` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=interveinal-chlorosis` | mean | undetermined | n/a | n/a | none | `induced-deficiency` |
| `C3` | supports | `obs:OBS_SYMPTOM_PATTERN=iron-deficiency-symptoms` | mean | undetermined | n/a | n/a | none | `induced-deficiency` |
| `C4` | supports | `obs:OBS_SYMPTOM_PATTERN=iron-and-manganese-deficiency-symptoms` | mean | undetermined | n/a | n/a | none | `induced-deficiency` |
| `C5` | supports | `obs:OBS_SYMPTOM_PATTERN=iron-and-manganese-deficiency-symptoms & obs:OBS_SYMPTOM_PATTERN=calcium-deficiency-symptoms` | mean | undetermined | n/a | n/a | none | `induced-deficiency` |
| `C6` | supports | `obs:OBS_SYMPTOM_PATTERN=whole-leaf-yellowing-and-death` | mean | undetermined | n/a | n/a | none | `induced-deficiency` |
| `C7` | supports | `obs:OBS_SYMPTOM_PATTERN=poor-growth` | mean | undetermined | n/a | n/a | none | `C7` |
| `C8` | supports | `obs:OBS_SYMPTOM_PATTERN=leaf-browning-in-spots-or-along-whole-margin` | mean | undetermined | n/a | n/a | none | `leaf-margin` |
| `C9` | supports | `obs:OBS_SYMPTOM_PATTERN=leaf-margin-blackening-inward` | mean | undetermined | n/a | n/a | none | `leaf-margin` |
| `C10` | supports | `obs:OBS_SYMPTOM_PATTERN=lower-leaf-margin-browning` | mean | undetermined | n/a | n/a | none | `leaf-margin` |

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `supply-ph.zinc-available` | `supply-ph` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | at low pH the availability of zinc rises and its uptake increases [PDF2.p005.q01]; the source gives no number, and the feature reads the supplied solution |

## Mechanism

- **Induced antagonism**: an excess of zinc induces the deficiency of iron and of manganese, and of calcium when it is severe
  (PDF2 p80). The symptoms of the induced deficiencies can be observed before the excess of zinc itself.

## Differential

- **Parallel deficiencies**: because an excess of zinc induces the deficiency of iron and of manganese, and of calcium when
  it is severe (PDF2 p80), the diagnoses [`DX_FE_DEF`](iron-deficiency.md) (iron deficiency) and
  [`DX_MN_DEF`](manganese-deficiency.md) (manganese deficiency) are evaluated in parallel when an interveinal yellowish-white
  discoloration of the new leaves is seen, and [`DX_CA_DEF`](calcium-deficiency.md) (calcium deficiency) as well when the
  symptom worsens.

## Measures

- **Correction of the excess**: the pH is raised with lime materials to promote the insolubilization of zinc
  [PDF1.p055.q09].

## Limits

- No ground exists for a tissue threshold of excess: the sources give only the normal range (20 to 100 mg/kg, PDF2 p5), and
  the excess stays without a confirmable tissue threshold.
- The quantitative grounds hold per cultivar: the deficiency of Fe and Mn appears from 1.0 mM in Keumhyang and from 2.0 mM
  in Maehyang, and the browning of the lower leaves at 1.0 mM or more in Seolhyang (PDF2 p80) (PDF2 p81). At 1.0 mM the
  source states for Keumhyang the symptom of iron deficiency only [PDF2.p080.q04].
- The statement that the excess arises from an excessive application of fertilizers that contain zinc or of compound
  micronutrient products names no source, and the item on the proxy indicators names no source apart from (PDF2 p5).
- The statement on browning and blackening [PDF2.p080.q02] stands under the cultivar Maehyang in one Korean original and
  without a cultivar in the other; this unit keeps it under Maehyang.
- The Korean originals name the observation `OBS_TISSUE` only; `OBS_SYMPTOM_PATTERN` and `OBS_SYMPTOM_PART` are the
  observations of the registry of features that the symptoms of the leaves correspond to.
- The term of the low pH has the shape `word` and is not evaluated, so no sensor reads this diagnosis. The strength of `C1`
  rests on the word "increases", which the source says of the uptake of zinc and not of the occurrence of the excess.
- The concentrations of the zinc treatments, 1.0 to 4.0 mM [PDF2.p080.q01] [PDF2.p080.q04] [PDF2.p081.q01], have no quantity
  in the registry of terms. The rows hold the symptoms without the concentration, and they stay with observation.
- The rows do not test the cultivar: `C2`, `C8` and `C9` were stated for Maehyang, `C4` for Maehyang and Keumhyang, `C5` for
  Keumhyang and `C10` for Seolhyang.
- The excessive application of fertilizers that contain zinc and the proxy by the EC and the pH of the supplied solution and
  the EC of the substrate have no ground record and therefore no row.
