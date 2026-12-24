---
type: index
title: "Substrate"
---
# Substrate

## Scope

This directory holds the cultivation knowledge for measuring, interpreting and correcting the chemical state of the root zone of
a substrate (lightweight substrate): the EC as the total salt concentration, the pH, and the availability of nutrients. It gives
meaning, causation and prescription to the raw values, such as the substrate EC `FT_REC` and `FT_REC_MAX`: it is the causal
background of a low and of a high substrate EC and the ground of the statements on corrective fertilization.

## Sources

- **PDF2**: `reference/text/pdf2_clean.txt`, the main source, with the management of the EC and the pH of the substrate in
  detail.
- **PDF3**: `reference/text/pdf3.txt`, an auxiliary source.

A page `pN` of a citation is the page marker `PDF{n} PAGE {N}` of the cleaned text. Each statement carries its ground id or its
page. An item without a ground is marked as having no source. The texts are cleaned OCR output: a passage whose reading is
unclear is not cited, and the EC and pH values are kept as in the source. The units are drafts; their statements are not yet
compared with the original PDFs.

## Units

| Unit | Id | Content | Related features and units |
|---|---|---|---|
| [ec.md](ec.md) | `SUB_EC` | Soluble salt concentration (EC): definition, causes and symptoms, correction, quantitative interpretation table, osmotic potential, drainage rate, double irrigation | `FT_REC`, `FT_REC_MAX`, `FT_RWC` |
| [ph.md](ph.md) | `SUB_PH` | pH: definition, adequate range (5.6 to 6.3 for a lightweight substrate), nutrient availability, alkalinity of the irrigation water, correction | `FT_REC`, `NUT_FE`, `NUT_MN`, `NUT_B` |
| [nutrient-availability.md](nutrient-availability.md) | `SUB_NUTRIENT_AVAIL` | CEC and AEC, leaching and insolubilization, antagonism and synergism, lime requirement, buffering capacity | `FT_REC`, `NUT_P`, `NUT_FE`, `NUT_ZN`, `NUT_CU` |
| [measurement.md](measurement.md) | `SUB_MEASURE` | The three field methods for pH and EC (pour-through, 1:2, press), plant analysis, cycle of analysis | `FT_REC`, `FT_REC_MAX`: ground of the measurement protocol and of the bias of a judgment of low or high substrate EC |
| [fertilization.md](fertilization.md) | `SUB_FERT` | Response curve of growth to the amount of fertilizer, reduced uptake at low temperature, fertigation, general principles of corrective fertilization | `FT_REC`, cross causation with the features of the environment |
| [salt-injury.md](salt-injury.md) | `SUB_SALT_INJURY` | Salt injury: over-fertilization, accumulation of salts, wilting at the upper limit of EC, osmotic damage; it is held under the substrate because it rests on the EC and is not a physiological disorder | `FT_REC`, `DX_SALT_INJURY` |

## Limits

- **No root-zone EC target for the strawberry**: no source. PDF2 and PDF3 give no target of root-zone EC in dS/m that is specific
  to the strawberry. The interpretation table of `SUB_EC` (PDF3 p16) is a general criterion for a mixed substrate and for most
  cultivated crops [PDF3.p016.q03]; the only quantitative value, not specific to a crop, is the lower limit of deficiency of an
  EC of 0.30 dS/m or below by the saturated extract method (PDF3 p3).
- **No root-zone pH target for the strawberry**: no source. Only the general optimum of 5.6 to 6.3 of a lightweight substrate
  exists (PDF2 p12).
- **OCR damage**: on PDF2 p14, p15, p17, p37 and p38 the OCR noise of rotated, dense tables and figures cannot be restored;
  these passages are not cited, including some values of table 2-4 of the lime requirement.
