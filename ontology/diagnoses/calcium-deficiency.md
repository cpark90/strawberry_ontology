---
id: DX_CA_DEF
type: diagnosis
title: "Calcium deficiency / tip burn"
status: draft
aliases: [DGN_CA_DEF]
sources: [PDF1, PDF2, PDF3, W108, W183, W467, W472, W852]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [NUT_CA, PHY_TIP_BURN]
  consumes: [terms]
---
# Calcium deficiency / tip burn

## Summary

`DX_CA_DEF` is the shortage of calcium and the tip burn that it causes. Its conditions are grounded in the units
[`../knowledge/nutrients/macro/Ca.md`](../knowledge/nutrients/macro/Ca.md) (`NUT_CA`) and
[`../knowledge/physiological/tip-burn.md`](../knowledge/physiological/tip-burn.md) (`PHY_TIP_BURN`). After calcium is absorbed
by the roots, its movement to the shoot depends on the transpiration stream; where the roots cannot absorb water or the leaves
cannot transpire well, calcium does not reach the growing point and the deficiency symptom appears [PDF3.p001.q01]. The
conditions are low transpiration (PDF2 p16), a high EC of the root zone with excess moisture and low temperature (PDF3 p27),
the antagonism of Mg, K and NH4-N (PDF3 p29), and a pH of the substrate that is too low [PDF2.p032.q02].

## Conditions

- **Low transpiration**, `FT_RH`: when the light intensity is low or the relative humidity is high and the transpiration
  decreases, calcium does not move to the growing point and the deficiency appears; calcium depends on the transpiration stream
  and is not retranslocated (PDF2 p16).
- **High EC of the root zone, excess moisture and low temperature**, `FT_REC`: the movement of calcium in the xylem depends on a
  shortage of soil water, on the salt concentration, on poor aeration (excess moisture) and on low temperature (PDF3 p27). The
  concentration of soluble salts is the total concentration of the mineral nutrients that are dissolved in the root zone of the
  substrate [PDF2.p018.q01]. With a drainage of 30 % or more the concentration of mineral salts falls, and at a drainage rate of
  20 % or less the salts accumulate (PDF2 p33).
- **Antagonism**: high concentrations of Mg, K and NH4-N suppress the uptake of Ca; the ratio Ca:Mg is kept at 2:1 and the
  ratio K:Ca:Mg at 4:2:1 (PDF3 p29) (PDF2 p46).
- **Acid pH**, `FT_PH`: the proper alkalinity of the irrigation water is 60 to 80 mg/L; at 50 or less the pH falls below 5.5,
  with a risk of Ca and Mg deficiency (PDF2 p32). The optimum pH of a lightweight substrate is 5.6 to 6.3 (PDF2 p12).
- **Tip burn (requires observation)**, `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN`: the margin and the tip of the new leaves
  soften, brown and become necrotic, because the movement of Ca with the transpiration stream fails
  ([`tip-burn.md`](../knowledge/physiological/tip-burn.md)). The cell development of the new leaves is reduced, the new leaves
  yellow, then become necrotic and drop, and the root tips are destroyed [PDF3.p028.q01]. The symptoms of calcium deficiency are
  the burning of the tips of the new leaves, the occurrence of hard fruit, the suppression of root elongation through the
  destruction of the root tips, and the destruction of the growing point of the shoot (PDF2 p70).
- **Seolhyang under heat and dryness**: the cultivar Seolhyang has a high calcium requirement during growth; under high
  temperature and dryness the mobility from the roots to the leaves is poor, and the leaves shrivel and brown from the tip
  [PDF1.p029.q01].
- **Fruit load, nitrogen and boron**: when the uptake of calcium is insufficient, the leaves shrivel and die blackish brown;
  the larger the fruit load, the more severe the symptoms; in the low-temperature season an excess of nitrogen hinders the
  uptake; the disorder occurs frequently when the uptake of boron is hindered by antagonism [PDF1.p047.q02].
- **Tissue content (requires observation)**, `OBS_TISSUE`: the plant holds 0.5 to 3 % Ca, a content that the conditions of the
  diagnosis state for the leaf, and the critical concentration for harvest is 0.7 % (PDF2 p3). The normal Ca fertilization of
  Seolhyang is 5.0 mM (PDF2 p71). The quantitative thresholds of the content stand in
  [`Ca.md`](../knowledge/nutrients/macro/Ca.md).

Conditions of further sources:

- Guttation at night, above 95 % relative humidity at 15 °C, goes with little tip burn [W467.q08] [W472.q01].
- A low night humidity, as in a strongly heated greenhouse, makes tip burn a problem [W467.q07] [W472.q02]. Requires observation (`OBS_NONNUTRIENT`).
- Plants that rarely show guttation typically show tip burn [W467.q06]. Requires observation (`OBS_NONNUTRIENT`).
- A drainage EC from 1.0 mS/cm upward carries a higher risk of tip burn (Japan) [W852.q03].
- An over-wet root zone under low temperature and little sunshine delays the uptake of calcium [W108.q11]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `any:rh.calcium-high` | mean | undetermined | n/a | n/a | none | `air-temp-and-humidity` |
| `C2` | supports | `obs:OBS_NONNUTRIENT=cloudy-winter-weather` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `all:substrate-ec.calcium-salts` | mean | undetermined | n/a | n/a | none | `substrate-ec` |
| `C4` | supports | `all:substrate-water.calcium-over-wet` | mean | undetermined | n/a | n/a | none | `substrate-water` |
| `C5` | supports | `all:substrate-water.calcium-shortage` | mean | undetermined | n/a | n/a | none | `substrate-water` |
| `C6` | supports | `any:air-temp.calcium-cold` | mean | undetermined | n/a | n/a | none | `air-temp-and-humidity` |
| `C7` | supports | `all:supply-ph.low` | mean | undetermined | n/a | n/a | none | `supply-ph` |
| `C8` | supports | `all:supply-ph.calcium-acid` | mean | undetermined | n/a | n/a | none | `supply-ph` |
| `C9` | supports | `any:air-temp.calcium-hot & any:rh.calcium-dry` | mean | undetermined | n/a | n/a | none | `air-temp-and-humidity` |
| `C10` | supports | `obs:OBS_EXTENT_TREND=more-severe-with-fruit-load` | mean | undetermined | n/a | n/a | none | `C10` |
| `C11` | supports | `obs:OBS_NONNUTRIENT=nitrogen-excess-in-cold-season` | mean | undetermined | n/a | n/a | none | `C11` |
| `C12` | supports | `obs:OBS_TISSUE=boron-uptake-hindered` | mean | strong | elicited | PDF1.p047.q02 | occurs heavily | `C12` |
| `C13` | supports | `obs:OBS_NONNUTRIENT=magnesium-fertilizer-excess` | mean | undetermined | n/a | n/a | none | `C13` |
| `C14` | supports | `obs:OBS_SYMPTOM_PATTERN=apex-browning-or-necrosis` | mean | undetermined | n/a | n/a | none | `new-leaf-symptom` |
| `C15` | supports | `obs:OBS_SYMPTOM_PATTERN=new-leaves-yellow-then-necrotic` | mean | undetermined | n/a | n/a | none | `new-leaf-symptom` |
| `C16` | supports | `obs:OBS_SYMPTOM_PATTERN=leaf-tips-shriveled-and-brown` | mean | undetermined | n/a | n/a | none | `new-leaf-symptom` |
| `C17` | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-shriveled-blackish-brown-dead` | mean | undetermined | n/a | n/a | none | `new-leaf-symptom` |
| `C18` | supports | `obs:OBS_ROOT=root-tips-destroyed` | mean | undetermined | n/a | n/a | none | `C18` |
| `C19` | supports | `obs:OBS_SYMPTOM_PATTERN=pistils-and-stamens-not-formed` | mean | undetermined | n/a | n/a | none | `C19` |
| `C20` | supports | `obs:OBS_TISSUE=calcium-below-0-7-percent` | mean | undetermined | n/a | n/a | none | `C20` |
| `C21` | supports | `all:supply-ph.calcium-acid & obs:OBS_SYMPTOM_PART=apex` | mean | undetermined | n/a | n/a | none | `supply-ph` |
| `C22` | opposes | `night:rh.calcium-guttation` | mean | undetermined | n/a | n/a | none | `night-humidity` |
| `C23` | supports | `obs:OBS_NONNUTRIENT=low-night-humidity-or-strong-night-heating` | mean | undetermined | n/a | n/a | none | `night-humidity` |
| `C24` | supports | `obs:OBS_NONNUTRIENT=no-guttation-in-the-morning` | mean | undetermined | n/a | n/a | none | `night-humidity` |
| `C25` | supports | `all:substrate-ec.calcium-drainage` | mean | undetermined | n/a | n/a | none | `substrate-ec` |
| `C26` | supports | `obs:OBS_NONNUTRIENT=over-wet-root-zone-with-low-light-and-cold` | mean | undetermined | n/a | n/a | none | `C26` |

The ground records that state the added rows: `C22` [W467.q08] [W472.q01]; `C23` [W467.q07] [W472.q02]; `C24` [W467.q06]; `C25` [W852.q03]; `C26` [W108.q11].

The ground records that state the rows: `C1` [PDF2.p016.q05] [PDF2.p046.q01]; `C2` [PDF2.p046.q01]; `C3` [PDF3.p027.q01]; `C4`
[PDF3.p027.q01] [PDF2.p046.q02]; `C5` [PDF3.p027.q01]; `C6` [PDF3.p027.q01]; `C7` [PDF2.p032.q02]; `C8`
[PDF3.p027.q01]; `C9` [PDF1.p029.q01]; `C10` [PDF1.p047.q02]; `C11` [PDF1.p047.q02]; `C12` [PDF1.p047.q02]; `C13`
[PDF3.p027.q01]; `C14` [PDF3.p017.q03]; `C15` [PDF3.p028.q01] [PDF2.p016.q04]; `C16` [PDF1.p029.q01]; `C17` [PDF1.p047.q02];
`C18` [PDF3.p028.q01]; `C19` [PDF2.p016.q04]; `C20` [PDF2.p003.q07]; `C21` [PDF2.p088.q04].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `rh.calcium-high` | `rh` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a high relative humidity at which the transpiration falls [PDF2.p016.q05] [PDF2.p046.q01]; no number |
| `rh.calcium-dry` | `rh` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | high temperature and dryness [PDF1.p029.q01]; no number, and the source does not say whether the air or the soil is dry |
| `air-temp.calcium-hot` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | high temperature and dryness [PDF1.p029.q01]; no number |
| `air-temp.calcium-cold` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | low temperature among the environmental conditions [PDF3.p027.q01]; no number, neither the air nor the soil is named |
| `substrate-ec.calcium-salts` | `substrate-ec` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | the salt concentration of the soil affects the movement of calcium [PDF3.p027.q01]; no number and no direction |
| `substrate-water.calcium-over-wet` | `substrate-water` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | poor aeration through excess moisture [PDF3.p027.q01], a water content of the substrate that is kept high [PDF2.p046.q02]; no number |
| `substrate-water.calcium-shortage` | `substrate-water` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a shortage of soil water [PDF3.p027.q01]; no number |
| `supply-ph.calcium-acid` | `supply-ph` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | symptoms under acid conditions of low pH [PDF2.p088.q04], a strongly acid soil pH [PDF3.p027.q01]; no number |
| `rh.calcium-guttation` | `rh` | right | undetermined | 95 | n/a | n/a | source | W467.q08 | night humidity at which guttation occurs |
| `substrate-ec.calcium-drainage` | `substrate-ec` | right | undetermined | 1.0 | n/a | n/a | source | W852.q03 | drainage EC of a bench from which the risk is higher |

## Mechanism

- **Transpiration stream**: after calcium is absorbed by the roots, its movement to the shoot is affected by the transpiration
  stream. Under conditions in which the roots cannot absorb water, or in which the transpiration from the leaves cannot proceed
  well, Ca does not move to the growing point and the deficiency symptom appears [PDF3.p001.q01].
- **No retranslocation**: after the uptake by the roots calcium moves to the upper parts through transpiration and is not
  retranslocated within the plant. In an environment that is short of calcium the growth near the growing point is suppressed
  severely, and when the transpiration decreases under low light intensity or high relative humidity, calcium deficiency occurs
  (PDF2 p16).
- **Xylem sap**: the movement of calcium in the xylem sap is affected by NH4 nutrition, by a shortage of soil water, by the
  salt concentration of the soil and the like (PDF3 p27).
- **Rank of the grounds**: the statement of PDF3 p1 is the primary ground of the mechanism, and the statement of PDF2 p16 is
  its precise ground.

## Measures

- **Foliar spray of calcium chloride**: when a visible calcium deficiency occurs, calcium chloride is sprayed on the leaves at
  intervals of one week until the symptom recovers [PDF3.p013.q01].
- **Soil and fertilization**: lime fertilizer is applied; the soil pH is corrected to about 6.0 or above
  [PDF3.p029.q01] [PDF3.p029.q02]; the ammonium form is changed to nitrate nitrogen; an excessive application of potassium and
  magnesium fertilizers is prohibited, which avoids antagonism; ventilation and irrigation are kept adequate [PDF3.p029.q01].
- **Fertilization table for Seolhyang and Keumhyang**: Ca(OH)2 at 1.125 mM, 4.17 g per 50 L, dissolved at a dilution of 1500 to
  2000 times, once every two weeks (PDF3 p30).
- **Drench and foliar spray**: a drench fertilizer mixed with calcium is applied, a calcium product that is absorbed well is
  sprayed on the leaves, and the entry of water from the side of the greenhouse is prevented [PDF1.p070.q01].
- **Spray against a calcium shortage**: calcium chloride and monocalcium phosphate are listed for spraying at 0.35
  [PDF1.p055.q08].
- **Correction by transpiration**: calcium chloride or calcium nitrate is applied to the leaves, and the transpiration is
  promoted by lowering the relative humidity or raising the temperature (PDF2 p46).

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | `establishment` | higher | elicited | PDF1.p054.q05 | fourth in the list of disorders of the establishment stage |
| stage | `fruiting` | higher | elicited | PDF1.p054.q13 | fifth in the list of disorders of mid growth |
| stage | `harvest` | much-higher | elicited | PDF1.p054.q17 | first in the list of disorders of late growth |
| cultivar | `CV_SEOLHYANG` | higher | elicited | PDF1.p004.q08 | the calcium deficiency disorder occurs heavily |

## Limits

- The statement on the xylem sap (PDF3 p27) is a summary: the text extracted by OCR breaks `NH4` into `HH4`, so a verbatim
  citation is not possible.
- The fertilization table (PDF3 p30) is a summary of a table that is collapsed in the text extracted by OCR.
- The statements of PDF2 p3, p16, p46, p70 and p71 are summaries of their pages; the statement of p16 is an excerpt of several
  sentences. The pages of PDF2 are cited by the page markers of the stored text under `reference/text/`, and the pages with
  dense tables are excluded from citation.
- The value 0.35 of the spray against a calcium shortage carries no unit in the source [PDF1.p055.q08].
- The statement on antagonism carries two page references (PDF3 p29, PDF2 p46), one from each of the two merged statements;
  they are not verified against each other.
- The item on tip burn cites the unit of knowledge without a page.
- PDF2 holds no explicit threshold in dS/m for the EC of the root zone of the strawberry; its figures 6-12 and 6-13 are damaged
  in the text extracted by OCR.
- Table 4-1 of PDF2 (p21 to p23) maps symptoms to causes, for example wilting of the leaves to an excessive EC, a low pH or
  damaged roots, and can ground rules from a feature to a diagnosis; it is partly damaged by OCR, and a comparison with the
  original is recommended.
- The statements on the soluble salts, the drainage rate, the pH of the substrate and the alkalinity are general statements
  on the management of the EC and of the root zone; they are not specific to this diagnosis.
- Among the conditions that a feature reads, only the low pH has a number: a substrate pH of 5.5 or below [PDF2.p032.q02], read
  on the pH of the supplied solution as a proxy. The source gives no number for the high humidity, the salt concentration, the
  water of the substrate, the low temperature and the heat with dryness, so rows `C1`, `C3` to `C6`, `C8`, `C9` and
  `C21` are not evaluated.
- Rows `C2` and `C10` to `C20` stay with observation. The registry holds no observation item for the weather, the fruit load and
  the fertilization; the rows place them under `OBS_NONNUTRIENT` and `OBS_EXTENT_TREND`.
- The antagonism of NH4-N, with an allowable range of 30 to 40 ppm in the substrate [PDF2.p046.q04], and the ratio of Ca to Mg
  of 2:1 [PDF2.p046.q05] give no row, because the registry holds no quantity for the ions of the substrate; the light intensity
  [PDF2.p016.q05] has none either.
- The row of the drainage EC reads the EC of the substrate as a proxy of the drainage.
- At the lowest supply EC of a Korean trial the leaf tips blackened, which the article ascribes to a high root-zone pH [W183.q13]; a stronger solution raised tip burn elsewhere [W472.q03]. The direction by EC is therefore not single.
