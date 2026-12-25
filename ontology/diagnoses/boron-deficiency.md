---
id: DX_B_DEF
type: diagnosis
title: "Boron deficiency"
status: draft
aliases: [DGN_B_DEF]
sources: [PDF1, PDF2, PDF3, W450]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, us]
relations:
  grounded_in: [NUT_B]
  consumes: [terms]
---
# Boron deficiency

## Summary

`DX_B_DEF` is the deficiency of boron. Its conditions are grounded in the unit
[`../knowledge/nutrients/micro/B.md`](../knowledge/nutrients/micro/B.md) (`NUT_B`). Boron is an immobile element: it does
not move well within the plant, and its content is higher toward the upper parts [PDF2.p004.q01]. The deficiency therefore
appears first at the growing point and on the new leaves (PDF2 p4). The diagnosis rests on knowledge conditions and is evaluated
when its observations and conditions hold. A deficiency appears at a leaf content of 25 ppm boron or less (PDF2 p88).

## Conditions

- **Site of the symptom (requires observation)**, `OBS_SYMPTOM_PART` (growing point, new leaf): the symptom starts at the growing
  point and on the new leaves. Boron does not move well within the plant, and its content is higher toward the upper parts
  [PDF2.p004.q01] (PDF3 p47).
- **Pattern of the symptom (requires observation)**, `OBS_SYMPTOM_PATTERN` (deformation, necrosis): the apex bends inward and
  dies; the leaves become smaller, bend inward and deform; large spots occur irregularly; the terminal bud yellows and the tip
  of the new shoot dies (PDF3 p47) (PDF2 p4) (PDF1 p55).
- **pH of the supplied solution or of the substrate**, `FT_PH`: the deficiency occurs in alkaline soil, where boron is adsorbed
  on the surface of hydroxy-Al (PDF3 p46). The target of the correction is a pH of about 6.5 or below (PDF3 p48). A symptom at
  the apex together with a high pH makes a boron deficiency likely (PDF3 p46) (PDF3 p48) (PDF2 p88).
- **Shortage of soil water**: a shortage of soil water restricts the translocation to the apical meristem (PDF3 p46).
- **Antagonism**: a high ratio of Ca to B and a high ratio of Mg to B aggravate the deficiency (PDF3 p46). An excessively high
  Ca content of the substrate suppresses the uptake of B (PDF2 p50). An excess of nitrogen hinders the uptake (PDF1 p59).
- **Low temperature**, `FT_RT` (substrate temperature): low temperature induces the deficiency (a deficiency induced by low
  temperature in the strawberry Seolhyang); in that case the second and third leaves from the top become narrow (PDF2 p89).
- **Tissue content (requires observation)**, `OBS_TISSUE`: the deficiency appears at a leaf content of 25 ppm B or less; the
  content in the plant is 2 to 95 mg/kg, and the range of the proper concentration is narrow (PDF2 p88) (PDF3 p48).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=growing-point-dead` | mean | undetermined | n/a | n/a | none | `apex-symptom` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=apex-bent-inward-and-dead` | mean | undetermined | n/a | n/a | none | `apex-symptom` |
| `C3` | supports | `obs:OBS_SYMPTOM_PATTERN=terminal-bud-yellow-and-shoot-tip-dead` | mean | undetermined | n/a | n/a | none | `apex-symptom` |
| `C4` | supports | `obs:OBS_SYMPTOM_PATTERN=leaves-small-bent-inward-deformed` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `obs:OBS_SYMPTOM_PATTERN=large-irregular-leaf-spots` | mean | undetermined | n/a | n/a | none | `C5` |
| `C6` | supports | `obs:OBS_SYMPTOM_PATTERN=leaf-curl` | mean | undetermined | n/a | n/a | none | `C6` |
| `C7` | supports | `obs:OBS_ROOT=root-disorder` | mean | undetermined | n/a | n/a | none | `C7` |
| `C8` | supports | `all:supply-ph.boron-deficiency-high & obs:OBS_SYMPTOM_PART=apex` | mean | undetermined | n/a | n/a | none | `supply-ph` |
| `C9` | supports | `any:air-temp.boron-deficiency-cold` | mean | undetermined | n/a | n/a | none | `C9` |
| `C10` | supports | `obs:OBS_SYMPTOM_PATTERN=second-and-third-leaves-narrow & obs:OBS_SYMPTOM_PATTERN=weak-thin-petioles-many-at-crown` | mean | undetermined | n/a | n/a | none | `C10` |
| `C11` | supports | `obs:OBS_TISSUE=boron-25-ppm-or-below` | mean | undetermined | n/a | n/a | none | `C11` |

The ground records that state the rows: `C1` [PDF2.p004.q09] [PDF1.p055.q10]; `C2` [PDF3.p047.q01]; `C3` [PDF2.p004.q09]; `C4`
[PDF3.p047.q01]; `C5` [PDF3.p047.q01]; `C6` [PDF1.p055.q10]; `C7` [PDF1.p055.q10]; `C8` [PDF2.p088.q04]; `C9` [PDF2.p089.q03];
`C10` [PDF2.p089.q03]; `C11` [PDF2.p088.q03].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `supply-ph.boron-deficiency-high` | `supply-ph` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a high soil pH [PDF2.p088.q04]; no number |
| `air-temp.boron-deficiency-cold` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | the deficiency of Seolhyang that low temperature induces [PDF2.p089.q03]; no number |

## Mechanism

- **Immobility**: boron is an immobile element. It does not move well within the plant, and its content is higher toward the
  upper parts [PDF2.p004.q01]. The deficiency therefore appears first at the growing point and on the new leaves (PDF2 p4).

## Differential

- **Boron deficiency against calcium deficiency (important)**: the early symptoms are very similar to those of calcium
  deficiency ([`DX_CA_DEF`](calcium-deficiency.md)); both are disorders of the growing point. A symptom at the apex with a high
  pH (alkaline) makes boron deficiency likely, and a low pH (acid) points to calcium deficiency (PDF2 p88).
- **Boron deficiency and deformed fruit**: a shortage of boron causes poor germination of the pollen and constricted fruit, and
  so shares a causal axis with the diagnosis of deformed fruit ([`DX_DEFORM`](deformed-fruit.md)), whose `grounded_in` holds
  `NUT_B`. The two diagnoses are presented in parallel (PDF2 p4).

- **Boron deficiency among the causes of deformed fruit**: deformed berries come with asymmetrical leaves and stubby roots
  [W450.q21]; a laboratory of North Carolina names a critical leaf concentration of 22 ppm [W450.q33] beside the 25 ppm of
  this unit [PDF2.p088.q03]. The signs that part the causes stand in `METHOD_DEFORMED_FRUIT_DIFFERENTIAL`.

## Measures

- **Borax**: borax (Na2B4O7·10H2O) is applied at 0.5 to 1.0 kg per 10 a; the range of the proper concentration is narrow, which
  calls for caution against an excess (PDF3 p48).
- **Drench**: borax at 5.60 per 100 L or boric acid (H3BO3) at 3.29 per 100 L; the leaves are washed after the treatment
  (PDF2 p50).
- **Soil**: the soil pH is corrected to about 6.5 or below, nitrate nitrogen is changed to the ammonium form, and an
  excessive application of lime fertilizer is prohibited (PDF3 p48).

## Limits

- The amounts of borax and of boric acid per 100 L for the drench carry no unit (PDF2 p50).
- Apart from one ground id, the statements of the prose list carry page references only.
- The ground record on the pH states "high" without a number [PDF2.p088.q04], and the one on low temperature names neither a
  number nor the air or the substrate [PDF2.p089.q03]. Rows `C8` and `C9` are therefore not evaluated; the pH that row `C8` would
  read is that of the supplied solution, a proxy for the pH of the soil.
- The record on alkaline conditions [PDF3.p046.q02] states an adsorption on the surface of hydroxy-Al and names neither boron nor
  the deficiency, so alkaline conditions without a symptom at the apex give no row.
- Rows `C1` to `C7`, `C10` and `C11` stay with observation; the only number among them is the leaf content of 25 ppm, which
  needs a leaf analysis [PDF2.p088.q03].
- The shortage of soil water, the ratios of Ca and Mg to B and the excess of nitrogen carry page references only and give no
  row. A high light intensity and long days aggravate the deficiency [PDF3.p046.q01]; the registry holds no quantity for light
  or day length, so this gives no row either.
