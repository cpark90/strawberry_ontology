---
type: index
title: "Environment"
---
# Environment

Status: draft; the units still need to be compared with the original PDF. The sources are `reference/text/pdf1_clean.txt`
(main source: general strawberry cultivation) and `reference/text/pdf2_clean.txt` (auxiliary source: soil temperature and
nutrient uptake). Every statement carries its ground id or its page; an item with no ground is marked as having no source, and
the numbers are those of the source.

## Scope

This directory holds the knowledge of the growing environment of the strawberry (temperature, humidity, CO2, light, water) and
of management by growth stage and by facility control (actuators), each statement anchored to a page of the sources. The units
are cross-linked with the features `FT_*`.

## Units

| Item | Form | Description | Feature mapping |
|---|---|---|---|
| [temperature/](temperature/) | Directory | Temperature: daytime, nighttime, soil temperature, limits, flower induction | `FT_DAYTEMP`, `FT_NIGHTTEMP`, `FT_RT` |
| [humidity.md](humidity.md) | Unit ENV_RH | Air humidity: optimum, diseases under excess humidity, dehumidification and humidification | `FT_RH` |
| [co2.md](co2.md) | Unit ENV_CO2 | CO2 application: concentration, timing, effect, conflict with ventilation | `FT_CO2`, `FT_CO2_SUPPLY` |
| [light.md](light.md) | Unit ENV_LIGHT | Photosynthesis, sunshine, supplemental lighting, shading; illuminance has no direct raw feature | Proxy `FT_SHADE` (effects on `FT_DLEAF`, `FT_DCROWN`) |
| [water.md](water.md) | Unit ENV_WATER | Irrigation, soil moisture, drainage, disorders of excess moisture and drought | `FT_RWC` (with `FT_REC`, `FT_REC_MAX`) |
| [growth-stages.md](growth-stages.md) | Unit ENV_STAGE | Transplanting, establishment, early, middle and late growth, harvest, start of insulation | `FT_DCROWN`, `FT_DLEAF`, `FT_LASTH` (shift of the baseline) |
| [nursery-schedule.md](nursery-schedule.md) | Unit ENV_NURSERY | Timeline of mother plants and seedling raising (March 1 to September), transplanting time (elevated beds September 10, soil culture September 20), start of irrigation on the nursery bed | n/a (background for the period and the transplanting date) |
| [flower-cluster-calendar.md](flower-cluster-calendar.md) | Unit ENV_FLOWER_CALENDAR | Time of emergence of the flower clusters (first to seventh), delay of the second and third flower clusters, EC 1.0 to 1.2 for successive flower clusters | `FT_DCROWN`, `FT_DLEAF`, `FT_LASTH` |
| [stage-management-checklist.md](stage-management-checklist.md) | Unit ENV_STAGE_CHECKLIST | Self-check list of management by stage, from seedling raising to harvest | n/a (tracing back through the management history) |
| [facilities/](facilities/) | Directory | Facilities and control: insulation, heating, ventilation, shading | `FT_CURTAIN`, `FT_FCU_FAN`, `FT_FCU_PUMP`, `FT_CIRC_FAN`, `FT_SHADE` |

## Cross-links to features

| Environment entity | Link |
|---|---|
| ENV_TEMP_NIGHT, ENV_TEMP_LIMIT | `FT_NIGHTTEMP`, including the condition of low nighttime temperature |
| ENV_RH | `FT_RH`, including the condition of high humidity |
| ENV_CO2 | `FT_CO2`, `FT_CO2_SUPPLY`, including the conditions of low CO2 concentration and low CO2 supply |
| ENV_TEMP_SOIL, ENV_WATER | `FT_RT`, `FT_RWC`, `FT_REC`; soil temperature and nutrient uptake (PDF2 p18, p19) |
| ENV_FLOWER_INDUCTION, ENV_STAGE, ENV_FLOWER_CALENDAR | Growth deltas `FT_DCROWN`, `FT_DLEAF`, `FT_LASTH` |
| ENV_NURSERY | Schedule of seedling raising and transplanting (background for the period); cross-link to the cultivar `CV_SEOLHYANG` ([../cultivars/](../cultivars/)) |
| ENV_FAC_* (insulation, heating, ventilation, shading) | Actuators `FT_CURTAIN`, `FT_FCU_FAN`, `FT_FCU_PUMP`, `FT_CIRC_FAN`, `FT_SHADE` |

## Limits

- Table 3-1 of PDF2 (nutrient uptake by soil temperature) holds data on tomato (PDF2 p19). Whether it applies directly to the
  strawberry needs a comparison with the context of the source. PDF2 states elsewhere that data on the strawberry could not be
  obtained (PDF2 p11); that statement concerns a figure on dry matter and nutrient uptake that shows data on chrysanthemum, not
  Table 3-1.
- The temperature criteria differ slightly between sections of the same source (for example a daytime temperature of 20 to
  25 °C against 23 to 26 °C). The difference follows the context of each section (overview, management of the optimum
  temperature, management by growth period). A unified criterion is not yet chosen.
- Light (sunshine, illuminance) is assumed to have no direct counterpart among the observed raw features, so the shading control
  (`FT_SHADE`) stands as its proxy. If the raw CSV files hold an illuminance column, the mapping needs to be redone.
- The Korean file cited the passages of PDF2 on soil temperature and nutrient uptake, and the statement on missing strawberry
  data, as `PDF2 p9`. In `reference/text/pdf2_clean.txt` they stand under the page markers 18, 19 and 11, and page 9 holds
  another subject (leaching of nutrients from the substrate); the page references here follow the page markers. They are not
  compared with the PDF file itself.
