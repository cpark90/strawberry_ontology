---
type: registry
title: "Feature registry"
status: draft
---
# Feature registry

## Summary

This registry is the original of the mapping between the id of a feature, the raw column it reads and its computation. Rules and
prose name a feature by its id. The features `FT_*` are the observation items computed from the CSV files of a farm, and they are
the inputs of the diagnosis rules at the level of a farm. The observation items are an open set: items grounded in knowledge, such
as the observation of a symptom or a feature derived from an image, can be added beyond the set computed from the CSV files. The
sections below hold the definition and the computation of each feature that the rules reference. The section numbers 2.1 to 2.7
are those by which other documents cite a section of this registry.

## 2.1 Environment

| id | definition | computation |
|---|---|---|
| `FT_DAYTEMP` | daytime temperature (°C) | mean of `inside_temp_c` where `6 <= hour < 18` |
| `FT_NIGHTTEMP` | nighttime temperature (°C) | mean of `inside_temp_c` where `18 <= hour or hour < 6` |
| `FT_RH` | relative humidity (%) | mean of `inside_humidity_pct` over the whole period |
| `FT_CO2` | CO2 (ppm) | mean of `co2_ppm` over the whole period |
| `FT_DAY_RH` | daytime relative humidity (%) | mean of `inside_humidity_pct` where `6 <= hour < 18`, the same split as the day and night temperatures |
| `FT_NIGHT_RH` | nighttime relative humidity (%) | mean of `inside_humidity_pct` where `18 <= hour or hour < 6` |

`FT_DAY_RH` and `FT_NIGHT_RH` are features derived by the split into day and night. They were introduced to express without
contradiction a case in which the conditions of day and night are opposite, as with a disease; powdery mildew, for example, is low
humidity by day together with high humidity by night. They can be computed from the raw data by the same split of the hours as
the day and night temperatures. The deterministic classifier of the rules reads only the relative humidity averaged over the whole
period (`FT_RH`); the two features are read by the layer of [`../rules/diurnal-conditions.md`](../rules/diurnal-conditions.md),
which explains a condition and keeps it consistent with its ground.

## 2.1b Outside air and weather

These features are the weather observations outside the greenhouse, from the files `E_environment/*.csv`. They serve the
transmission of diseases by rain and wind (PDF1 p110), the inflow of rain, and the management of growth and temperature by solar
radiation. The columns of the raw CSV are taken as they are.

| id | column | definition | computation |
|---|---|---|---|
| `FT_OUTTEMP` | `outside_temp_c` | outside air temperature (°C) | mean over the whole period |
| `FT_OUTRH` | `outside_humidity_pct` | outside relative humidity (%) | mean over the whole period |
| `FT_SOLAR` | `outside_solar_radiation` | solar radiation | mean over the whole period, or mean by time of day |
| `FT_WIND` | `wind_speed_m_s` | wind speed (m/s) | mean over the whole period |
| `FT_WINDDIR` | `wind_direction_deg` | wind direction (°) | mode or mean |
| `FT_RAIN` | `rain_detected` | rain detected (0 or 1) | share or count of the occurrences |

## 2.1c Derived environment values

These features are the derived indicators that are mainly used, computed from the environment data of the greenhouse. Each row
states whether the indicator is grounded; an indicator of common practice that has no source is marked as such.

| id | definition | computation | ground |
|---|---|---|---|
| `FT_DIF` | day-night temperature difference | `FT_DAYTEMP − FT_NIGHTTEMP` | grounded: the difference between the day and the night temperature is kept at 8 to 10 °C [PDF1.p015.q10]; a large temperature difference between day and night is a condition of powdery mildew [PDF1.p087.q02] |
| `FT_GDD` | accumulated temperature (growing degrees, °C) | sum of the daily mean temperature over the period, counted from flowering | grounded: an accumulated temperature of 600 to 1000 °C is needed from flowering to maturity [PDF1.p037.q04] |
| `FT_TAMP` | diurnal temperature amplitude (°C) | daily maximum temperature − daily minimum temperature | grounded indirectly: it is of the same kind as the day-night difference (PDF1 p15); where it duplicates `FT_DIF`, only one of the two is used |
| `FT_DLI` | daily integral of light, similar to the daily light integral | daily sum of `FT_SOLAR` | partly grounded: qualitative statements on solar radiation and on the light received (PDF1 p11, PDF1 p12); a quantitative threshold of the daily light integral has no source in the PDF files and is standard practice |
| `FT_VPD` | vapor pressure deficit (kPa) | computed from the temperature and `FT_RH` | no source in the PDF files; a standard indicator of horticulture, by practice. It serves the interpretation of transpiration and of disease risk; for the confirmation of a diagnosis a grounded feature has priority |

Among the derived values, `FT_DIF` and `FT_GDD` have a source in the PDF files and can be used directly in a diagnosis rule.
`FT_VPD` and the quantitative `FT_DLI` are indicators of standard practice without a source: they serve only as a reference and
as an aid to interpretation, and for the confirmation of the name of a disease a grounded feature has priority. The mark keeps
them from being lost silently.

## 2.2 Root zone

| id | definition | computation |
|---|---|---|
| `FT_RT` | substrate temperature (°C) | mean of `substrate_temp_c` over the whole period |
| `FT_RWC` | substrate water content (%) | mean of `substrate_water_content_pct` over the whole period |
| `FT_REC` | substrate EC (dS/m), zone mean | zone mean of `substrate_ec_ds_m` |
| `FT_REC_MAX` | substrate EC (dS/m), zone maximum | zone maximum of `substrate_ec_ds_m` |

## 2.3 Actuators

The actuator features are read from the control log as an on-ratio in %. The raw value of an on/off log is 0 or 201, and
`on-ratio% = mean / 201 * 100`.

| id | column | notation |
|---|---|---|
| `FT_FCU_FAN` | `fcu_fan` | FCU (%) |
| `FT_FCU_PUMP` | `fcu_pump` | of the FCU group |
| `FT_CIRC_FAN` | `circulation_fan` | circulation fan (%) |
| `FT_CO2_SUPPLY` | `co2_supply` | CO2 supply (%) |
| `FT_NUTRIENT` | `nutrient_solution_system` | nutrient solution |
| `FT_SHADE` | `shade_screen` | shading (%), the `mean`, which is already in % |
| `FT_CURTAIN` | `thermal_curtain` | thermal curtain (%), the `mean`, which is already in % |

## 2.4 Growth delta

The growth features are computed per zone. Δ is the last observation of the period minus the first observation.

| id | definition | computation |
|---|---|---|
| `FT_DH` | Δ of the plant height (cm) | `plant_height_cm`, last minus first; the rules use the mean of the farm |
| `FT_LASTH` | plant height at the end of the period (cm) | the last observation of `plant_height_cm` |
| `FT_DLEAF` | Δ of the leaf count | `leaf_count`, last minus first |
| `FT_DCROWN` | Δ of the crown diameter (mm) | `crown_diameter_mm`, last minus first |

## 2.5 Images

| id | definition | computation |
|---|---|---|
| `FT_IMG_COUNT` | number of images | count of the files `I_images/F{id}/*.jpg` |

## 2.6 Fertigation sensors

These features are the values of the sensors of the supplied nutrient solution, which the files `A_actuator/*.csv` record
together with the control log. They are distinct from the values of the substrate in the root zone, such as `FT_REC`, the
substrate EC: a value of the supply side can differ from the value measured in the substrate. The rules of
[`../rules/nutrient-localization.md`](../rules/nutrient-localization.md) that depend on pH for the diagnosis of the deficiency or
the excess of an element can read them.

| id | column | definition | computation |
|---|---|---|---|
| `FT_PH` | `ph_sensor` | pH of the supplied nutrient solution | zone mean; it is the value of the supply side and not the pH of the substrate |
| `FT_EC_SUPPLY` | `ec_sensor` | EC of the supplied nutrient solution (dS/m) | zone mean; it is separate from `FT_REC`, the substrate EC |

## 2.7 Knowledge-grounded observation items

These items extend the open set of observation items, and each of them requires observation. They are absent from the raw CSV and
need an observation such as a leaf analysis or the inspection of a symptom, and the diagnosis logic (from symptom to cause, the
localization by mobility, the differentiation) reads them as inputs. Their definitions go back to the units of knowledge. An item
that cannot be judged automatically is marked "requires observation" in a diagnosis, which keeps it from being lost silently.

| id | definition | grounding knowledge |
|---|---|---|
| `OBS_TISSUE` | tissue content by leaf analysis (N, P, K, Ca and Mg in %; Fe, B and Cu in ppm), compared with the thresholds of the deficiency and the excess of an element | [`../knowledge/nutrients/`](../knowledge/nutrients/README.md) (PDF2 p2 and p3, the tissue thresholds) |
| `OBS_SYMPTOM_PART` | the part of the plant on which the symptom appears (old or lower leaf, new or upper leaf, growing point, root, fruit), for the localization by mobility | [`../knowledge/diagnosis-method/inspection-protocol/`](../knowledge/diagnosis-method/inspection-protocol/README.md) (PDF3 p6); [`../knowledge/diagnosis-method/symptom-cause-table/`](../knowledge/diagnosis-method/symptom-cause-table/README.md) (PDF2, table 4-1) |
| `OBS_SYMPTOM_PATTERN` | the pattern of the symptom (chlorosis, interveinal chlorosis, necrosis, reddening, deformation, wilting, spots), for the candidates of the cause of a symptom | [`../knowledge/diagnosis-method/symptom-cause-table/`](../knowledge/diagnosis-method/symptom-cause-table/README.md) (PDF2 p21 to p23) |
| `OBS_ROOT` | root symptoms (browning, rot, absence of fine roots, loss of vigor), the gate of the root-zone disorders | [`../knowledge/diagnosis-method/root-symptom-checklist/`](../knowledge/diagnosis-method/root-symptom-checklist/README.md) (PDF1 p107) |
| `OBS_SPRAY_HISTORY` | the recent history of spraying of pesticides, growth regulators and herbicides, drift included, asked to exclude chemical injury | [`../knowledge/diagnosis-method/differential-checklist/`](../knowledge/diagnosis-method/differential-checklist/README.md) (PDF3 p7) |
| `OBS_NONNUTRIENT` | the questions that exclude a cause other than nutrition (a sudden change of the weather, the air pollutants O3 and SO2, a heating failure, equipment that emits ethylene, an unusual treatment) | [`../knowledge/diagnosis-method/differential-checklist/`](../knowledge/diagnosis-method/differential-checklist/README.md) (PDF3 p7) |
| `OBS_CROWN_CUT` | the observation of a cut crown (a reddish-brown stele points to root rot; brown lesions on the petiole and brown vessels point to yellows), the decisive differentiation | [`nitrogen-excess-vs-vascular-disease.md`](../knowledge/diagnosis-method/nutrient-vs-disease/nitrogen-excess-vs-vascular-disease.md) (PDF2 p60) |
| `OBS_MICROBE_TEST` | the simple test of a bacterium against a fungus (milky-white threads of bacteria from a cut crown immersed in water point to bacterial wilt; mycelium in a plastic bag points to yellows) | [`bacterial-vs-fungal-test.md`](../knowledge/diagnosis-method/nutrient-vs-disease/bacterial-vs-fungal-test.md) (PDF2 p60) |
| `OBS_EXTENT_TREND` | the extent of the occurrence (the number of affected plants), the trend (concentration on a cultivar or a substrate, the time of appearance) and the form of the progression (part, direction, speed) | [`extent-trend-progression.md`](../knowledge/diagnosis-method/inspection-protocol/extent-trend-progression.md) (PDF3 p6) |
| `OBS_STAGE` | the growth stage (establishment, early, middle, late), for the prior of the diagnoses that dominate each stage | [`growth-stage-ranking.md`](../knowledge/diagnosis-method/stage-disorder-matrix/growth-stage-ranking.md) (PDF1 p54) |
| `OBS_SEASON` | the time of cultivation and the season, for the prior of the physiological disorders, the diseases and the pests of each time | [`seasonal-disorder.md`](../knowledge/diagnosis-method/stage-disorder-matrix/seasonal-disorder.md) (PDF2 p58) |
| `OBS_CULTIVAR` | the cultivar, such as Seolhyang, and its susceptibility to diseases and to nutrient disorders | [`seolhyang.md`](../knowledge/cultivars/seolhyang.md) (`CV_SEOLHYANG`, PDF1 p111) |
| `OBS_PEST` | the observation of pests (adults, nymphs, traces of damage, density or count), for the confirmation of a pest diagnosis | [`../knowledge/pests/`](../knowledge/pests/README.md) (PDF1 p94 to p106) |
| `OBS_IMAGE` | the observation of an image of a symptom (part, color, disease symptom), the ground of a diagnosis by image | the section `## Source images` of each unit of knowledge, and [`assets/pdf_images/`](../../assets/pdf_images/README.md) |

The layers that read the items are these:

- **`OBS_STAGE` and `OBS_SEASON`**: [`../rules/stage-season-prior.md`](../rules/stage-season-prior.md).
- **`OBS_CROWN_CUT`, `OBS_MICROBE_TEST` and `OBS_NONNUTRIENT`**:
  [`../rules/differential-exclusion.md`](../rules/differential-exclusion.md).
- **`OBS_EXTENT_TREND`**: the inspection protocol,
  [`../knowledge/diagnosis-method/inspection-protocol/`](../knowledge/diagnosis-method/inspection-protocol/README.md).
- **`OBS_PEST`**: the pest diagnoses of [`../rules/extended-diagnosis-branches.md`](../rules/extended-diagnosis-branches.md).
- **`OBS_IMAGE`**: the ground of a diagnosis by image.
- **`OBS_CULTIVAR`**: the grounding of the susceptibility of a cultivar.

The localization by mobility narrows the candidates: when `OBS_SYMPTOM_PART` is an old leaf, the candidates are the deficiencies
of the mobile elements N, P, K and Mg, and when it is a new leaf, those of the immobile elements Ca, B, Fe and Mn (PDF3 p6). The
rule in detail stands in [`../rules/nutrient-localization.md`](../rules/nutrient-localization.md).

## Limits

- **Page references**: the Korean original of the registry named pages and no ground record. The three ground ids of section
  2.1c were added where a ground record holds the quoted statement; the other citations are page references.
- **`FT_VPD`**: no source in the PDF files states it; it is an indicator of standard practice.
- **`FT_DLI`**: no source in the PDF files states a quantitative threshold of the daily light integral; only qualitative
  statements on solar radiation and on the light received are grounded (PDF1 p11, PDF1 p12).
- **`FT_TAMP`**: it is grounded only indirectly, through the day-night difference (PDF1 p15).
- **`FT_PH` and `FT_EC_SUPPLY`**: they are values of the supply side and not measurements in the substrate.
- **`FT_SOLAR` and `FT_DIF`**: the Korean original states no unit for them.
- **`FT_FCU_PUMP` and `FT_NUTRIENT`**: the Korean original states neither a unit nor a computation for them; the cell of
  `FT_FCU_PUMP` holds only the words "of the FCU group". The abbreviation FCU is not expanded in the Korean original.
- **Silent loss**: the Korean original marks sections 2.1c and 2.7 with the words "prevention of silent loss" and does not
  explain them; they are read here as the rule that an item without a source or without an automatic judgement is marked and
  not dropped without notice.
- **Zone mean and zone maximum**: the words "zone mean" of `FT_REC`, `FT_PH` and `FT_EC_SUPPLY` and "zone maximum" of
  `FT_REC_MAX` are rendered literally; the Korean original does not state in this registry how the hours of a zone are
  aggregated before the mean or the maximum over the zones is taken.
- **`OBS_*`**: the items are absent from the raw CSV and are not judged automatically.
- **Disease names**: root rot, yellows and bacterial wilt in the rows `OBS_CROWN_CUT` and `OBS_MICROBE_TEST` render the Korean
  disease names of PDF2 p60 as the units of knowledge linked in those rows render them.
