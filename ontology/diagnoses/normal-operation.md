---
id: DX_NORMAL
type: diagnosis
title: "Normal operation"
status: draft
aliases: [DGN_NORMAL]
sources: [PDF1]
confidence: low
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [ENV_TEMP_DAY, ENV_RH]
---
# Normal operation

## Summary

`DX_NORMAL` is normal operation: the residual state in which no condition of a specific disorder holds and the observed
indicators stand in their proper range. Its conditions are grounded in the units
[`../knowledge/environment/temperature/day.md`](../knowledge/environment/temperature/day.md) (`ENV_TEMP_DAY`) and
[`../knowledge/environment/humidity.md`](../knowledge/environment/humidity.md) (`ENV_RH`). By definition no dedicated
pathological ground exists; the judgement of normal is the residue of rule R6, which holds when no other diagnosis matches. The
proper temperature of management inside the facility is around 25 °C in the day and around 10 °C at night [PDF1.p001.q02].

## Conditions

- **No condition of another diagnosis holds**: not one of the conditions of the abnormal diagnoses of this directory holds; the
  judgement is residual.
- **Indicators in the proper range**: the observed indicators such as temperature and humidity stand inside the proper range
  for cultivation. The proper temperature of management inside the facility is around 25 °C in the day and around 10 °C at night
  [PDF1.p001.q02]. A relative humidity of 60 to 80% gives good flowering and fertilization [PDF1.p021.q01].

## Measures

- **Normal management**: normal management is kept, and the deviation between the zones is checked. Normal operation asserts no
  name of a disease.

## Limits

- No dedicated pathological ground exists for this diagnosis, by definition.
- Further normal ranges, such as the proper EC, CO2 and root-zone temperature, are extended by adding units of knowledge to
  `grounded_in`.
- This diagnosis has no rows of evidence and no priors: it is the absence of a finding. The graded computation of
  [`../rules/graded-evidence.md`](../rules/graded-evidence.md) does not rank it, and a case without a candidate shows in the
  unknown mass.
