---
id: CTL_METHOD_COORDINATION_AND_PRIORITIES
type: knowledge
title: "Coordination of heating, ventilation, screens, carbon dioxide and light, and the rules when they conflict"
status: draft
domain: control
sources: [W337, W411, W438, W448, W534, W535, W536, W538, W539, W540, W547]
confidence: moderate
applies_to:
  system: [soil-greenhouse, elevated-hydroponic]
  practice: [undetermined]
  cropping_type: [forcing]
  stage: [vegetative, flowering, fruiting, harvest]
  cultivar: [undetermined]
  region: [jp, gb, nl, nz]
relations:
  related_to: [ENV_CONTROL_CLIMATE_STRATEGY_BY_STAGE, CTL_METHOD_VENTILATION_CONTROL, CTL_METHOD_HUMIDITY_CONTROL, CTL_METHOD_SCREENS, CTL_METHOD_CARBON_DIOXIDE_DOSING, CTL_METHOD_MEAN_TEMPERATURE_AND_INTEGRATION, CTL_METHOD_LIGHTING_BY_DAILY_LIGHT_INTEGRAL]
---
# Coordination of heating, ventilation, screens, carbon dioxide and light, and the rules when they conflict

## Summary

A combined control links the devices by shared set points; against separate control by timers it holds a high concentration of carbon
dioxide for longer [W536.q06]. An economic calculation for elevated beds in Japan sets a yield of strawberry of 6,740 kg per 10 a for combined and
5,644 kg for separate control [W536.q07]. This unit lays the conflicts that the sources name beside the rule that each gives.

## Conflicts and rules

| conflict | rule of the source | ground |
|---|---|---|
| rain or strong wind against cooling | the alarm closes the vents at once | [W534.q14] |
| heating against ventilation | the ventilation set point stays at least 0.2 °C above the heating set point | [W539.q04] |
| dehumidification against heating | ventilation first, heat only as the temperature needs it | [W538.q05] |
| humidity influence against the minimum pipe | the influence can draw the set points together and override a low minimum pipe | [W539.q02] |
| screen against vent | the screen opens by a gap before the vent | [W539.q10] |
| carbon dioxide against ventilation | the target falls to 400 ppm while the house is ventilated | [W535.q25] [W411.q02] |
| carbon dioxide against ventilation, by temperature | the target falls as the house warms towards the ventilation set point | [W536.q03] [W536.q04] |
| cold outside air against cooling | the opening is limited by the outside temperature and the wind | [W534.q16] [W534.q17] |
| mist against open vents | with fully open side vents and warm air the mist does not humidify | [W337.q09] |
| temperature integration against humidity control | a low fixed humidity set point works against the saving | [W540.q02] |
| cold night against dehumidification | cold air holds little water, so drying is hard | [W448.q17] |
| burner for carbon dioxide against ventilation | the start of the burner warms the house suddenly | [W535.q08] |

When the outside air is nearer to the target than the air in the house, neither heating nor cooling is needed, and an exchange of air is enough
[W538.q02].

## Light as the lead

| light | temperature | carbon dioxide | ground |
|---|---|---|---|
| strong | higher peak and higher ventilation target | higher concentration | [W534.q18] [W538.q03] |
| weak | lower by day and after sunset | the effect of dosing is small | [W535.q38] [W535.q46] |

The Dutch plan ties the 24-hour mean to the light sum of the day [W438.q02].

## Limits

- No source read states a full order of priority between the devices. Only the program of Yamaguchi names one first place: it acts on the
  alarm of rain or strong wind at once [W534.q14].
- The comparison of combined and separate control stands in an economic calculation that takes the fruit price of Benihoppe
  [W536.q12]. It states no number of seasons, and the gain has no single cause.
- A trial on Ishigaki Island, Japan, ran night cooling, ventilation, shading, fog and cooling of the substrate under one control
  [W547.q01]. The daily mean of January was 17.7 °C against 20.0 °C in a house with open side vents only [W547.q02], and the plants bore 45.3
  fruits against 34.9 [W547.q03]; it tests cooling in a warm climate and not the coordination itself.
