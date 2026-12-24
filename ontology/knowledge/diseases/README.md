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

| Unit | Disease | Id |
|---|---|---|
| [phytophthora.md](phytophthora.md) | Phytophthora: soil-borne and water-borne, a mid-to-high-temperature fungus, frequent with over-wetting and poor ventilation | DIS_PHYTOPHTHORA |
| [anthracnose.md](anthracnose.md) | Anthracnose: frequent under hot, humid conditions, optimum 23 °C | DIS_ANTHRAX |
| [powdery-mildew.md](powdery-mildew.md) | Powdery mildew: hot, dry conditions, loss of vigor, temperature difference | DIS_POWDERY |
| [gray-mold.md](gray-mold.md) | Gray mold: cool, humid conditions, poor ventilation, a saprophytic fungus | DIS_GRAY_MOLD |
| [wilt.md](wilt.md) | Wilt: high temperature and acid soil, chlamydospores transmitted through the roots | DIS_WILT |
| [crown-rot.md](crown-rot.md) | Crown rot (crown browning): early low temperature and over-wetting, water drops on the new shoots | DIS_CROWN_ROT |
| [sclerotinia.md](sclerotinia.md) | Sclerotinia: a soil-borne disease of continuous cropping, cool, humid conditions | DIS_SCLEROTINIA |
| [snake-eye.md](snake-eye.md) | Snake eye: heavy clay soil, early nursery period at 18 to 22 °C | DIS_SNAKE_EYE |
| [double-spot.md](double-spot.md) | Double spot: airborne, frequent with a shortage of fertilizer and poor growth | DIS_DOUBLE_SPOT |
| [slime-mold.md](slime-mold.md) | Slime mold: Myxomycota, cool, humid conditions and contaminants | DIS_SLIME_MOLD |
| [virus.md](virus.md) | Virus disease: vectored by aphids, infection of young plants, four viruses | DIS_VIRUS |
| [misc-summary-only.md](misc-summary-only.md) | Diseases listed only in the summary table (damping-off, bacterial spot and angular leaf spot, root rot, vine blight and vine split disease): no individual detail in the source | DIS_MISC_SUMMARY |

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
