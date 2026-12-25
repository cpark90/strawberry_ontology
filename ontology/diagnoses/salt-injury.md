---
id: DX_SALT_INJURY
type: diagnosis
title: "Salt injury"
status: draft
aliases: [DGN_SALT_INJURY]
sources: [PDF1, PDF3, W181, W188]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [SUB_SALT_INJURY]
  consumes: [terms]
---
# Salt injury

## Summary

`DX_SALT_INJURY` is salt injury, also named concentration injury. Its conditions are grounded in the unit
[`../knowledge/substrate/salt-injury.md`](../knowledge/substrate/salt-injury.md) (`SUB_SALT_INJURY`). It is a diagnosis by
knowledge conditions: it is evaluated when its observations and conditions hold. In most cases the salts rise and cause a
disorder of the roots [PDF1.p027.q05]. In extremely sandy soil the disorder occurs from EC 1.0, and in ordinary soil the plants
die rapidly from EC 1.5 [PDF1.p027.q03].

## Conditions

- **Over-fertilization, immature compost and unbalanced uptake**: the over-application of nutrients and an unbalanced uptake
  proceed; compost that is not fully matured holds much nitrogen and releases gas; the disorder occurs frequently when packaged
  compost and oil cake fertilizer are applied in excess [PDF1.p027.q02].
- **Concentrated drench and loss of water by osmotic pressure**: in soil culture the salts accumulated in the soil at high
  concentration keep drawing the water out of the roots by osmotic pressure; the disorder occurs frequently when the
  concentration of the fertilizer of one drench is excessive [PDF1.p049.q03] [PDF1.p049.q01].
- **Accumulation of salts and insufficient leaching**: the amount of fertilizer is too large; salts accumulate; because the
  amount of irrigation is insufficient, the salts are not leached through the drainage holes and accumulate in the substrate
  [PDF3.p018.q01].
- **EC thresholds** (`FT_REC`): in extremely sandy soil the disorder occurs from EC 1.0, and in ordinary soil the plants die
  rapidly from EC 1.5 [PDF1.p027.q03]. Salt injury occurs often in sandy soil, so the EC is managed at 1.2 or below
  [PDF1.p002.q05]. As the EC reaches 1.2 or above, the roots brown gradually [PDF1.p039.q01]. The maximum limit of the
  concentration of fertilizer salts is about EC 1.5 [PDF1.p038.q03]. At 0.90 to 1.10 by the saturated extract method
  [PDF3.p016.q01], wilting and yellowing of the leaf margins appear. Deficiency symptoms appear at 0.30 dS/m or below by the
  saturated extract method [PDF3.p003.q02].
- **Symptoms on the roots and the plant** (requires observation, `OBS_ROOT`, `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN`): in
  most cases the salts rise and cause a disorder of the roots; in the field after transplanting the plants do not establish
  and they wilt; fine roots do not emerge, the roots brown and the plant dies; the leaf color turns dark green and leaf curl
  appears; fruit set becomes poor and deformed fruit becomes frequent; the growing point shrinks and growth deteriorates
  [PDF1.p027.q05].
- **Symptoms on the leaf margins** (requires observation, `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN`): the leaves take a
  dark green color and the leaf margins become necrotic; when the substrate dries and the soil solution is concentrated, the
  roots die [PDF3.p018.q04]. At first the margins of the lower leaves brown; in a severe case they become necrotic and the
  whole leaf drops (PDF3 p4, a summary of the table).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `all:substrate-ec.high` | mean | undetermined | n/a | n/a | none | substrate-ec |
| C2 | supports | `all:substrate-ec.salt-sandy-soil & obs:OBS_NONNUTRIENT=extremely-sandy-soil` | mean | undetermined | n/a | n/a | none | substrate-ec |
| C3 | supports | `all:substrate-ec.salt-ordinary-soil & obs:OBS_NONNUTRIENT=ordinary-soil` | mean | strong | elicited | PDF1.p027.q03 | die rapidly | substrate-ec |
| C4 | supports | `obs:OBS_NONNUTRIENT=sandy-soil` | mean | strong | elicited | PDF1.p002.q05 | occurs much | C4 |
| C5 | supports | `obs:OBS_NONNUTRIENT=packaged-compost-and-oil-cake-excess` | mean | strong | elicited | PDF1.p027.q02 | occurs heavily | fertilization |
| C6 | supports | `obs:OBS_NONNUTRIENT=concentrated-fertilizer-drench` | mean | strong | elicited | PDF1.p049.q03 | occurs heavily | fertilization |
| C7 | supports | `obs:OBS_NONNUTRIENT=fertilizer-amount-too-large` | mean | undetermined | n/a | n/a | none | fertilization |
| C8 | supports | `obs:OBS_NONNUTRIENT=insufficient-irrigation-without-leaching` | mean | undetermined | n/a | n/a | none | C8 |
| C9 | supports | `obs:OBS_NONNUTRIENT=substrate-dry` | mean | undetermined | n/a | n/a | none | C9 |
| C10 | supports | `obs:OBS_ROOT=fine-roots-brown-or-absent` | mean | strong | elicited | PDF1.p027.q05 | in most cases | C10 |
| C11 | supports | `obs:OBS_SYMPTOM_PATTERN=plants-not-established-and-wilting` | mean | undetermined | n/a | n/a | none | C11 |
| C12 | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-dark-green & obs:OBS_SYMPTOM_PATTERN=leaf-curl` | mean | undetermined | n/a | n/a | none | leaf-symptoms |
| C13 | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-dark-green & obs:OBS_SYMPTOM_PATTERN=leaf-margin-necrosis` | mean | undetermined | n/a | n/a | none | leaf-symptoms |
| C14 | supports | `obs:OBS_SYMPTOM_PART=old-lower-leaves & obs:OBS_SYMPTOM_PATTERN=leaf-margin-browning` | mean | undetermined | n/a | n/a | none | leaf-symptoms |
| C15 | supports | `obs:OBS_SYMPTOM_PATTERN=poor-fruit-set-and-deformed-fruit-increased` | mean | undetermined | n/a | n/a | none | C15 |
| C16 | supports | `obs:OBS_SYMPTOM_PATTERN=growing-point-shrunken` | mean | undetermined | n/a | n/a | none | C16 |

The ground records that state the conditions of the rows: C1 [PDF1.p039.q01] [PDF1.p038.q03]; C2 and C3 [PDF1.p027.q03]; C4
[PDF1.p002.q05]; C5 [PDF1.p027.q02]; C6 [PDF1.p049.q03]; C7 and C8 [PDF3.p018.q01]; C9 [PDF3.p018.q04]; C10 to C12
[PDF1.p027.q05]; C13 [PDF3.p018.q04]; C14 [PDF3.p004.q08]; C15 and C16 [PDF1.p027.q05].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `substrate-ec.salt-sandy-soil` | `substrate-ec` | right | undetermined | 1.0 | n/a | n/a | source | PDF1.p027.q03 | in extremely sandy soil the disorder occurs from EC 1.0; the source gives no unit |
| `substrate-ec.salt-ordinary-soil` | `substrate-ec` | right | undetermined | 1.5 | n/a | n/a | source | PDF1.p027.q03 | in ordinary soil the plants die rapidly from EC 1.5; the source gives no unit |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| system | soil-greenhouse | higher | elicited | PDF1.p049.q03 | in soil culture |

## Differential

- **Root development failure**: salt injury overlaps with [`DX_ROOT_POOR`](root-development-failure.md) on the axis of the
  result, the death of the roots and the browning of the fine roots.
- **Leaf curl**: salt injury overlaps with [`DX_LEAF_CURL`](leaf-curl.md) in the symptoms of a dark green leaf color and of
  leaf curl (PDF1 p27).
- **Separate diagnosis**: the axis of the cause, the salts (EC), is distinct, so salt injury is observed as a diagnosis of its
  own.
- **Sodium and chloride toxicity**: salt injury shares the axis of the cause, the salts, with
  [`DX_NA_CL_TOX`](sodium-chloride-toxicity.md); the two stand in parallel, without a rank between them.

## Measures

- **Fertilization and leaching**: the fertilizer concentration is lowered; the number of fertilizer applications is reduced;
  the amount of irrigation water is increased so that the salts are leached through the drainage holes [PDF3.p018.q03].
- **Soil test before desalting**: the salt concentration is checked with a soil test [PDF1.p028.q01].
- **Methods of desalting**: paddy-upland rotation, desalting crops (maize, sudangrass), microbial agents and treatment with
  irrigation water (PDF1 p28, a summary). Sudangrass in particular roots deeply and has a large effect of soil improvement and
  of deep tillage [PDF1.p028.q02].

## Limits

- PDF1 gives the values EC 1.0, 1.2 and 1.5 without a unit.
- The statement on the lower leaves (PDF3 p4) is a summary of a table that is collapsed in the text extracted by OCR.
- This unit assigns wilting and yellowing of the leaf margins to 0.90 to 1.10 by the saturated extract method
  [PDF3.p016.q01], while [`root-development-failure.md`](root-development-failure.md) assigns the same symptoms to 5.00 to
  6.00 by the saturated extract method (PDF3 p16). The two readings of the table stand side by side; a comparison with the
  original PDF is required.
- The word of the source rendered as packaged compost in [PDF1.p027.q02] is translated literally; whether it means compost
  sold in bags is not stated.
- The overlap with leaf curl (PDF1 p27) and the list of the methods of desalting (PDF1 p28) carry a page and no ground id.
- The Korean originals name no observation id for the symptoms; `OBS_ROOT`, `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN` are
  the observations of the registry of features that read these symptoms.
- PDF1 names no place of measurement for its values of the EC; the rows read them on the EC of the substrate in dS/m.
- The fertilization, the leaching, the type of soil and the symptoms have no quantitative source and stay with observation. The
  range of 0.90 to 1.10 [PDF3.p016.q01] gives no row, because the reading of its method of measurement is open, and the
  deficiency at 0.30 dS/m or below [PDF3.p003.q02] is no statement on salt injury.
- The wording "in most cases" of the row C10 qualifies in the source the rise of the salts that causes the disorder of the roots
  [PDF1.p027.q05]; the row reads it on the finding of the roots.
- The prior of the system reads soil culture [PDF1.p049.q03] as the value `soil-greenhouse`; the source does not say whether the
  open field is included.
- The limit of about 1.5 [PDF1.p038.q03] stands in a list of the fruit-enlargement management of PDF1 p38, which names neither the system nor the place of measurement. A Dutch target of 2.0 in the root environment of a recirculating substrate stands above it [W188.q09]; the rows read both kinds of reading on one feature, so a bench log above 1.5 dS/m is checked against the target of its own system before salt injury is assumed.
- A Korean leaflet supplies 1.2 to 1.6 dS/m in January and February [W181.q07], above the 1.2 or below of [PDF1.p039.q02].
