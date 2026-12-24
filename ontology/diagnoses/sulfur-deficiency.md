---
id: DX_S_DEF
type: diagnosis
title: "Sulfur deficiency"
status: draft
aliases: [DGN_S_DEF]
sources: [PDF2]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [NUT_S]
---
# Sulfur deficiency

## Summary

`DX_S_DEF` is the deficiency of sulfur. The diagnosis is based on conditions of knowledge: it is evaluated when its
observations and conditions hold. Its threshold conditions are grounded in the unit
[`../knowledge/nutrients/macro/S.md`](../knowledge/nutrients/macro/S.md) (`NUT_S`). The mark of the deficiency is that the
symptom shows strongly on the upper growth, on the new leaves, where the leaves become narrow and growth is suppressed
[PDF2.p003.q02]. The deficiency is rare in protected cultivation in Korea (PDF2 p3) (PDF2 p49).

## Conditions

- **Site of expression (localization)**: `OBS_SYMPTOM_PART` reads new leaf or upper part; requires observation. The symptom
  shows strongly on the upper growth, on the new (upper) leaves [PDF2.p003.q01] (PDF2 p3).
- **Pattern**: `OBS_SYMPTOM_PATTERN` reads suppression of growth; requires observation. The leaves become narrow, growth is
  suppressed and the cell walls thicken; protein synthesis falls and non-protein compounds become excessive (PDF2 p3).
- **Signal of antagonism**: when the nitrogen (N) concentration of the substrate is excessively high, the uptake of SO4^2- is
  suppressed: the uptake of NO3 rises and the uptake of SO4 falls (PDF2 p10) (PDF2 p49). When the amount of NO3 (nitrate
  nitrogen) applied increases, the amount of SO4^2- taken up decreases: a high N suppresses the uptake of S (PDF2 p10)
  (PDF2 p49).
- **Signal of the fertilization history** (requires observation: the composition of the supplied solution): a fertilizer
  that contains no sulfur (S) was applied and no fertilizer of a high S content was applied for a long period; magnesium
  sulfate (MgSO4) was not applied once a month or more often; the S concentration of the irrigation water is very low, so
  that there is almost no natural supply (PDF2 p49).
- **Threshold of the tissue content** (requires observation, `OBS_TISSUE`): a leaf S below 0.2%, the minimum limit of the
  leaf content for harvest, points to the deficiency; the normal content is 0.3 to 0.8% (PDF2 p3).
- **pH**: no pH threshold specific to the induction of this deficiency exists. The core factors are the fertilization (no S
  supplied) and the antagonism of nitrogen.

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PART=new-upper-leaves` | mean | undetermined | n/a | n/a | none | `upper-growth-symptom` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-narrow` | mean | undetermined | n/a | n/a | none | `upper-growth-symptom` |
| `C3` | supports | `obs:OBS_SYMPTOM_PATTERN=growth-suppressed` | mean | undetermined | n/a | n/a | none | `upper-growth-symptom` |
| `C4` | supports | `obs:OBS_NONNUTRIENT=nitrate-application-increased` | mean | undetermined | n/a | n/a | none | `nitrogen-antagonism` |
| `C5` | supports | `obs:OBS_NONNUTRIENT=substrate-nitrogen-excess` | mean | undetermined | n/a | n/a | none | `nitrogen-antagonism` |
| `C6` | supports | `obs:OBS_NONNUTRIENT=sulfur-free-fertilizer-for-long-period` | mean | undetermined | n/a | n/a | none | `C6` |
| `C7` | supports | `obs:OBS_NONNUTRIENT=magnesium-sulfate-not-applied-monthly` | mean | undetermined | n/a | n/a | none | `C7` |
| `C8` | supports | `obs:OBS_NONNUTRIENT=irrigation-water-sulfur-very-low` | mean | undetermined | n/a | n/a | none | `C8` |
| `C9` | supports | `obs:OBS_TISSUE=sulfur-below-0-2-percent` | mean | undetermined | n/a | n/a | none | `C9` |

## Differential

- **A rare deficiency**: the deficiency of S is rare in protected cultivation in Korea, and its expression on the upper part
  (narrowing, suppression of growth) can overlap with the other deficiencies that are expressed on the upper part (Fe, B, Ca,
  Cu and others). The diagnosis is therefore not concluded from the site of expression alone; the fertilization history and
  the antagonism of N are considered together (PDF2 p3) (PDF2 p49).
- **Sulfur deficiency against nitrogen deficiency**: the deficiency of N is expressed from the old (lower) leaves and the
  deficiency of S from the upper part (the new leaves), so the two are told apart by the site (PDF2 p3), compared with the
  unit [`../knowledge/nutrients/macro/N.md`](../knowledge/nutrients/macro/N.md) (PDF2 p2).

## Measures

- **Fertilizer**: a fertilizer that contains S is applied (PDF2 p49).
- **Drench**: once a month or more often, 119 to 238 g of magnesium sulfate (MgSO4·7H2O) is dissolved in 100 L of irrigation
  water and drenched into the soil (PDF2 p49).

## Limits

- The Korean originals state the rarity of the deficiency in protected cultivation in Korea once without a source and once
  under the page references of the note on differentiation (PDF2 p3) (PDF2 p49); no quoted statement of a source is recorded
  for it.
- The conditions on the fertilization history and on the antagonism are cited to two pages each (PDF2 p10) (PDF2 p49); the
  originals do not assign each statement to one page.
- A new ground is added as a unit of knowledge to `grounded_in`.
- Apart from two ground ids, the statements of the prose carry page references. The rows `C1` to `C3` render [PDF2.p003.q02]
  and [PDF2.p003.q26], `C4` [PDF2.p010.q04], `C5` [PDF2.p049.q10], `C6` [PDF2.p049.q07], `C7` [PDF2.p049.q08], `C8`
  [PDF2.p049.q09] and `C9` [PDF2.p003.q29].
- Every condition stays with observation; no sensor reads one. The source gives no pH that induces the deficiency, so
  `FT_PH` has no row.
- The source calls a leaf content of 0.2% the minimum limit for harvest [PDF2.p003.q29]; reading a content below it as the
  deficiency is a reading of this unit.
- The rarity of the deficiency in protected cultivation has no ground record, so no prior by system is stored.
- The registry of features holds no observation item for the history of fertilization, irrigation and management. The rows
  on that history name `OBS_NONNUTRIENT`, whose question on an unusual treatment is the nearest item.
