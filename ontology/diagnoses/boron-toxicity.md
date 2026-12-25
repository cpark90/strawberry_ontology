---
id: DX_B_TOX
type: diagnosis
title: "Boron toxicity"
status: draft
aliases: [DGN_B_TOX]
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
  grounded_in: [NUT_B]
---
# Boron toxicity

## Summary

`DX_B_TOX` is the excess of boron. Its conditions are grounded in the unit
[`../knowledge/nutrients/micro/B.md`](../knowledge/nutrients/micro/B.md) (`NUT_B`). The diagnosis rests on knowledge conditions
and is evaluated when its observations and conditions hold. Boron has to be supplied at a lower concentration than the other
micronutrients [PDF2.p090.q01], and when its uptake becomes excessive the margins of the lower leaves show abnormal symptoms
and die [PDF2.p089.q02]. The diagnosis is confirmed only by an observation: the fertilizer concentration, a tissue analysis and
the history of boron fertilization.

## Conditions

- **Narrow range of the proper concentration and over-fertilization (requires observation)**, `OBS_TISSUE`: boron has to be
  supplied at a lower concentration than the other micronutrients [PDF2.p090.q01]. Because the range of the proper concentration
  for crops is narrow, the possibility of injury by excess calls for attention [PDF3.p048.q01]; a slight excess already causes
  injury. The observation is the fertilizer concentration (mM), a tissue analysis and the history of boron fertilization: the
  raw CSV data of a farm hold no amount of boron fertilization, so the condition is confirmed by the history and by a tissue
  analysis.
- **Browning of the tips of the lower leaves that spreads inward to necrosis (requires observation)**, `OBS_SYMPTOM_PART`
  (lower leaf) and `OBS_SYMPTOM_PATTERN` (browning, necrosis, leaf drop): when the uptake of boron becomes excessive, abnormal
  symptoms appear at the leaf margin and the margin dies, and most of the injury occurs on the lower leaves [PDF2.p089.q02].
  The tissue turns dark brown and the leaf tilts outward and rolls backward; when the symptom becomes severe, the leaves drop
  [PDF2.p089.q01] [PDF2.p089.q02]. In the cultivars Maehyang and Seolhyang, from the treatment with 0.5 mM upward the tips of
  the lower leaves brown, and the browned part spreads inward and becomes necrotic [PDF2.p090.q02] [PDF2.p090.q03]; in the
  treatments with a high boron concentration of 3.0 mM or more most leaves become necrotic [PDF2.p090.q03].
- **Yellowing of the margins of the lower leaves and brown spots between the veins (requires observation)**,
  `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN`: the margins of the lower leaves yellow, brown spots arise between the veins,
  the growing point grows poorly and deforms, and the disorder occurs often at the peak of fruit enlargement [PDF1.p059.q01].
  The tips of the new leaves brown and the margins of the lower leaves turn yellowish white [PDF1.p055.q06].
- **Light and day length**: a high light intensity and long-day conditions aggravate the symptoms of boron deficiency and
  alleviate the symptoms of excess [PDF3.p046.q01]. The direction that follows is that the symptoms of excess become more
  severe under low light and short-day conditions.
- **Proxy indicators (they raise the risk and confirm nothing)**, `FT_EC_SUPPLY`, `FT_PH`, `FT_REC`: when the EC of the supplied
  solution, the pH of the supplied solution and the EC of the substrate are high, the risk of an excess of micronutrients
  grows. The threshold is based on the fertilizer concentration (mM), so the condition is confirmed by observation only.
- **Content in the plant**: the content in the plant is about 2 to 95 mg/kg [PDF2.p004.q04]. The tissue threshold of 25 ppm or
  less is the criterion of deficiency (PDF2 p88).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PART=lower-leaves & obs:OBS_SYMPTOM_PATTERN=leaf-margin-necrosis` | mean | strong | elicited | PDF2.p089.q02 | in most cases (most of the injury) | `lower-leaf-margin` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=lower-leaf-tips-brown & obs:OBS_SYMPTOM_PATTERN=necrosis-spreading-inward` | mean | undetermined | n/a | n/a | none | `lower-leaf-margin` |
| `C3` | supports | `obs:OBS_SYMPTOM_PATTERN=lower-leaf-margins-yellow` | mean | undetermined | n/a | n/a | none | `lower-leaf-margin` |
| `C4` | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-dark-brown-rolled-backward` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `obs:OBS_SYMPTOM_PATTERN=leaf-drop` | mean | undetermined | n/a | n/a | none | `C5` |
| `C6` | supports | `obs:OBS_SYMPTOM_PATTERN=most-leaves-necrotic` | mean | undetermined | n/a | n/a | none | `C6` |
| `C7` | supports | `obs:OBS_SYMPTOM_PATTERN=brown-spots-between-veins` | mean | undetermined | n/a | n/a | none | `C7` |
| `C8` | supports | `obs:OBS_SYMPTOM_PATTERN=growing-point-deformed` | mean | undetermined | n/a | n/a | none | `C8` |
| `C9` | supports | `obs:OBS_SYMPTOM_PATTERN=new-leaf-tips-brown` | mean | undetermined | n/a | n/a | none | `C9` |

The ground records that state the rows: `C1` [PDF2.p089.q02]; `C2` [PDF2.p090.q02] [PDF2.p090.q04]; `C3` [PDF1.p059.q02]
[PDF1.p055.q06]; `C4` [PDF2.p089.q01]; `C5` [PDF2.p089.q01]; `C6` [PDF2.p090.q05]; `C7` [PDF1.p059.q03]; `C8` [PDF1.p059.q02];
`C9` [PDF1.p055.q06].

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | `fruiting` | higher | elicited | PDF1.p059.q01 | occurs often at the peak of fruit enlargement |

## Differential

- **Overlap**: the browning of the tips of the lower leaves that spreads inward to necrosis can overlap with the symptoms of
  salt injury ([`DX_SALT_INJURY`](salt-injury.md)) and of the excess of other micronutrients; the history of fertilization and
  the site of the symptom differentiate them.
- **Boron deficiency**: the main symptoms of boron deficiency ([`DX_B_DEF`](boron-deficiency.md)) are the death of the growing
  point and deformed new leaves, so the site of the symptom separates the two directions: lower leaves for boron toxicity,
  growing point and new leaves for boron deficiency.
- **Narrow gap**: because the range of the proper concentration is narrow, the gap between deficiency and excess is small.

## Measures

- **Correction of an excess**: the soil pH is raised with lime, and the crop is irrigated abundantly [PDF1.p055.q07].

## Limits

- No ground exists for a tissue threshold of excess: the tissue threshold of the knowledge unit (25 ppm or less, PDF2 p88) is
  the criterion of deficiency, and the excess stays without a confirmable tissue threshold.
- The item on the proxy indicators names no source.
- The quantitative statements (browning from 0.5 mM, necrosis of most leaves from 3.0 mM) hold for the cultivars Maehyang and
  Seolhyang (PDF2 p90).
- No row has a quantitative source that a feature reads, and all rows stay with observation. The concentrations of 0.5 mM and
  3.0 mM [PDF2.p090.q03] are those of the boron treatment, for which the registry holds no quantity.
- The proxy indicators give no row, because no ground record states them. A high light intensity and long days ease the symptoms
  of excess [PDF3.p046.q01]; the registry holds no quantity for light or day length, so this gives no opposing row.
