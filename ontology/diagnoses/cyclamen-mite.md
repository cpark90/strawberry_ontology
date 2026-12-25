---
id: DX_CYCLAMEN_MITE
type: diagnosis
title: "Cyclamen mite risk"
status: draft
sources: [W301, W594, W595, W600, W601, W917]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us, gb]
relations:
  grounded_in: [PEST_CYCLAMEN_MITE]
  consumes: [terms]
---
# Cyclamen mite risk

## Summary

This diagnosis holds the conditions of damage by the cyclamen mite, grounded in the unit of knowledge `PEST_CYCLAMEN_MITE` ([`../knowledge/pests/cyclamen-mite.md`](../knowledge/pests/cyclamen-mite.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- The leaves in the centre are severely stunted and crinkled [W301.q22]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Flowers wither and fruit is dwarfed with protruding seeds [W301.q23]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Mites are seen under a hand lens along the midvein of folded young leaves [W301.q18] [W600.q08]. Requires observation (`OBS_PEST`).
- The mite requires high humidity [W595.q01].
- The transplants come from an infested nursery field [W301.q21]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=stunted-crinkled-centre-leaves` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=withered-flowers-dwarfed-seedy-fruit` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_PEST=cyclamen-mites-in-folded-young-leaves` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `any:rh.cyclamen-humid` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `obs:OBS_NONNUTRIENT=transplants-from-infested-nursery` | mean | undetermined | n/a | n/a | none | `C5` |

The ground records that state the rows: `C1` [W301.q22]; `C2` [W301.q23]; `C3` [W301.q18] [W600.q08]; `C4` [W595.q01]; `C5` [W301.q21].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `rh.cyclamen-humid` | `rh` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | high humidity; no number |

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | clean nursery stock, rogueing of infested plants, hot water dip of long cold-stored transplants | [W301.q25] [W301.q31] [W301.q28] |
| organic | predatory mites, Neoseiulus californicus under protection; the sources differ on Neoseiulus cucumeris | [W301.q26] [W601.q01] |
| conventional | abamectin, acequinocyl, fenpyroximate or spiromesifen by the California table; abamectin harms predatory mites | [W301.q34] [W301.q72] |

## Differential

- The two-spotted spider mite stipples leaves and prefers dry air [W917.q01]; see [mite.md](mite.md).
- The broad mite turns leaves downward and coppery [W594.q08]; see [broad-mite.md](broad-mite.md).

## Limits

- No record states a humidity in numbers for this mite, so no sensor raises this diagnosis.
- Releases of Neoseiulus cucumeris have not proven effective in California [W301.q26], while growers in the United Kingdom have gained control with it [W601.q01].
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
