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

<!-- generated:units -->
| id | document | title | status |
|---|---|---|---|
| `SUB_DRAINAGE_COMPOSITION_BY_SUBSTRATE` | [drainage-composition-by-substrate.md](drainage-composition-by-substrate.md) | Ions of the drainage by substrate in hydroponic Seolhyang | draft |
| `SUB_DRAINAGE_EC_TARGETS_AND_CORRECTION` | [drainage-ec-targets-and-correction.md](drainage-ec-targets-and-correction.md) | EC of the drainage and of the root zone on elevated beds: ranges, the difference to the supply and the correction | draft |
| `SUB_EC_METHODS_AND_CONVERSION` | [ec-methods-and-conversion.md](ec-methods-and-conversion.md) | Electrical conductivity of soil: extraction methods, units and conversion | draft |
| `SUB_EC` | [ec.md](ec.md) | Substrate EC | draft |
| `SUB_FERT` | [fertilization.md](fertilization.md) | Fertilization | draft |
| `SUB_LEACHING_REQUIREMENT` | [leaching-requirement.md](leaching-requirement.md) | Leaching requirement: how much water removes the salts of a soil bed | draft |
| `SUB_LIMING_SULFUR_AND_ORGANIC_MATTER` | [liming-sulfur-and-organic-matter.md](liming-sulfur-and-organic-matter.md) | Liming, sulfur and organic matter of strawberry soil | draft |
| `SUB_MEASURE` | [measurement.md](measurement.md) | Measurement | draft |
| `SUB_NUTRIENT_AVAIL` | [nutrient-availability.md](nutrient-availability.md) | Nutrient availability | draft |
| `SUB_PH` | [ph.md](ph.md) | Substrate pH | draft |
| `SUB_ROOT_TEMPERATURE` | [root-temperature.md](root-temperature.md) | Root growth of the strawberry by root temperature | draft |
| `SUB_ROOT_ZONE_OXYGEN_AND_SOIL_WATER` | [root-zone-oxygen-and-soil-water.md](root-zone-oxygen-and-soil-water.md) | Water and oxygen in the root zone of soil: irrigation threshold and waterlogging | draft |
| `SUB_SALT_INJURY` | [salt-injury.md](salt-injury.md) | Salt injury | draft |
| `SUB_SALT_TOLERANCE` | [salt-tolerance.md](salt-tolerance.md) | Salt tolerance of the strawberry: threshold, yield loss, chloride, sodium and boron | draft |
| `SUB_SOIL_STANDARDS_AND_FERTILIZER_RECOMMENDATION` | [soil-standards-and-fertilizer-recommendation.md](soil-standards-and-fertilizer-recommendation.md) | Soil chemistry standards and fertilizer amounts of the strawberry in soil: Korea, Japan and the United States | draft |
<!-- /generated -->

## Limits

- **No root-zone EC target for the strawberry**: no source. PDF2 and PDF3 give no target of root-zone EC in dS/m that is specific
  to the strawberry. The interpretation table of `SUB_EC` (PDF3 p16) is a general criterion for a mixed substrate and for most
  cultivated crops [PDF3.p016.q03]; the only quantitative value, not specific to a crop, is the lower limit of deficiency of an
  EC of 0.30 dS/m or below by the saturated extract method (PDF3 p3).
- **No root-zone pH target for the strawberry**: no source. Only the general optimum of 5.6 to 6.3 of a lightweight substrate
  exists (PDF2 p12).
- **OCR damage**: on PDF2 p14, p15, p17, p37 and p38 the OCR noise of rotated, dense tables and figures cannot be restored;
  these passages are not cited, including some values of table 2-4 of the lime requirement.
