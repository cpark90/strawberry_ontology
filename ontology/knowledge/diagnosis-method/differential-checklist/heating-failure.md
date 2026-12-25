---
id: METHOD_HEATING_FAILURE
type: knowledge
title: "Heating equipment failure"
status: draft
domain: diagnosis-method
sources: [PDF3, W485, W645]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, us]
relations:
  related_to: [PHY_COLD_INJURY, ENV_FAC_HEATING, METHOD_AIR_POLLUTANTS]
---
# Heating equipment failure

## Summary

This unit holds one item of the [differential diagnosis checklist](README.md) (PDF3 p7). The item asks for the history of
failure of the heating equipment of the facility, which opens the possibility of low temperature or cold injury.

## Check item

- **History of failure of the heating equipment of the facility**: whether the heating equipment of the facility failed
  (PDF3 p7). A failure of heating opens the possibility of low temperature or cold injury; the diagnosis is cold injury,
  `DX_COLD` ([../../../diagnoses/cold-injury.md](../../../diagnoses/cold-injury.md)).

## Second sources

- **Signs of cold**: dead leaves or leaf margins, stunting and a discolored inside of the plant [W485.q04]; frost shows
  within 24 hours [W485.q03]. These signs are looked for after a failure of the heating.
- **Second risk of a faulty heater**: in Korean plastic film houses sulfur dioxide leaked from broken parts of the heater and
  from the joints of the flue [W645.q02]. The question therefore covers a leak as well as a stop of the heater.

## Limits

- The link from a failure of heating to low temperature or cold injury is a note of this unit; the question on PDF3 p7 in
  `reference/text/pdf3.txt` asks only for the failure, and the unit cites no other source for the link.
- The survey on sulfur dioxide is of 1997 and covers other crops; see the unit `METHOD_AIR_POLLUTANTS`. The signs of cold are
  those of the field crop in the United States.
