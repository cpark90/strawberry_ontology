---
id: DX_ROOT_POOR
type: diagnosis
title: "Root development failure"
status: draft
aliases: [DGN_ROOT_POOR]
sources: [PDF1, PDF2, PDF3]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [SUB_EC, ENV_TEMP_SOIL, PHY_ROOT_DISORDER]
  consumes: [terms]
---
# Root development failure

## Summary

`DX_ROOT_POOR` is root development failure, a systemic diagnosis: a disorder in which a high EC, a low temperature and
over-wet or over-dry conditions of the root zone lower the vigor of the roots, and the growth of the shoot slows together with
it. Its threshold conditions are grounded in the units [`../knowledge/substrate/ec.md`](../knowledge/substrate/ec.md)
(`SUB_EC`) and [`../knowledge/environment/temperature/soil.md`](../knowledge/environment/temperature/soil.md)
(`ENV_TEMP_SOIL`); the relation `grounded_in` names in addition
[`../knowledge/physiological/root-disorder.md`](../knowledge/physiological/root-disorder.md) (`PHY_ROOT_DISORDER`). As the EC
reaches 1.2 or above, the roots brown gradually [PDF1.p039.q01], and the low-temperature limit of the soil temperature is 12 to
13 °C [PDF1.p017.q02]. The statements of PDF2 reinforce the diagnosis with the mechanism from a high EC, osmosis and low
temperature to the suppression of the roots. A feature is referenced by its entity id; its definition stands in the registry
[`../entities/features.md`](../entities/features.md).

## Conditions

The diagnosis reads the following features: `FT_REC`, the substrate EC as the zone mean of the raw column `substrate_ec_ds_m`;
`FT_REC_MAX`, the zone maximum of `substrate_ec_ds_m`; `FT_RT`, the substrate temperature; and `FT_RWC`, the substrate water
content.

- **High substrate EC** (`FT_REC`, `FT_REC_MAX`): in extremely sandy soil the disorder occurs from EC 1.0, and in ordinary
  soil the plants die rapidly from EC 1.5 [PDF1.p027.q04]. As the EC reaches 1.2 or above, the roots brown gradually
  [PDF1.p039.q01]. The condition reads these values in dS/m: rapid death at an EC of 1.5 dS/m or above in ordinary soil, and
  the start of the browning of the roots at an EC of 1.2 or above.
- **EC interpretation table of mixed substrate** (`FT_REC`): by the saturated extract method, in dS/m, wilting and yellowing
  of the leaf margins appear at 5.00 to 6.00 (PDF3 p16, a summary of the table), and above 6.00 the table gives wilting and no
  possible harvest [PDF3.p016.q02].
- **Low substrate temperature** (`FT_RT`): at or below the low-temperature limit of the soil temperature of 12 to 13 °C the
  growth is abnormal: the vigor of the roots falls and the uptake falls. The optimum temperature for the growth of the
  underground part is 18 to 20 °C as a standard; the low-temperature limit of the soil temperature is 12 to 13 °C; the
  high-temperature limit of the soil temperature is 30 °C, at which a growth disorder arises [PDF1.p017.q02].
- **High soil temperature and much water** (`FT_RT`, `FT_RWC`): when the soil temperature is too high, the vigor of the roots
  falls and the uptake falls; when there is much water, the air in the soil is short and the uptake is impaired
  [PDF1.p026.q02].
- **Over-wetting** (`FT_RWC`): under over-wet conditions fine roots do not emerge and the roots are mainly tap roots; in a
  severe case the roots soften and brown [PDF1.p020.q01].
- **Drying**: when the substrate dries and the soil solution is concentrated, the roots die; when the root tips die, root rot
  caused by the pathogen of phytophthora and the like occurs [PDF3.p018.q02].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `all:substrate-ec.high` | mean | undetermined | n/a | n/a | none | substrate-ec |
| C2 | supports | `all:substrate-ec.root-sandy-soil & obs:OBS_NONNUTRIENT=extremely-sandy-soil` | mean | undetermined | n/a | n/a | none | substrate-ec |
| C3 | supports | `all:substrate-ec.root-ordinary-soil & obs:OBS_NONNUTRIENT=ordinary-soil` | mean | strong | elicited | PDF1.p027.q04 | die rapidly | substrate-ec |
| C4 | supports | `all:substrate-temp.low` | mean | undetermined | n/a | n/a | none | substrate-temp |
| C5 | supports | `all:substrate-temp.high` | mean | undetermined | n/a | n/a | none | substrate-temp |
| C6 | supports | `obs:OBS_NONNUTRIENT=substrate-over-wet` | mean | undetermined | n/a | n/a | none | substrate-water |
| C7 | supports | `obs:OBS_NONNUTRIENT=substrate-dry` | mean | undetermined | n/a | n/a | none | substrate-water |
| C8 | supports | `obs:OBS_ROOT=fine-roots-absent & obs:OBS_ROOT=mainly-tap-roots` | mean | undetermined | n/a | n/a | none | root-observation |
| C9 | supports | `obs:OBS_ROOT=roots-soft-and-brown` | mean | undetermined | n/a | n/a | none | root-observation |
| C10 | supports | `obs:OBS_ROOT=new-root-emergence-suppressed & obs:OBS_ROOT=root-tips-dry-and-brown` | mean | undetermined | n/a | n/a | none | root-observation |

The ground records that state the conditions of the rows: C1 [PDF1.p039.q01]; C2 and C3 [PDF1.p027.q04]; C4 and C5
[PDF1.p017.q02], C5 also [PDF1.p026.q02]; C6 [PDF1.p020.q01] [PDF1.p026.q02]; C7 [PDF3.p018.q02]; C8 and C9 [PDF1.p020.q01]; C10
[PDF2.p034.q01].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `substrate-ec.root-sandy-soil` | `substrate-ec` | right | undetermined | 1.0 | n/a | n/a | source | PDF1.p027.q04 | in extremely sandy soil the disorder occurs from EC 1.0; the source gives no unit |
| `substrate-ec.root-ordinary-soil` | `substrate-ec` | right | undetermined | 1.5 | n/a | n/a | source | PDF1.p027.q04 | in ordinary soil the plants die rapidly from EC 1.5; the source gives no unit |

## Mechanism

- **Osmotic pressure**: the salts accumulated in the soil at high concentration keep drawing the water out of the roots by
  osmotic pressure [PDF1.p049.q02].
- **Salt concentration of the root zone**: when the salt concentration of the root zone is excessively high, it damages the
  roots and the uptake of other elements falls (PDF3 p4, a summary of the table).
- **High soil EC**: when the EC of the soil is too high, the emergence and the growth of new roots are suppressed, the root
  tips dry, brown and rot, and when the roots rot, pathogens invade (PDF2 p34, a summary).
- **Osmotic potential**: a rise of the concentration of mineral elements in the root zone lowers the osmotic potential, which
  makes the uptake of water difficult and lowers the growth (PDF2 p13, a summary).
- **Basal fertilizer**: in a substrate with too high a level of basal fertilizer the growth of the roots after transplanting
  is very slow (PDF2 p40, a summary).
- **Low temperature**: when the growth of the roots is poor under management at low temperature, the uptake falls (PDF2 p52, a
  summary).
- **Soluble salts and drainage**: the soluble salt concentration is the total concentration of the mineral nutrients that are
  dissolved and present in the root zone of the substrate [PDF2.p018.q01]. With a drainage of 30 % or more the concentration
  of mineral salts falls, and at a drainage rate of 20 % or less the salts accumulate (PDF2 p33, a summary).

## Measures

- **Irrigation after establishment**: from establishment until the flowering period the amount of irrigation is kept slightly
  low, which helps the elongation of the roots [PDF1.p019.q01].
- **Rooting agent and boric acid**: a rooting agent, a root-vigor agent and boric acid are sprayed (applied as a
  drench) [PDF1.p080.q01].
- **Shading and foliar spray**: the plants are covered with a 35 % shade net, and a rooting agent and a calcium agent are
  sprayed on the leaves [PDF1.p016.q03].
- **Fertilization and leaching**: the fertilizer concentration is lowered; the number of fertilizer applications is reduced;
  the amount of irrigation water is increased so that the salts are leached through the drainage holes [PDF3.p018.q03].
- **Double irrigation**: double irrigation with a drainage of 20 to 30 % leaches the salts (PDF2 p39) (PDF2 p40).
- **Root rot**: the cause of root rot is identified, and when a disease occurs, a fungicide is drenched into the root zone
  (PDF2 p39, a summary).

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | establishment | much-higher | elicited | PDF1.p054.q06 | root necrosis, first entry of the list of diseases at establishment |
| stage | vegetative | much-higher | elicited | PDF1.p054.q09 | wilting, first entry of the list of disorders in early growth |
| stage | flowering | much-higher | elicited | PDF1.p054.q09 | wilting, first entry of the list of disorders in early growth |
| stage | fruiting | higher | elicited | PDF1.p054.q13 | decline of root vigor, fourth entry of the list of disorders in mid growth |

## Limits

- Further conditions such as the osmotic potential, over-wetting (water content) and the toxicity of NH4 are added by
  extending `grounded_in` with the units of knowledge that hold them.
- PDF1 gives the values EC 1.0, 1.2 and 1.5 without a unit; the conditions of this diagnosis read them in dS/m.
- The statement of PDF3 p4 and the range 5.00 to 6.00 of PDF3 p16 are summaries of tables that are collapsed in the text
  extracted by OCR.
- This unit assigns wilting and yellowing of the leaf margins to 5.00 to 6.00 by the saturated extract method (PDF3 p16),
  while [`salt-injury.md`](salt-injury.md) assigns the same symptoms to 0.90 to 1.10 by the saturated extract method
  [PDF3.p016.q01]. The two readings of the table stand side by side; a comparison with the original PDF is required.
- The statements from PDF2 are summaries by page of the text of the source, the publication of the National Institute of
  Horticultural and Herbal Science on the diagnosis of the causes of physiological disorders of the strawberry and on
  corrective fertilization. They are cited by the page markers of the stored text under `reference/text/`, and the
  pages of dense tables are excluded from citation. The definition of the soluble salt concentration [PDF2.p018.q01] and the
  effect of a high soil EC on the roots [PDF2.p034.q01], which the row C10 reads, have a ground record.
- PDF2 holds no explicit threshold in dS/m for the EC of the root zone of the strawberry; its figures 6-12 and 6-13 are
  damaged in the text extracted by OCR.
- Table 4-1 of PDF2 (p21 to p23) maps symptoms to causes, for example wilting of the leaves to an excessive EC, a low pH or
  damaged roots, and can ground rules from a feature to a diagnosis; it is partly damaged by OCR, and a comparison with the
  original is recommended.
- The general section of the reinforcement from PDF2 on the management of the EC and of the root zone also states the optimum
  pH of a lightweight substrate and the alkalinity of the irrigation water; those two statements are not held by this unit
  and stand in [`calcium-deficiency.md`](calcium-deficiency.md).
- The second material of [PDF1.p080.q01] is a word of the source that reads literally as "vigor root"; whether it names a
  class of material or a product is not stated, and it is rendered as a root-vigor agent.
- The term rendered as double irrigation (PDF2 p39) (PDF2 p40) is translated literally; the summary of the source in the
  originals of this diagnosis does not describe the procedure, and the unit `SUB_EC`
  ([`../knowledge/substrate/ec.md`](../knowledge/substrate/ec.md)) holds it under the heading Double irrigation.
- PDF1 names no place of measurement for its values of the EC. The rows read the value of 1.2 and the values for sandy and for
  ordinary soil on the EC of the substrate; the value of 1.2 stands under the supply management of elevated beds and can concern
  the supplied solution.
- The over-wet and the dry substrate, the type of soil and the root symptoms have no quantitative source and stay with
  observation. The statements of the interpretation table (PDF3 p16) give no row, because no ground record holds the numbers
  5.00 and 6.00.
- The priors of establishment and of early growth rest on the link of the entries root necrosis and wilting to this diagnosis,
  which the unit [`growth-stage-ranking.md`](../knowledge/diagnosis-method/stage-disorder-matrix/growth-stage-ranking.md) states
  and the source does not.
- No ground record states a high EC and a low substrate temperature as one joint condition; the two stand as separate rows.
