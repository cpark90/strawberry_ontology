---
type: index
title: "Facilities"
---
# Facilities

Status: draft. This directory holds the knowledge of the facilities and their control (actuators) in strawberry cultivation,
divided by device: insulation, heating, ventilation and shading. Each unit keeps its citations by page, its numbers and its
related features. This layer corresponds directly to the actuator features.

## Units

| Unit | Entity id | Description | Feature mapping |
|---|---|---|---|
| [insulation.md](insulation.md) | ENV_FAC_INSULATION | Insulation (curtain, water curtain, multi-layer nonwoven fabric), side effect of excess humidity | `FT_CURTAIN` (raises `FT_NIGHTTEMP` and `FT_RH`) |
| [heating.md](heating.md) | ENV_FAC_HEATING | Heating (warm-air heater, cross-linked polyethylene hose, hot-water circulation, heating in the ground) | `FT_FCU_FAN`, `FT_FCU_PUMP` (act on `FT_NIGHTTEMP` and `FT_RT`, lower `FT_RH`) |
| [ventilation.md](ventilation.md) | ENV_FAC_VENTILATION | Ventilation and circulation fans (uniform humidity, temperature and CO2), disorders of excess ventilation | `FT_CIRC_FAN` (lowers `FT_RH`, acts on `FT_DAYTEMP` and `FT_CO2`) |
| [shade.md](shade.md) | ENV_FAC_SHADE | Shading (promotion of establishment, prevention of high temperature), conflict with shortage of light | `FT_SHADE` (lowers `FT_DAYTEMP` and `FT_RT`) |
