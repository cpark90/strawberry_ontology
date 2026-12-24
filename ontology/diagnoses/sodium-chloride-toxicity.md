---
id: DX_NA_CL_TOX
type: diagnosis
title: "Sodium and chloride toxicity"
status: draft
aliases: [DGN_NA_CL_TOX]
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
  grounded_in: [NUT_NA, NUT_CL]
---
# Sodium and chloride toxicity

## Summary

`DX_NA_CL_TOX` is the excess of sodium and chlorine, or salt damage. Its conditions are grounded in the units
[`../knowledge/nutrients/micro/Na.md`](../knowledge/nutrients/micro/Na.md) (`NUT_NA`) and
[`../knowledge/nutrients/micro/Cl.md`](../knowledge/nutrients/micro/Cl.md) (`NUT_CL`). It is a diagnosis by knowledge
conditions: it is evaluated when its observations and conditions hold. It is judged that the element that causes the damage of
salt accumulation is Na [PDF2.p093.q03], and Na damage appears even at a low concentration [PDF2.p093.q06]. The confirmation
needs an analysis of the irrigation water or of the tissue.

## Conditions

- **Salt-rich conditions, the coast and saline irrigation water** (requires observation, `OBS_TISSUE`: a tissue analysis of Na
  in % of the dry weight, or the concentration of Na and Cl of the irrigation water): soils that hold large amounts of salts,
  such as soils of reclaimed tidal land, in the context of salt damage (PDF2 p6); areas adjacent to the coast, and irrigation
  water whose chlorine concentration is excessively high [PDF3.p004.q01]; an excessive salt concentration of the root zone
  (PDF3 p4). It is judged that the element that causes the damage of salt accumulation is Na [PDF2.p093.q03]
  [PDF2.p093.q01]; the salts are those that contain Na, such as NaCl and Na₂SO₄. The raw CSV of a farm holds no content of Na
  or Cl, so the condition is confirmed by a water quality test of the irrigation water and by a tissue analysis.
- **White or brown drying of the margins of the old leaves, Na** (requires observation, `OBS_SYMPTOM_PART` and
  `OBS_SYMPTOM_PATTERN`): under sodium excess the leaf margins turn white or brown and dry inward, starting from the old
  leaves; as the symptom worsens it spreads over the whole leaf, and the leaf finally drops [PDF2.p093.q02].
- **Browning of the margins of the lower leaves and reduced uptake of iron, Cl** (requires observation, `OBS_SYMPTOM_PART`
  and `OBS_SYMPTOM_PATTERN`): the chlorine concentration of the irrigation water is excessively high, which damages the roots
  and lowers the uptake of other elements (PDF3 p4, a summary of the table); the reduced uptake of iron is the representative
  phenomenon [PDF3.p004.q02]. When the salt concentration of the root zone is excessive, at first the margins of the lower
  leaves brown; in a severe case they become necrotic and the whole leaf drops (PDF3 p4, a summary of the table).
- **Tissue threshold of Na** (requires observation, `OBS_TISSUE`): damage appears when the Na content of the plant is 0.1 % or
  more on a dry-weight basis, or when this content is 0.5 % or more [PDF2.p093.q05]. The conditions read this as damage at
  0.1 % or more of the dry weight, and at 0.5 % or more in a severe case.
- **Low concentrations**: Na damage appears even when the crop is grown in nutrient solution with Na₂SO₄ at 1 mg/L or below;
  even a low concentration of Na readily affects the growth of the strawberry [PDF2.p093.q06].
- **Proxies that raise the risk and confirm nothing** (`FT_EC_SUPPLY`, `FT_PH`, `FT_REC`): when the EC of the supplied
  solution, the pH of the supplied solution and the substrate EC are high, the risk of salt accumulation and of salt damage
  grows. Na and Cl cause damage even at a low concentration (PDF2 p93), so a low EC does not exclude the diagnosis. The
  confirmation is made only by the analysis of the irrigation water and of the tissue.

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `obs:OBS_NONNUTRIENT=salt-rich-soil-of-reclaimed-tidal-land` | mean | undetermined | n/a | n/a | none | salt-source |
| C2 | supports | `obs:OBS_NONNUTRIENT=area-adjacent-to-coast` | mean | undetermined | n/a | n/a | none | salt-source |
| C3 | supports | `obs:OBS_NONNUTRIENT=irrigation-water-chlorine-excessive` | mean | undetermined | n/a | n/a | none | salt-source |
| C4 | supports | `obs:OBS_SYMPTOM_PART=old-lower-leaves & obs:OBS_SYMPTOM_PATTERN=leaf-margins-white-or-brown-and-dry` | mean | undetermined | n/a | n/a | none | leaf-margin |
| C5 | supports | `obs:OBS_SYMPTOM_PART=old-lower-leaves & obs:OBS_SYMPTOM_PATTERN=leaf-margin-browning` | mean | undetermined | n/a | n/a | none | leaf-margin |
| C6 | supports | `obs:OBS_TISSUE=iron-uptake-lowered` | mean | undetermined | n/a | n/a | none | C6 |
| C7 | supports | `obs:OBS_TISSUE=sodium-0-1-percent-or-more` | mean | undetermined | n/a | n/a | none | sodium-content |
| C8 | supports | `obs:OBS_TISSUE=sodium-0-5-percent-or-more` | mean | undetermined | n/a | n/a | none | sodium-content |
| C9 | supports | `obs:OBS_NONNUTRIENT=sodium-salt-in-nutrient-solution` | mean | undetermined | n/a | n/a | none | C9 |

The ground records that state the conditions of the rows: C1 [PDF2.p006.q09]; C2 and C3 [PDF3.p004.q01]; C4 [PDF2.p093.q02]; C5
[PDF3.p004.q08]; C6 [PDF3.p004.q02]; C7 and C8 [PDF2.p093.q05]; C9 [PDF2.p093.q06].

## Differential

- **Salt injury, an overlapping diagnosis in parallel and without rank**: `DX_NA_CL_TOX` overlaps with
  [`DX_SALT_INJURY`](salt-injury.md) on the axis of the cause: the accumulation of salts, the loss of water by osmotic
  pressure and insufficient leaching. `DX_SALT_INJURY` treats the concentration injury that rests on the total EC, and
  `DX_NA_CL_TOX` treats the specific toxicity and the ion imbalance of the particular ions Na and Cl. The two are presented in
  parallel, without a rank between them. The EC thresholds, such as 1.0 for sandy soil and 1.5 for ordinary soil, are left to
  `DX_SALT_INJURY` and are not defined again here, so that the branch stands in one place.
- **Induced antagonism, a link to a parallel deficiency diagnosis**: chlorine excess lowers the uptake of iron (PDF3 p4) and
  can induce iron deficiency. When interveinal yellowish-white chlorosis of the new leaves accompanies the symptoms,
  [`DX_FE_DEF`](iron-deficiency.md) is evaluated in parallel.

## Measures

- **Leaching**: ample water is given so that the salt is leached to the groundwater [PDF2.p093.q04].
- **Drying between irrigations**: after an irrigation the soil is left to dry sufficiently until the next irrigation, which
  prevents damage to the roots from over-wetting [PDF2.p093.q04].
- **Calcium fertilizer**: applying calcium fertilizer to reduce the relative uptake of Na is also one method
  [PDF2.p093.q04].

## Limits

- No quantitative basis exists for chlorine (Cl); the statement of PDF3 p4 is qualitative, and chlorine stays a qualitative
  condition.
- The statements of PDF3 p4 on the damage to the roots, on the uptake of other elements and on the lower leaves are summaries
  of a table that is collapsed in the text extracted by OCR.
- The list of conditions cites the statement on soils of reclaimed tidal land by page (PDF2 p6); its ground record, which the row
  C1 reads, is [PDF2.p006.q09].
- The tissue threshold [PDF2.p093.q05] is translated literally: the sentence of the source names 0.1 % or more and then 0.5 %
  or more for what reads as the same content. The reading of 0.5 % as the severe case is that of the Korean conditions of
  this diagnosis, not a wording of the source.
- The Korean originals name `OBS_TISSUE` for the confirmation; they name no observation id for the leaf symptoms, and
  `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN` are the observations of the registry of features that read these symptoms.
- Every row stays with observation. The EC of the substrate, the EC and the pH of the supplied solution have no row: no ground
  record of this diagnosis states a value or a rise of them, and they remain in the prose as proxies that confirm nothing.
- The registry of features holds no quantity for the concentration of Na or of Cl in the irrigation water or in the tissue. The
  rows on the water name `OBS_NONNUTRIENT` and the rows on the tissue `OBS_TISSUE`.
