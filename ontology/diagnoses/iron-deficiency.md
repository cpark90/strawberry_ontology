---
id: DX_FE_DEF
type: diagnosis
title: "Iron deficiency"
status: draft
aliases: [DGN_FE_DEF]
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
  grounded_in: [NUT_FE]
  consumes: [terms]
---
# Iron deficiency

## Summary

This diagnosis holds the conditions of iron deficiency, grounded in the unit of knowledge `NUT_FE` ([`../knowledge/nutrients/micro/Fe.md`](../knowledge/nutrients/micro/Fe.md)). It is a diagnosis by knowledge conditions: it is evaluated when its observations and conditions hold. The deficiency appears first on the new leaves, because iron is poorly mobile (PDF2 p4). A pH of 6.6 or above induces it (PDF1 p62) (PDF3 p34), and it appears at a leaf Fe content of 40 ppm or less (PDF2 p75).

## Conditions

- **Site of expression (localization by mobility)**: `OBS_SYMPTOM_PART` reads new leaf; requires observation. The symptom starts on the new (upper) leaves and moves to the lower part (PDF2 p4) (PDF3 p35); the first symptoms occur on the newly emerged leaves (PDF3 p35).
- **Pattern**: `OBS_SYMPTOM_PATTERN` reads interveinal chlorosis; requires observation. The new leaves show an interveinal yellowish-white discoloration while the veins stay dark green; as it worsens it spreads over the whole leaf, and malformed (constricted) fruit accompanies it (PDF2 p4) (PDF3 p35) (PDF1 p55).
- **pH threshold (the pH that induces the deficiency)**: `FT_PH` (pH of the supplied solution) of 6.6 or above (alkaline); the target of the correction is about 6.5 or below (PDF1 p62) (PDF3 p34) (PDF3 p36). A rise of the soil pH (alkaline conditions, an excess of lime) and a pH of 6.6 or above bring a disorder of uptake (PDF3 p34) (PDF1 p62).
- **Antagonism**: an excess of heavy metals in the medium (Mn and Cu in particular), a high concentration of phosphate ions and an excessive application of nitrate nitrogen hinder the uptake and the translocation of Fe (PDF2 p4) (PDF3 p34). A rise of the concentration of CO2 and of bicarbonate (HCO3) in the soil lowers the amount of Fe taken up (PDF3 p34). An excess of the heavy metals Mn, Cu and Zn and a high level of phosphate (P) inhibit the uptake of Fe (PDF2 p4) (PDF2 p52) (PDF3 p5).
- **Environment**: `FT_RT` (substrate temperature). The uptake of Fe falls when root growth is poor through low temperature and over-irrigation (a high water content of the growing medium) (PDF2 p52) (PDF1 p62).
- **Tissue threshold**: `OBS_TISSUE`; requires observation (leaf analysis). The deficiency appears at a leaf Fe content of 40 ppm or less (PDF2 p75).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PART=symptom-starts-on-young-leaves` | mean | undetermined | n/a | n/a | none | `young-leaf-symptom` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=interveinal-chlorosis-young-leaves` | mean | undetermined | n/a | n/a | none | `young-leaf-symptom` |
| `C3` | supports | `obs:OBS_SYMPTOM_PATTERN=constricted-deformed-fruit` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `all:supply-ph.high` | mean | undetermined | n/a | n/a | none | `supply-ph` |
| `C5` | supports | `obs:OBS_NONNUTRIENT=manganese-over-application` | mean | undetermined | n/a | n/a | none | `C5` |
| `C6` | supports | `obs:OBS_NONNUTRIENT=nitrate-over-application` | mean | undetermined | n/a | n/a | none | `C6` |
| `C7` | supports | `obs:OBS_TISSUE=phosphorus-high` | mean | undetermined | n/a | n/a | none | `C7` |
| `C8` | supports | `obs:OBS_TISSUE=iron-40-ppm-or-less` | mean | undetermined | n/a | n/a | none | `C8` |

The ground records that state the conditions of the rows: `C1` [PDF2.p004.q16] [PDF3.p035.q01]; `C2` [PDF3.p035.q01] [PDF1.p055.q11]; `C3` [PDF1.p055.q12]; `C4` [PDF1.p039.q04] [PDF3.p034.q01]; `C5` [PDF3.p034.q02]; `C6` [PDF3.p034.q02]; `C7` [PDF2.p004.q17]; `C8` [PDF2.p075.q01].

## Mechanism

- **Mobility**: iron (Fe) is an immobile element, so its deficiency is expressed first on the new (upper) leaves. Iron is poorly mobile, and so, unlike that of magnesium, its symptom appears on the side of the young leaves (PDF2 p4).

## Differential

- **Principle of the cause of a micronutrient deficiency (marked important)**: when iron deficiency is observed, it is not concluded to be a shortage of fertilization; an excessive fertilization with the antagonistic elements (Mn, Cu, Zn) is suspected first (PDF2 p58). The ground is the unit [`micronutrient-deficiency-principle.md`](../knowledge/diagnosis-method/stage-disorder-matrix/micronutrient-deficiency-principle.md).
- **Iron deficiency against magnesium deficiency**: both show interveinal chlorosis, but iron deficiency is expressed on the new leaves (immobile) and magnesium deficiency on the old leaves (mobile); the two are told apart by the site (PDF2 p4).
- **Iron deficiency against manganese deficiency**: both show interveinal chlorosis of the new leaves. Iron deficiency is induced at pH > 6.6 and manganese deficiency at pH ≥ 7.0, and the two can be expressed together; they are told apart by the pH and by the antagonistic elements ([`DX_MN_DEF`](manganese-deficiency.md)) (PDF3 p34) (PDF3 p40).

## Measures

- **Foliar application**: ferrous sulfate (FeSO4) or ferric chloride at 0.1 to 0.2% is sprayed on the leaves 5 to 6 times, every other day (PDF3 p36).
- **Soil and fertilizer**: the soil acidity is corrected to about 6.5 or below (slightly acid), nitrate nitrogen is changed to the ammonium form, and excessive fertilization with calcium and magnesium is avoided (PDF3 p36).
- **Temperature and irrigation water**: the soil temperature is kept up in the low-temperature season, shading is applied in the high-temperature season, and the irrigation water is acidified to pH 5.8 (PDF1 p62) (PDF3 p11).

## Limits

- The prose of this diagnosis carries page references; the Korean originals record no ground id for it. The ground ids of the rows were read from the ground records.
- The condition on pH is headed in the original as a threshold of the pH of the supplied solution or of the substrate, it reads `FT_PH`, and its sources speak of the soil pH (PDF1 p62) (PDF3 p34); the original does not state how the three relate.
- The iron salt of the foliar application is named in the original by an older compound name with the formula FeSO4; it is read as ferrous sulfate (PDF3 p36).
- The row `C4` reads the pH of 7 or above, at which iron and manganese run short [PDF1.p039.q04]. The pH of 6.6 or above of the prose stands in no ground record, so no term holds it.
- The site, the pattern, the fruit, the antagonisms and the tissue content have no sensor and stay with observation. The heavy metals of the medium, the CO2 and the bicarbonate of the soil, and poor root growth through low temperature and over-irrigation have no row: the first three have no quantity in the registry of terms, and no ground record states the last as a cause.
- The registry of features holds no observation item for the history of fertilization, irrigation, cropping and harvest. The rows on that history name `OBS_NONNUTRIENT`, whose question on an unusual treatment is the nearest item.
- The table of PDF1 p62 lists whole young leaves that turn yellowish white [PDF1.p062.q06] and roots that are inhibited and turn brown [PDF1.p062.q07] in its column of iron shortage. The unit `NUT_FE` renders both under excess, and this diagnosis holds no row for them until the unit is corrected.
