---
id: DX_CU_TOX
type: diagnosis
title: "Copper toxicity"
status: draft
aliases: [DGN_CU_TOX]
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
  grounded_in: [NUT_CU]
---
# Copper toxicity

## Summary

`DX_CU_TOX` is the excess of copper. Its conditions are grounded in the unit
[`../knowledge/nutrients/micro/Cu.md`](../knowledge/nutrients/micro/Cu.md) (`NUT_CU`). The diagnosis rests on knowledge
conditions and is evaluated when its observations and conditions hold. The excess arises from fungicides, copper products and
fertilizers of a high copper content [PDF1.p065.q01] [PDF2.p051.q01]. It first suppresses the elongation of the roots to an
extreme degree, while the leaves show no particular symptom [PDF2.p085.q01]. The diagnosis is confirmed only by an observation:
the fertilizer concentration, a tissue analysis, the history of copper treatments and the roots.

## Conditions

- **Excessive treatment with copper fungicides and copper products (requires observation)**, `OBS_TISSUE` and
  `OBS_SPRAY_HISTORY`: the source names three products that call for caution because of their high copper content, and an
  excessive drench with a copper product is forbidden [PDF1.p065.q01]. The excess arises when a fertilizer or a fungicide of a
  high copper content was applied, or when too much of a compound micronutrient product was mixed into the substrate as basal
  fertilizer [PDF2.p051.q01] [PDF2.p051.q02], and when the substrate contains livestock manure or the like [PDF2.p051.q02]. The
  observation is the fertilizer concentration (mM), a tissue analysis and the history of treatments with copper products: the
  raw CSV data of a farm hold no amount of copper fertilization, so the condition is confirmed by the history and by a tissue
  analysis.
- **Extreme suppression of root elongation, possibly without symptoms on the shoot (requires observation)**, `OBS_ROOT`: in the
  injury by excess the elongation of the roots is first suppressed to an extreme degree, a large amount of copper accumulates
  in the roots and hardly moves to the shoot, and no particular symptom appears on the leaves
  [PDF2.p085.q01] [PDF2.p085.q02]. In soil culture the plants often show no particular abnormal symptom in their appearance and
  only their growth is suppressed (PDF2 p85). The observation is the elongation of the roots and the suppression of the overall
  growth.
- **Browning of the tips of the lower leaves, then orange necrosis and spiral twisting (requires observation)**,
  `OBS_SYMPTOM_PART` (lower leaf) and `OBS_SYMPTOM_PATTERN` (browning, necrosis, twisting): in the cultivar Seolhyang the
  treatment with 1.0 mM showed browning at the tips of the lower leaves, and in the treatments with 2.0 mM or more the tips of
  the lower leaves turned orange and became necrotic [PDF2.p087.q01] [PDF2.p087.q02]; in the treatment with 4.0 mM browning
  between the veins appeared in the part next to the petiole [PDF2.p087.q02]. Under an excess of copper fertilizer browning
  arises at the tips of the lower leaves, and the tips turn orange and become necrotic [PDF1.p065.q03]; the leaves twist into a
  spiral [PDF1.p065.q02] [PDF1.p065.q03]. Seolhyang shows the symptoms at a higher concentration than Maehyang (PDF2 p87).
- **Proxy indicators (they raise the risk and confirm nothing)**, `FT_EC_SUPPLY`, `FT_PH`, `FT_REC`: when the EC of the supplied
  solution, the pH of the supplied solution and the EC of the substrate are high, the risk of an excess of micronutrients
  grows. The threshold is based on the fertilizer concentration (mM), so the condition is confirmed by observation only.
- **Tissue content**: a copper deficiency holds when the Cu content of the leaves is 3 ppm or less on a dry weight basis
  [PDF2.p085.q03]; this is the criterion of deficiency. The normal content in the plant is 1 to 20 mg/kg (PDF2 p4).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SPRAY_HISTORY=copper-rich-fungicide-applied` | mean | undetermined | n/a | n/a | none | `copper-applied` |
| `C2` | supports | `obs:OBS_SPRAY_HISTORY=copper-drench-excessive` | mean | undetermined | n/a | n/a | none | `copper-applied` |
| `C3` | supports | `obs:OBS_NONNUTRIENT=copper-rich-fertilizer-applied` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_NONNUTRIENT=micronutrient-mix-excess-in-substrate` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `obs:OBS_NONNUTRIENT=substrate-contains-livestock-manure` | mean | undetermined | n/a | n/a | none | `C5` |
| `C6` | supports | `obs:OBS_ROOT=root-elongation-suppressed` | mean | undetermined | n/a | n/a | none | `C6` |
| `C7` | supports | `obs:OBS_SYMPTOM_PATTERN=lower-leaf-tips-brown` | mean | undetermined | n/a | n/a | none | `lower-leaf-tips` |
| `C8` | supports | `obs:OBS_SYMPTOM_PATTERN=lower-leaf-tips-orange-necrotic` | mean | undetermined | n/a | n/a | none | `lower-leaf-tips` |
| `C9` | supports | `obs:OBS_SYMPTOM_PATTERN=interveinal-browning-next-to-petiole` | mean | undetermined | n/a | n/a | none | `C9` |
| `C10` | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-twisted-into-spiral` | mean | undetermined | n/a | n/a | none | `C10` |

The ground records that state the rows: `C1` [PDF2.p051.q01] [PDF1.p065.q01]; `C2` [PDF1.p065.q01]; `C3` [PDF2.p051.q01]; `C4`
[PDF2.p051.q01]; `C5` [PDF2.p051.q02]; `C6` [PDF2.p085.q02]; `C7` [PDF1.p065.q03] [PDF2.p087.q01]; `C8` [PDF1.p065.q03]
[PDF2.p087.q01]; `C9` [PDF2.p087.q02]; `C10` [PDF1.p065.q02].

## Mechanism

- **Accumulation in the roots**: copper accumulates in the roots first, so the suppression of growth can proceed while the
  shoot shows no symptom; the observation of the roots is the core of the diagnosis (PDF2 p85).
- **Induced deficiencies**: an excess of copper suppresses the uptake of iron and of manganese and induces their deficiency.
  An excess of heavy metals (especially Mn and Cu) in the substrate, a rise of the pH through an excess of lime, and a high
  concentration of phosphate ions in the plant hinder the uptake and the movement of iron (PDF2 p4).

## Differential

- **Parallel deficiencies**: because an excess of copper induces a deficiency of iron and of manganese, the diagnoses
  [`DX_FE_DEF`](iron-deficiency.md) and [`DX_MN_DEF`](manganese-deficiency.md) are evaluated in parallel when an interveinal
  yellowish-white discoloration of the new leaves is seen (PDF2 p4).

## Measures

- **Replacement of copper fungicides**: fungicides that contain copper are not sprayed and are replaced by a pesticide of
  another kind [PDF2.p051.q03].
- **Drench, water and nutrient products**: an excessive drench with a copper product is forbidden
  [PDF1.p065.q01] [PDF1.p065.q04]; the copper content is checked by a water quality test, and the spraying of nutrient products
  that contain copper calls for caution [PDF1.p065.q04].
- **Product names**: a product name is a regulated fact and is checked against the pesticide register of the country before
  use.

## Limits

- No ground exists for a tissue threshold of excess: the tissue threshold of the knowledge unit (3 ppm or less, PDF2 p85) is
  the criterion of deficiency, and the excess stays without a confirmable tissue threshold.
- The statement on soil culture (PDF2 p85) is narrated and not cited verbatim, because the end of the source text is cut off in
  the text extracted by OCR.
- The item on the proxy indicators names no source.
- The three product names of the source are not rendered in this unit.
- The quantitative statements (browning from 1.0 mM, orange necrosis from 2.0 mM) hold for the cultivar Seolhyang (PDF2 p87).
- No row has a quantitative source that a feature reads, and all rows stay with observation. The concentrations of 1.0, 2.0 and
  4.0 mM [PDF2.p087.q02] are those of the copper treatment, for which the registry holds no quantity.
- The proxy indicators give no row, because no ground record states them. The absence of symptoms on the leaves [PDF2.p085.q01]
  gives no row, because it separates no diagnosis by itself.
- The registry holds no observation item for fertilization and for the constituents of the substrate; rows `C3` to `C5` place
  them under the unusual treatments of `OBS_NONNUTRIENT`.
- Seolhyang shows the damage at a higher concentration than Maehyang [PDF2.p087.q05]. The statement compares two cultivars and
  names no susceptibility against the others, so it gives no prior.
