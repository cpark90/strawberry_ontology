---
id: TBL_DISEASE_SUMMARY
type: knowledge
title: "Disease summary table"
status: draft
domain: diseases
sources: [PDF1]
confidence: low
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
---
# Disease summary table

## Summary

This unit holds the table "Kinds of disease and methods of transmission" [PDF1.p109.q01] of PDF1 p109 to p110. The numbers of
the source are kept: growth temperature, primary and secondary method of transmission, and degree of damage. The source
introduces the table with two statements: once cultivation has started it becomes continuous cropping, so the density of disease
rises, and because the crop is grown all year inside the facility, transmission occurs easily [PDF1.p109.q02].

## Table

The header of the table on PDF1 p110 reads: kind, pathogen, growth temperature (°C), primary method of transmission, secondary
method of transmission, degree of damage [PDF1.p110.q12]. The rows below are those of the source [PDF1.p110.q13].

| Kind | Pathogen | Growth temperature (°C) | Primary transmission | Secondary transmission | Degree of damage |
|---|---|---|---|---|---|
| Phytophthora | fungus | 28 to 20 (as printed) | soil | soil (irrigation water) | +++ |
| Anthracnose | fungus | 28 to 32 | rain, wind | none | +++ |
| Powdery mildew | fungus | 15 to 25 | diseased residue | air (wind) | ++ |
| Damping-off | fungus | 15 to 30 | soil, seed | soil | + |
| Sclerotinia | fungus | around 20 | soil | wind | + |
| Gray mold | fungus | around 20 | diseased residue | wind | + |
| Bacterial spot, angular leaf spot | bacterium | around 25 | soil | soil | + |
| Root rot | fungus | 23 to 25 | soil | soil (irrigation water) | + |
| Vine blight, vine split disease | fungus | 20 to 30 | soil | air, soil | + |
| Virus disease | virus | 20 to 30 | diseased residue, seed | aphids, seed aphids, sap | +++ |

## Comparison with the detailed descriptions

- **Phytophthora**: the summary table prints the growth temperature of phytophthora as "28~20", a descending notation. The
  detailed description of PDF1 p90 calls the pathogen a mid-to-high-temperature fungus [PDF1.p090.q19]. The notation of the
  source is kept and is not corrected.
- **Diseases with no row**: the summary table has no row for wilt, crown rot, snake eye, double spot and slime mold. Their
  individual descriptions are in [wilt.md](wilt.md), [crown-rot.md](crown-rot.md), [snake-eye.md](snake-eye.md),
  [double-spot.md](double-spot.md) and [slime-mold.md](slime-mold.md).

## Source images

The diagnostic images of the source pages that this unit cites. The store and the naming rule are in `assets/pdf_images/`. This
unit is a summary table: the description of the symptoms of each disease is in the detailed units, and the images here are
examples for a representative row of the table.

- `PDF1-p090-01` ([image](../../../assets/pdf_images/PDF1/PDF1-p090-01.jpg))
  - **Observation**: several plants on a bed with drooping leaves, dried reddish brown and wilted overall.
  - **Ground**: the representative symptom of the row for phytophthora in the summary table (fungus, growth temperature printed
    as "28~20", soil, soil (irrigation water), degree of damage +++) (PDF1 p90).
  - **Use for diagnosis**: wilting of the whole plant is an example image for the row for phytophthora.
- `PDF1-p090-02` ([image](../../../assets/pdf_images/PDF1/PDF1-p090-02.jpg))
  - **Observation**: a close-up of rotted roots and stem base covered with grayish-white mold, with softened roots.
  - **Ground**: the row for phytophthora in the summary table (primary transmission by soil, secondary transmission by soil
    (irrigation water)), a disease transmitted through soil and root zone (PDF1 p90).
  - **Use for diagnosis**: white mold and softening in the root zone are an example for the row for phytophthora (transmission
    through soil).
- `PDF1-p090-03` ([image](../../../assets/pdf_images/PDF1/PDF1-p090-03.jpg))
  - **Observation**: of three strawberry fruits on a blue-green background, two are softened and discolored water-soaked
    grayish white.
  - **Ground**: the representative symptom of the row for phytophthora in the summary table (invasion of the fruit) (PDF1 p90).
  - **Use for diagnosis**: a water-soaked discoloration of the fruit is an example for the row for phytophthora.

## Limits

- **Phytophthora, growth temperature**: the value "28~20" is the notation of the source and requires confirmation against the
  original PDF.
- **Anthracnose, secondary transmission**: the cell is empty in the source; the table writes `none`.
- **Virus disease, secondary transmission**: the cell is translated literally as "aphids, seed aphids, sap"; the source text
  is that of a table cell, and how its words divide is undetermined.
- **Vine blight and vine split disease**: the two names are translated literally from the terms of the source. A relation
  between the name rendered as vine split disease and the wilt group is not stated in the source: no source.
- **Images**: the ground statements of the three images are cited by page only (PDF1 p90).
