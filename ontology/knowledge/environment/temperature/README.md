---
type: index
title: "Temperature"
---
# Temperature

Status: draft. This directory holds the knowledge of temperature in strawberry cultivation, divided by time of day, by part of
the plant environment and by condition: daytime, nighttime, soil temperature, limits and flower induction. Each unit keeps its
citations by page, its numbers and its related features.

## Units

| Unit | Entity id | Description | Feature mapping |
|---|---|---|---|
| [day.md](day.md) | ENV_TEMP_DAY | Optimum daytime temperature, limit of high temperature, management by ventilation | `FT_DAYTEMP` (with `FT_CIRC_FAN`, `FT_SHADE`) |
| [night.md](night.md) | ENV_TEMP_NIGHT | Optimum nighttime temperature, consumption of nutrients, disorders of low and of excessively high temperature | `FT_NIGHTTEMP` (with `FT_CURTAIN`, `FT_FCU_FAN`) |
| [soil.md](soil.md) | ENV_TEMP_SOIL | Optimum soil temperature (root zone), link to nutrient uptake, disorders of high temperature | `FT_RT` (with `FT_REC`, `FT_NUTRIENT`, `FT_FCU_PUMP`) |
| [limit.md](limit.md) | ENV_TEMP_LIMIT | Limit temperatures of growth arrest and of chilling and freezing injury (30 °C, 5 °C, 0 °C) | `FT_DAYTEMP`, `FT_NIGHTTEMP`, `FT_RT` |
| [flower-induction.md](flower-induction.md) | ENV_FLOWER_INDUCTION | Induction of flower bud differentiation by low temperature and short days, conditions that delay differentiation | `FT_DAYTEMP`, `FT_NIGHTTEMP`, `FT_RT` and day length (with `FT_REC`, `FT_DCROWN`, `FT_DLEAF`) |
