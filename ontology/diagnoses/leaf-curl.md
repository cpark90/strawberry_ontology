---
id: DX_LEAF_CURL
type: diagnosis
title: "Leaf curl"
status: draft
aliases: [DGN_LEAF_CURL]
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
  grounded_in: [PHY_LEAF_CURL]
  consumes: [terms]
---
# Leaf curl

## Summary

This diagnosis holds the conditions of the disorder leaf curl, grounded in the unit of knowledge `PHY_LEAF_CURL` ([`../knowledge/physiological/leaf-curl.md`](../knowledge/physiological/leaf-curl.md)). It is a diagnosis by knowledge conditions: it is evaluated when its observations and conditions hold. Leaf curl occurs frequently when the soil acidity is pH 5.5 or below and nitrogen is abundant [PDF1.p068.q02]. It becomes more severe when the air temperature and the soil temperature are low [PDF1.p047.q01].

## Conditions

- **Excess nitrogen under low temperature and short days**: the disorder occurs when ammonium-form fertilizer (amino acid) is dissolved and irrigated in a large amount in the early period; the cultivation environment is one of severe low temperature and short days; oil cake fertilizer and nitrogen basal fertilizer are applied in excess and are absorbed steadily [PDF1.p068.q01] [PDF1.p068.q03]. The disorder also occurs when a nitrogen nutrient product of high concentration is sprayed and when the amount of nitrogen topdressing is excessive at low temperature [PDF1.p068.q03].
- **Acid soil with excess nitrogen**: `FT_PH` (pH of the supplied solution), acid. The disorder occurs frequently when the soil acidity is pH 5.5 or below and nitrogen is abundant [PDF1.p068.q02] [PDF1.p068.q03].
- **Low soil temperature and stagnation of nutrients**: leaf curl becomes more severe when the air temperature and the soil temperature are low; when the photosynthetic nutrients cannot move to the fruit in March and April, the leaf color darkens and leaf curl through excess nutrition occurs [PDF1.p047.q01] [PDF1.p047.q04]. The symptom of leaf curl occurs persistently when compost and oil cake are applied in excess [PDF1.p047.q04].
- **Accompanying salt injury**: when the salt level rises, the leaf color turns dark green and the leaves curl [PDF1.p027.q01] (PDF1 p27, salt injury).
- **Symptoms**: requires observation (`OBS_SYMPTOM_PART`, `OBS_SYMPTOM_PATTERN`). Through an excessive uptake of nitrogen the new leaves take on a dark green color; the leaves bend downward and shrink; the leaves become extremely small; the growing point sometimes disappears; the leaves fold and form angles; the fruit develops a mottled pattern and is deformed [PDF1.p068.q04].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_NONNUTRIENT=ammonium-fertilizer-heavy-irrigation-early` | mean | undetermined | n/a | n/a | none | `nitrogen-supply-history` |
| `C2` | supports | `any:air-temp.leaf-curl-cold-short-days` | mean | undetermined | n/a | n/a | none | `low-temperature` |
| `C3` | supports | `obs:OBS_NONNUTRIENT=oil-cake-or-basal-nitrogen-excess` | mean | undetermined | n/a | n/a | none | `nitrogen-supply-history` |
| `C4` | supports | `obs:OBS_NONNUTRIENT=nitrogen-spray-high-concentration` | mean | undetermined | n/a | n/a | none | `nitrogen-supply-history` |
| `C5` | supports | `any:air-temp.leaf-curl-low & obs:OBS_NONNUTRIENT=nitrogen-topdressing-excess` | mean | undetermined | n/a | n/a | none | `nitrogen-supply-history` |
| `C6` | supports | `all:supply-ph.leaf-curl-acid & obs:OBS_NONNUTRIENT=nitrogen-abundant` | mean | strong | elicited | PDF1.p068.q02 | occurs heavily | `nitrogen-supply-history` |
| `C7` | supports | `any:air-temp.leaf-curl-low & all:substrate-temp.leaf-curl-low` | mean | undetermined | n/a | n/a | none | `low-temperature` |
| `C8` | supports | `obs:OBS_NONNUTRIENT=compost-or-oil-cake-excess` | mean | undetermined | n/a | n/a | none | `nitrogen-supply-history` |
| `C9` | supports | `all:substrate-ec.leaf-curl-salt` | mean | undetermined | n/a | n/a | none | `substrate-ec` |
| `C10` | supports | `obs:OBS_SYMPTOM_PATTERN=new-leaves-dark-green` | mean | undetermined | n/a | n/a | none | `C10` |
| `C11` | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-bent-downward-and-shrunken` | mean | undetermined | n/a | n/a | none | `leaf-form` |
| `C12` | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-extremely-small` | mean | undetermined | n/a | n/a | none | `leaf-form` |
| `C13` | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-folded-and-angular` | mean | undetermined | n/a | n/a | none | `leaf-form` |
| `C14` | supports | `obs:OBS_SYMPTOM_PART=growing-point-missing` | mean | undetermined | n/a | n/a | none | `C14` |
| `C15` | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-mottled-and-deformed` | mean | undetermined | n/a | n/a | none | `C15` |

The ground records that state the conditions of the rows: `C1` [PDF1.p068.q01]; `C2` [PDF1.p068.q01]; `C3` [PDF1.p068.q01]; `C4` [PDF1.p068.q03]; `C5` [PDF1.p068.q03]; `C6` [PDF1.p068.q02]; `C7` [PDF1.p047.q01]; `C8` [PDF1.p047.q04]; `C9` [PDF1.p027.q01] [PDF1.p027.q05]; `C10` [PDF1.p068.q04]; `C11` [PDF1.p068.q04]; `C12` [PDF1.p068.q04]; `C13` [PDF1.p068.q04]; `C14` [PDF1.p068.q04]; `C15` [PDF1.p068.q04].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `supply-ph.leaf-curl-acid` | `supply-ph` | left | n/a | n/a | 5.5 | undetermined | source | PDF1.p068.q02 | a soil acidity of pH 5.5 or below, stated together with abundant nitrogen; the feature reads the supplied solution |
| `air-temp.leaf-curl-cold-short-days` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | an environment of severe low temperature and short days; the source gives no number, and the length of the day has no quantity |
| `air-temp.leaf-curl-low` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a low air temperature; the source gives no number |
| `substrate-temp.leaf-curl-low` | `substrate-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a low soil temperature; the source gives no number |
| `substrate-ec.leaf-curl-salt` | `substrate-ec` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a raised level of salts in the soil; the statement on the curling of the leaves gives no number |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | fruiting | much-higher | elicited | PDF1.p054.q13 | first of the disorders of mid growth |
| season | spring | higher | elicited | PDF1.p047.q01 | in March and April |

## Differential

- **Salt injury and excessive vegetative growth**: excess nitrogen and the accumulation of salts are common causes of leaf curl, so the diagnosis overlaps with salt injury ([`DX_SALT_INJURY`](salt-injury.md), PDF1 p27), and it touches the excessive uptake of nitrogen of the diagnoses of overgrowth ([`DX_VEG_OVER`](excessive-vegetative-growth.md)). Leaf curl has a distinct axis of leaf form (bending, shrinking, angles), so it is observed as a separate diagnosis.

## Measures

- **Light**: the second and third layers of the covering are rolled up so that the interception of light is good [PDF1.p068.q05].
- **Soil temperature**: the soil temperature is managed after the start of heat retention or in winter [PDF1.p068.q05].
- **Fertilization**: fertilization is balanced, and fully matured compost is used [PDF1.p068.q05].
- **Rooting**: attention is paid to early rooting [PDF1.p068.q05].
- **Nitrogen liquid fertilizer**: the application of nitrogen liquid fertilizer in early growth is prohibited [PDF1.p068.q05].
- **Foliar spray**: boric acid and a magnesium product are applied as a foliar spray [PDF1.p068.q05].
- **Drench**: the source lists two products for drenching [PDF1.p068.q05]; a product name is a regulated fact and is checked against the register of the country before use.

## Limits

- The quantitative threshold is pH 5.5 or below with excess nitrogen (PDF1 p68); the threshold of temperature is a qualitative statement only (no quantitative basis).
- The source names the two products for drenching by trade name [PDF1.p068.q05]; the trade names are not rendered in this diagnosis, and the ground record holds the original wording.
- The source gives ammonium-form fertilizer with the gloss amino acid in parentheses [PDF1.p068.q01]; the relation between the two terms is not explained by the source.
- The source states the threshold of pH 5.5 for the soil acidity, and the term `supply-ph.leaf-curl-acid` reads `FT_PH`, the pH of the supplied solution, as a proxy; the original does not state how the two relate.
- The Korean originals name no observation id for the symptoms; `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN` are the observations of the registry of features that the symptoms correspond to.
- The low air and soil temperature, the short days and the level of salts have no quantitative source: their terms have the shape `word` and are not evaluated. The history of nitrogen and the symptoms stay with observation.
- The row `C6` is a conjunction. A pH of 5.5 or below alone does not satisfy it; the abundant nitrogen has to be recorded.
- The registry of features holds no observation item for the history of fertilization, irrigation, cropping and harvest. The rows on that history name `OBS_NONNUTRIENT`, whose question on an unusual treatment is the nearest item.
