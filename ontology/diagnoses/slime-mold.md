---
id: DX_SLIME_MOLD
type: diagnosis
title: "Slime mold risk"
status: draft
aliases: [DGN_SLIME_MOLD]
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
  grounded_in: [DIS_SLIME_MOLD]
  consumes: [terms]
---
# Slime mold risk

## Summary

`DX_SLIME_MOLD` is the risk that slime mold occurs under cool, humid conditions with contaminants. Its threshold conditions
are grounded in the unit [`../knowledge/diseases/slime-mold.md`](../knowledge/diseases/slime-mold.md) (`DIS_SLIME_MOLD`). It
is a diagnosis by knowledge conditions: it is evaluated when its observations and conditions hold. The disease occurs when
contaminants are abundant inside the facility [PDF1.p093.q02], and the organism forms fruiting bodies in a cool, humid
environment [PDF1.p093.q03].

## Conditions

- **Cool, humid and contaminated**: the disease occurs when contaminants are abundant inside the facility [PDF1.p093.q02],
  and the organism forms fruiting bodies in a cool, humid environment [PDF1.p093.q03].
- **Poor drainage, over-irrigation and insufficient ventilation**: the disease occurs with over-irrigation or insufficient
  ventilation on clayey soil that drains poorly after irrigation, and it occurs often when immature pig manure is applied in
  excess (PDF1 p93); under these conditions the risk rises.
- **No numeric threshold**: no quantitative basis exists; the source describes the condition only as cool and humid
  [PDF1.p093.q10] and gives no numeric threshold.
- **Symptom on the leaves** (requires observation, `OBS_SYMPTOM_PART`, `OBS_SYMPTOM_PATTERN` and `OBS_IMAGE`): the whole leaf
  is covered with black dots like fly specks, which come off easily when rubbed [PDF1.p093.q04].
- **Symptom on the petioles** (requires observation, `OBS_SYMPTOM_PART`, `OBS_SYMPTOM_PATTERN` and `OBS_IMAGE`): many long
  elliptical sporangia hang on the petioles [PDF1.p093.q05].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `obs:OBS_NONNUTRIENT=contaminants-abundant-in-facility` | mean | undetermined | n/a | n/a | none | C1 |
| C2 | supports | `any:air-temp.slime-mold-cool & any:rh.slime-mold-humid` | mean | undetermined | n/a | n/a | none | C2 |
| C3 | supports | `obs:OBS_NONNUTRIENT=clayey-soil-with-poor-drainage & obs:OBS_NONNUTRIENT=over-irrigation` | mean | undetermined | n/a | n/a | none | clayey-soil |
| C4 | supports | `obs:OBS_NONNUTRIENT=clayey-soil-with-poor-drainage & obs:OBS_NONNUTRIENT=insufficient-ventilation` | mean | undetermined | n/a | n/a | none | clayey-soil |
| C5 | supports | `obs:OBS_NONNUTRIENT=immature-pig-manure-excess` | mean | undetermined | n/a | n/a | occurs often | C5 |
| C6 | supports | `obs:OBS_SYMPTOM_PATTERN=leaf-covered-with-black-dots-that-rub-off` | mean | undetermined | n/a | n/a | none | sporangia |
| C7 | supports | `obs:OBS_SYMPTOM_PATTERN=long-elliptical-sporangia-on-petioles` | mean | undetermined | n/a | n/a | none | sporangia |

The ground records that state the conditions of the rows: C1 [PDF1.p093.q02]; C2 [PDF1.p093.q03]; C3 and C4 [PDF1.p093.q13]; C5
[PDF1.p093.q12]; C6 [PDF1.p093.q04]; C7 [PDF1.p093.q05].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.slime-mold-cool` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a cool, humid environment in which the organism forms fruiting bodies [PDF1.p093.q03]; no number |
| `rh.slime-mold-humid` | `rh` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a cool, humid environment in which the organism forms fruiting bodies [PDF1.p093.q03]; no number |

## Mechanism

- **Pathogen**: the pathogen belongs to the Myxomycota and forms sporangia and a plasmodium [PDF1.p093.q01].

## Measures

- **Field hygiene**: attention is given to the tidiness and cleanliness of the field [PDF1.p093.q06].
- **Weeds and dead leaves**: weeds inside the facility are eliminated and dead leaves are removed [PDF1.p093.q07].
- **Compost and fertilization**: fully matured compost is used and fertilization is balanced [PDF1.p093.q08].
- **Fungicides**: benomyl, captan and thiophanate-methyl agents are sprayed [PDF1.p093.q09]. The registration of an agent
  is a regulated fact and is checked against the pesticide register of the country before use.

## Limits

- The conditions of management, such as the cleanliness of the field, fully matured compost and balanced fertilization, are
  added by extending `grounded_in` with further units of knowledge.
- The statements on poor drainage, over-irrigation, insufficient ventilation and immature pig manure (PDF1 p93) carry a page
  and no ground id in the originals of this diagnosis; their ground records, which the rows C3 to C5 read, are [PDF1.p093.q13]
  and [PDF1.p093.q12].
- The source gives the third agent of [PDF1.p093.q09] by a Korean pesticide item name; it is rendered as the active
  ingredient that this name denotes, thiophanate-methyl, as in the unit `DIS_SLIME_MOLD`. The ground record holds the wording
  of the source.
- The word of the source for the compost in [PDF1.p093.q08] is rendered as compost; its reading is unverified.
- The Korean originals name no observation id for this diagnosis; `OBS_SYMPTOM_PART`, `OBS_SYMPTOM_PATTERN` and `OBS_IMAGE`
  are the observations of the registry of features that read the symptom, its photograph and its qualitative observation.
- The row C2 has no number and is not evaluated; every other row stays with observation.
