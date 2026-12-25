---
id: DX_MN_TOX
type: diagnosis
title: "Manganese toxicity"
status: draft
aliases: [DGN_MN_TOX]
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
  grounded_in: [NUT_MN]
---
# Manganese toxicity

## Summary

This diagnosis holds the conditions of manganese toxicity (manganese excess), grounded in the unit of knowledge `NUT_MN` ([`../knowledge/nutrients/micro/Mn.md`](../knowledge/nutrients/micro/Mn.md)). It is a diagnosis by knowledge conditions: it is evaluated when its observations and conditions hold. Steam sterilization of the growing medium increases the availability of Mn, and a higher P concentration of the growing medium promotes the uptake of Mn [PDF2.p053.q01]. In the cultivar Maehyang browning appears at the tips of the lower leaves from the 2.0 mM treatment on [PDF2.p084.q01].

## Conditions

- **Conditions that raise the availability of Mn**: steam sterilization of the growing medium increases the availability of Mn; Mn uptake is promoted when the P concentration of the growing medium rises [PDF2.p053.q01]. Requires observation: the fertilization concentration (mM) or a tissue analysis (`OBS_TISSUE`), and the history of sterilization of the growing medium. The raw CSV of a farm holds no amount of Mn fertilization, so the condition is confirmed by the history and by a tissue analysis.
- **Related condition**: the behavior of Mn changes under an excessive amount of phosphate fertilizer and an excessive application of organic matter (PDF3 p40).
- **Abnormal leaf drop and brown spots**: through excessive uptake of manganese the auxin content of the plant falls, abnormal leaf drop occurs and manganese excess appears; brown spots appear on the organs and the distribution of chlorophyll is uneven [PDF2.p004.q03] [PDF2.p004.q06]. Requires observation (`OBS_SYMPTOM_PART`, `OBS_SYMPTOM_PATTERN`): browning or necrosis of the tips and the margins of the lower leaves, leaf drop.
- **Browning, then necrosis, of the tips and the margins of the lower leaves**: as the fertilization concentration rises, the tips and the margins of the lower leaves turn brown and, in severe cases, become necrotic. In the cultivar Seolhyang the excess symptom is expressed from the 1.0 mM treatment on, as a symptom of change at the leaf margins of the lower leaves (PDF2 p84), and the leaf margins turn brown in the 4.0 mM treatment [PDF2.p084.q02]. In the cultivar Maehyang browning appears at the tips of the lower leaves from the 2.0 mM treatment on, and in the 4.0 mM treatment the margins of the leaf tips become necrotic and brown [PDF2.p084.q01].
- **Proxy (raises the risk, confirms nothing)**: when the EC of the supplied solution (`FT_EC_SUPPLY`), the pH of the supplied solution (`FT_PH`) and the substrate EC (`FT_REC`) are high, the risk of an excess of a micronutrient rises. The threshold rests on the fertilization concentration (mM), so the diagnosis is confirmed by observation only.
- **Ground of the evaluation**: the threshold rests on the fertilization concentration (mM) and on the history of the treatment of the growing medium, so most of the diagnosis requires observation. As features, the EC and the pH of the supplied solution and of the substrate are used only as proxies that raise the risk; the thresholds are not redefined here, and the branch stands in one place.

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_NONNUTRIENT=medium-steam-sterilized` | mean | moderate | elicited | PDF2.p053.q01 | increases | `C1` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=abnormal-leaf-drop` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_SYMPTOM_PATTERN=brown-spots-on-organs` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_SYMPTOM_PATTERN=uneven-chlorophyll` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `obs:OBS_SYMPTOM_PATTERN=lower-leaf-tip-browning` | mean | undetermined | n/a | n/a | none | `lower-leaf-symptom` |
| `C6` | supports | `obs:OBS_SYMPTOM_PATTERN=lower-leaf-margin-browning` | mean | undetermined | n/a | n/a | none | `lower-leaf-symptom` |
| `C7` | supports | `obs:OBS_SYMPTOM_PATTERN=leaf-tip-margin-necrosis` | mean | undetermined | n/a | n/a | none | `lower-leaf-symptom` |

The ground records that state the conditions of the rows: `C1` [PDF2.p053.q01]; `C2` [PDF2.p004.q06]; `C3` [PDF2.p004.q06]; `C4` [PDF2.p004.q06]; `C5` [PDF2.p084.q01]; `C6` [PDF2.p084.q02] [PDF2.p084.q03]; `C7` [PDF2.p084.q01].

## Differential

- **Induced antagonism (link to a parallel diagnosis of deficiency)**: an excessive fertilization with manganese inhibits the uptake of iron and induces iron deficiency. An excess of heavy metals (Mn and Cu in particular) in the medium, a rise of pH through excessive liming, and a high concentration of phosphate ions within the crop hinder the uptake and the translocation of iron (PDF2 p4); an excessive application of manganese induces the deficiency (PDF3 p34). The diagnosis is therefore linked by causation with iron deficiency ([`DX_FE_DEF`](iron-deficiency.md)) and not with `DX_FE_TOX`: when an interveinal yellowish-white discoloration of the new leaves shows under circumstances of manganese excess, `DX_FE_DEF` is evaluated in parallel.

## Measures

- **Steam sterilization**: when the growing medium is sterilized, the steam sterilization time is not made too long; the amount of steam is regulated so that the medium is sterilized at a medium temperature of about 71 °C [PDF2.p053.q02].
- **Avoidance of antagonism**: excessive fertilization with iron, calcium and magnesium fertilizers is avoided, to avoid antagonism [PDF3.p042.q01].

## Limits

- No ground exists for a threshold of the tissue content of excess: the knowledge holds no threshold of excess by leaf analysis (PDF2 p84 gives the fertilization concentration in mM), and the threshold stays undeterminable.
- In the statement on Seolhyang from the 1.0 mM treatment on (PDF2 p84) the OCR text is damaged: a word is duplicated and the table is collapsed, and the word that names the change at the leaf margins is missing. The original paraphrases the passage; it is translated literally.
- The words rendered as "the thresholds are not redefined here, and the branch stands in one place" are translated literally; the original does not name the place of the branch.
- The related condition of PDF3 p40 and the statements of the differential carry page references only.
- The Korean originals name no observation id for the symptoms; `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN` are the observations of the registry of features that the symptoms correspond to.
- The strength of `C1` rests on the word "increases", which the source says of the availability of Mn after steam sterilization and not of the occurrence of the excess symptom.
- Every condition stays with observation; no sensor reads one. The P concentration of the growing medium [PDF2.p053.q01] and the manganese fertilization concentration in mM [PDF2.p084.q01] have no quantity in the registry of terms, and the proxy by the EC and the pH has no ground record; none of them has a row.
- The registry of features holds no observation item for the history of fertilization, irrigation, cropping and harvest. The rows on that history name `OBS_NONNUTRIENT`, whose question on an unusual treatment is the nearest item.
