---
id: ENV_FAC_INSULATION
type: knowledge
title: "Insulation"
status: draft
domain: environment
sources: [PDF1, W172, W173, W174, W323, W324, W541, W630, W838, W849]
agreement: [PDF1, W323]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, jp]
relations:
  related_to: [CROP_WATER_CURTAIN_HEATING, CTL_METHOD_SCREENS, ENV_HEATING_ENERGY_BY_SYSTEM, ENV_TEMP_NIGHT, ENV_CONTROL_HEATING_FAILURE_AND_COLD_EVENT]
---
# Insulation

## Summary

Insulation is given by small and medium tunnels [PDF1.p008.q06], by a water curtain from hoses [PDF1.p008.q07] and by
multi-layer nonwoven fabric or curtains [PDF1.p008.q08]. The crop enters insulation in mid to late October, after the
water-curtain and heating facilities are checked [PDF1.p015.q02]. Excessive insulation readily causes damage from excess
humidity [PDF1.p008.q09].

## Criteria

- **Tunnels**: small and medium tunnels are installed for insulation [PDF1.p008.q06].
- **Water curtain**: hoses are hung at the side or in the center for water-curtain insulation [PDF1.p008.q07].
- **Fabric and curtains**: multi-layer nonwoven fabric or curtains for insulation are used [PDF1.p008.q08].
- **Multi-layer curtain**: its heat retention is good, so it is used for insulation in heated houses [PDF1.p010.q07]. At
  transplanting it is used in part for shading as well [PDF1.p010.q08].
- **Start of insulation**: the water-curtain insulation and the heating facilities are checked, and the crop enters insulation
  in mid to late October [PDF1.p015.q02].

## Constraints and disorders

- **Excessive insulation**: excessive insulation readily causes damage from excess humidity [PDF1.p008.q09].
- **Multi-layer curtain**: it blocks much sunlight, so overgrowth occurs readily [PDF1.p010.q09].
- **Water-curtain cultivation**: in cultivation with water-curtain insulation, attention goes to excess moisture of the field
  [PDF1.p014.q04].
- **Low temperature**: when the temperature is low, conditions of excess humidity arise readily [PDF1.p014.q05].
- **Freezing of the hoses**: in a field with water-curtain insulation, when the amount of water is small or the system is
  started too late, the hoses freeze and the insulation fails, which calls for caution [PDF1.p016.q04].

## Management

- **Areas that rely on the water curtain**: in areas where cultivation relies mainly on the water curtain, roof ventilation is
  difficult and excess humidity arises readily, so air circulation fans and exhaust fans are installed [PDF1.p014.q06].
- **Film layers**: the second and third film layers are replaced with new film and are rolled up by day [PDF1.p033.q01].

## Related features

- **Feature**: `FT_CURTAIN` (thermal curtain in %).
- **Effect**: insulation at night raises `FT_NIGHTTEMP`.
- **Side effects**: `FT_RH` rises (excess humidity) and the light received falls (overgrowth).

## Second sources

| cover | gain | ground |
|---|---|---|
| curtain of polyethylene, one layer | 1 to 2 °C | [W172.q13] |
| curtain of ethylene-vinyl acetate | 2 to 3 °C | [W172.q13] |
| curtain of aluminium-deposited fabric | 4 to 5 °C | [W172.q13] |
| multi-layer thermal curtain | 8 to 10 °C above the air outside | [W630.q01] |
| water curtain in one trial | 8 to 10.3 °C inside | [W173.q10] |

- **Start**: insulation starts when the night falls to 10 °C or below, in the middle of October in the centre of Korea and
  in late October in the south [W323.q04]. This agrees with the first source [PDF1.p015.q02].
- **Water curtain**: growers are reported to run it only on nights below 0 °C [W173.q08]; below -10 °C outside it does not
  hold the temperature and needs auxiliary heating [W174.q01].
- **Moisture in the curtain**: chemical cotton takes up moisture and loses heat retention, and cold drops fall on the crop
  in the morning; a curtain with aerogel is offered against it [W630.q04] [W630.q02]. The first source names damage from
  excess humidity under strong insulation [PDF1.p008.q09].
- **Closing time**: on cold days the curtain of the roof is closed somewhat earlier in the afternoon to keep the heat of the
  ground [W324.q02]. A Japanese study by simulation found the lowest use of fuel with opening at 08:40 and closing at 15:10
  [W541.q02].
- **Second layer**: in Chiba, Japan, the house cooled more slowly once the second curtain had closed [W838.q06].
- **Aerogel measured**: against a usual multi-layer curtain it saved 15% of the fuel in a single-span and 20% in a multi-span house [W849.q01].

## Limits

- The gains of the curtains come from general tables that name no crop and no temperature outside; the gain of the
  multi-layer curtain is a statement of the agency that developed it.
- The hours of the curtain come from a model at a set room temperature of 12 °C [W541.q05]; its abstract names no crop.
