---
type: index
title: "Disease"
---
# Disease

## Scope

This directory holds the diseases of the strawberry, one unit per disease. Each unit keeps four axes of the source: conditions
of occurrence, symptoms, spread and management. Every statement carries its ground id or its page of PDF1; a statement with no
source is marked "no source". Temperatures, numbers and disease names follow the source. The text of the source is under
`reference/text/`.

## Units

<!-- generated:units -->
| id | document | title | status |
|---|---|---|---|
| `DIS_ANGULAR_LEAF_SPOT` | [angular-leaf-spot.md](angular-leaf-spot.md) | Angular leaf spot (Xanthomonas fragariae) | draft |
| `DIS_ANTHRAX` | [anthracnose.md](anthracnose.md) | Anthracnose | draft |
| `DIS_BLACK_ROOT_ROT` | [black-root-rot.md](black-root-rot.md) | Black root rot complex | draft |
| `DIS_CHARCOAL_ROT` | [charcoal-rot.md](charcoal-rot.md) | Charcoal rot (Macrophomina crown rot) | draft |
| `DIS_CROWN_ROT` | [crown-rot.md](crown-rot.md) | Crown rot | draft |
| `DIS_DOUBLE_SPOT` | [double-spot.md](double-spot.md) | Double spot | draft |
| `DIS_FLOWER_MOLD` | [flower-mold.md](flower-mold.md) | Flower mold (blossom blight by Cladosporium) | draft |
| `DIS_FUSARIUM_WILT_RACES` | [fusarium-wilt-races.md](fusarium-wilt-races.md) | Fusarium wilt: races of the pathogen, routes of infection and management | draft |
| `DIS_GRAY_MOLD_EPIDEMIOLOGY` | [gray-mold-epidemiology.md](gray-mold-epidemiology.md) | Gray mold epidemiology: infection by temperature and wetness duration | draft |
| `DIS_GRAY_MOLD` | [gray-mold.md](gray-mold.md) | Gray mold | draft |
| `DIS_LEAF_SCORCH_LEAF_BLIGHT` | [leaf-scorch-leaf-blight.md](leaf-scorch-leaf-blight.md) | Leaf scorch (Diplocarpon earliana) and Phomopsis leaf blight | draft |
| `DIS_LEAF_SPOT_DIFFERENTIAL` | [leaf-spot-differential.md](leaf-spot-differential.md) | Telling the leaf spot diseases apart | draft |
| `DIS_LEATHER_ROT` | [leather-rot.md](leather-rot.md) | Leather rot of fruit (Phytophthora cactorum) | draft |
| `DIS_MISC_SUMMARY` | [misc-summary-only.md](misc-summary-only.md) | Miscellaneous summary-only diseases | draft |
| `DIS_NEOPESTALOTIOPSIS` | [neopestalotiopsis.md](neopestalotiopsis.md) | Neopestalotiopsis leaf spot and fruit rot (Pestalotia) | draft |
| `DIS_PHYTOPHTHORA` | [phytophthora.md](phytophthora.md) | Phytophthora | draft |
| `DIS_POWDERY_MILDEW_EPIDEMIOLOGY` | [powdery-mildew-epidemiology.md](powdery-mildew-epidemiology.md) | Powdery mildew epidemiology: temperature, humidity and free water | draft |
| `DIS_POWDERY` | [powdery-mildew.md](powdery-mildew.md) | Powdery mildew | draft |
| `DIS_RED_STELE` | [red-stele.md](red-stele.md) | Red stele (Phytophthora root rot) | draft |
| `DIS_BUD_ROT` | [rhizoctonia-bud-rot.md](rhizoctonia-bud-rot.md) | Bud rot (Rhizoctonia) | draft |
| `DIS_RHIZOPUS_ROT` | [rhizopus-rot.md](rhizopus-rot.md) | Rhizopus rot (leak) and Mucor fruit rot | draft |
| `DIS_ROOT_CROWN_DIFFERENTIAL` | [root-and-crown-differential.md](root-and-crown-differential.md) | Telling root and crown diseases apart | draft |
| `DIS_SCLEROTINIA` | [sclerotinia.md](sclerotinia.md) | Sclerotinia | draft |
| `DIS_SLIME_MOLD` | [slime-mold.md](slime-mold.md) | Slime mold | draft |
| `DIS_SNAKE_EYE` | [snake-eye.md](snake-eye.md) | Snake eye | draft |
| `TBL_DISEASE_SUMMARY` | [summary-table.md](summary-table.md) | Disease summary table | draft |
| `DIS_VERTICILLIUM_WILT` | [verticillium-wilt.md](verticillium-wilt.md) | Verticillium wilt | draft |
| `DIS_VIRUS_SPECIES_VECTORS` | [virus-species-vectors.md](virus-species-vectors.md) | Named strawberry viruses and their vectors | draft |
| `DIS_VIRUS` | [virus.md](virus.md) | Virus | draft |
| `DIS_WILT` | [wilt.md](wilt.md) | Wilt | draft |
<!-- /generated -->

## Summary table and related units

- **Summary table**: [summary-table.md](summary-table.md) holds the table "Kinds of disease and methods of transmission"
  [PDF1.p109.q01] of PDF1 p109 to p110, with the numbers of the source (TBL_DISEASE_SUMMARY).
- **Integrated pest management**: integrated control and the practice of control are a separate domain, not a part of the
  diseases: [../ipm/README.md](../ipm/README.md) (IPM_SEASONAL, the prescriptions by season, in
  [../ipm/ipm-seasonal.md](../ipm/ipm-seasonal.md); IPM_SPRAY_PRACTICE, the procedure of spraying, in
  [../ipm/spray-practice.md](../ipm/spray-practice.md)). Control that cuts across diseases and pests is read there.

## Limits

- **Wilt, bacterial or fungal**: PDF1 p30 calls wilt a bacterial disease and PDF1 p84 describes transmission by the
  chlamydospores of a fungus. The two wordings conflict; a comparison with the original PDF is required. The statement is kept
  inline in [wilt.md](wilt.md).
- **Phytophthora, growth temperature**: the summary table prints the growth temperature of phytophthora as "28~20". The notation
  requires confirmation against the original PDF; see the limits of [summary-table.md](summary-table.md).
- **Duplicate text on pests**: the body text of PDF1 p99 to p101 on the strawberry leaf beetle, the flower weevil and a third
  insect, whose name translates literally as small black leaf-rolling weevil, is duplicated in the source. This is an issue of
  the pests; see [../pests/README.md](../pests/README.md) and
  [../pests/strawberry-leaf-beetle.md](../pests/strawberry-leaf-beetle.md).
