---
id: DX_APHID
type: diagnosis
title: "Aphid risk"
status: draft
aliases: [DGN_APHID]
sources: [PDF1, W220, W222]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [PEST_APHID, IPM_APHID_PARASITOIDS]
  consumes: [terms]
---
# Aphid risk

## Summary

`DX_APHID` is the risk of an occurrence of aphids, which proliferate in the high-temperature season. Its conditions are
grounded in the unit [`../knowledge/pests/aphid.md`](../knowledge/pests/aphid.md) (`PEST_APHID`). The diagnosis rests on
knowledge conditions and is evaluated when its observations and conditions hold. Aphids suck on the new shoots in the period
when the temperature rises [PDF1.p094.q01], and their reproductive capacity is vigorous in the high-temperature season
[PDF1.p094.q02].

## Conditions

- **Proliferation in the high-temperature season**: aphids suck on and damage the new shoots in the period when the temperature
  rises [PDF1.p094.q01]. Their reproductive capacity is vigorous in the high-temperature season [PDF1.p094.q02]. The lifespan
  of one generation is about 29 days [PDF1.p094.q04].
- **Sucking on the underside of the leaves at mid-to-high temperature**: in the period of mid-to-high temperature aphids cause
  sucking damage on the underside of the leaves [PDF1.p031.q01]. The cotton aphid occurs in quantity [PDF1.p094.q03]; the black
  cotton aphid is the one that mainly occurs and causes damage [PDF1.p031.q02].
- **Count of the pest (requires observation)**, `OBS_PEST`: a pest needs an observation, a count of the adults or of the marks
  of damage.
- **Damage (requires observation)**, `OBS_PEST`: the leaves shrivel from the sucking [PDF1.p094.q05], stem elongation is
  suppressed [PDF1.p094.q06], and the young fruit does not grow properly [PDF1.p094.q07]. Aphids cause secondary infection by
  diseases [PDF1.p094.q08] and induce sooty mold damage [PDF1.p094.q09].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_PEST=aphids-on-new-shoots` | mean | undetermined | n/a | n/a | none | `aphids-seen` |
| `C2` | supports | `obs:OBS_PEST=aphids-on-leaf-underside` | mean | undetermined | n/a | n/a | none | `aphids-seen` |
| `C3` | supports | `obs:OBS_PEST=cotton-aphids-present` | mean | strong | elicited | PDF1.p094.q03, PDF1.p031.q02 | occurs heavily; mainly | `aphids-seen` |
| `C4` | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-shriveled` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `obs:OBS_SYMPTOM_PATTERN=stem-elongation-suppressed` | mean | undetermined | n/a | n/a | none | `C5` |
| `C6` | supports | `obs:OBS_SYMPTOM_PATTERN=young-fruit-growth-poor` | mean | undetermined | n/a | n/a | none | `C6` |
| `C7` | supports | `obs:OBS_PEST=sooty-mold-traces` | mean | undetermined | n/a | n/a | none | `C7` |
| `C8` | supports | `any:air-temp.aphid-hot-management` | mean | undetermined | n/a | n/a | none | `C8` |

The ground records that state the rows: `C1` [PDF1.p094.q01]; `C2` [PDF1.p031.q01]; `C3` [PDF1.p094.q03] [PDF1.p031.q02]; `C4`
[PDF1.p094.q05]; `C5` [PDF1.p094.q06]; `C6` [PDF1.p094.q07]; `C7` [PDF1.p094.q09]; `C8` [PDF1.p110.q15].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.aphid-hot-management` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | the damage grows under management at high temperature [PDF1.p110.q15]; no number |

## Mechanism

- **Virus vector**: the aphid is a virus vector [PDF1.p094.q10] and transmits several viruses [PDF1.p094.q11]. The virus
  disease that it vectors is the unit `DIS_VIRUS`.

## Measures

- **Nursery**: the basic control is carried out twice during the raising of seedlings [PDF1.p094.q12].
- **Alternation**: the products are alternated from one spray to the next [PDF1.p094.q13].
- **Natural enemies**: ladybird beetles, lacewings, hoverflies and parasitoid wasps are the natural enemies [PDF1.p094.q14].
- **Products**: the source names four products that are used [PDF1.p094.q15]; a product name is a regulated fact and is checked
  against the pesticide register of the country before use.

## Measures by practice

The table states for which practice a measure of the further sources stands. A measure of the section above that names a product is used under a practice only where the register or the certifier permits it.

| practice | measure | source |
|---|---|---|
| pesticide-free | Aphidius colemani with a barley banker plant, 1 to 3 releases | [W222.q05] [W222.q06] |
| organic | insecticidal soap, azadirachtin, neem oil or pyrethrin | [W220.q30] |
| all | no excess nitrogen | [W220.q25] |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | `establishment` | higher | elicited | PDF1.p054.q07 | third in the list of pests of the establishment stage |
| stage | `vegetative` | higher | elicited | PDF1.p054.q11 | fourth in the list of pests of early growth |
| stage | `flowering` | higher | elicited | PDF1.p054.q11 | fourth in the list of pests of early growth |
| stage | `fruiting` | much-higher | elicited | PDF1.p054.q15 | first in the list of pests of mid growth |
| stage | `harvest` | higher | elicited | PDF1.p054.q19 | second in the list of pests of late growth |
| season | `warm-season` | higher | elicited | PDF1.p094.q02 | vigorous in the high-temperature season |

## Limits

- No quantitative ground exists for a temperature threshold (the minimum and the optimum temperature of occurrence): the source
  gives only the qualitative statement of the high-temperature season. A check of quantitative values against the original PDF
  is outstanding.
- The vectoring of the virus disease (`DIS_VIRUS`) is a separate causal relation; it is extended by adding the unit of knowledge
  of the vectored disease to `grounded_in`.
- The four product names of the source are not rendered in this unit.
- Rows `C1` to `C7` have no quantitative source and stay with observation: the source gives no count of aphids at which the risk
  begins. Row `C8` names a high temperature without a number and is not evaluated.
- The secondary infection by diseases [PDF1.p094.q08] and the vectoring of viruses [PDF1.p094.q11] are consequences of the pest
  and give no row.
