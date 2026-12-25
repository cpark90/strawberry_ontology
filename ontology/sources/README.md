---
type: index
title: "Sources"
---
# Sources

This directory holds one unit per source of the knowledge base. A unit states what the source is, its tier, the date it was
read, how its text was read and what is damaged in it. A stored document has the id `PDF<n>` and names its file under
`reference/` and its text under `reference/text/`; a source of the web has the id `W<nnn>` and names its URL. The head fields of
a source unit and the tiers are stated in [`../ONTOLOGY.md`](../ONTOLOGY.md), and the form of the unit in
[`../../docs/rules/authoring.md`](../../docs/rules/authoring.md).

## The three first sources

| id | file | pages | content | text | use as ground |
|---|---|---|---|---|---|
| `PDF1` | `reference/about_strawberry1.pdf` | 119 | the cultivation of the strawberry (Seolhyang) in general, diseases and pests, physiological disorders | extracted as text | the main ground |
| `PDF3` | `reference/about_strawberry3.pdf` | 48 | the diagnosis and the solution of nutrient disorders of horticultural crops: the mechanisms of calcium, of the EC and of the root zone | extracted as text | the supporting ground for the root zone and for calcium |
| `PDF2` | `reference/about_strawberry2.pdf` | 93 | the publication of the National Institute of Horticultural and Herbal Science on the diagnosis of the causes of physiological disorders of strawberry and on corrective fertilization: deficiency and excess by element | a scan, read by OCR with Tesseract into `reference/text/pdf2_clean.txt` | the supporting ground for the nutrient disorders by element; it complements `PDF3` |

- **Citation**: a statement cites the ground id of its record, `[PDF1.p086.q12]`, or a page reference, `(PDF1 p110)`. The page
  is that of the page marker of the text extracted with `pdftotext`.
- **Combination**: a diagnosis cites `PDF1` for the phenomenon and the prescription together with `PDF3` for the mechanism, as
  a principle.

## Units

The table below is generated from the heads of the units by `python3 tools/kb.py index` and is never edited by hand.

<!-- generated:sources -->
| id | document | title | tier | read | status |
|---|---|---|---|---|---|
| `PDF1` | [pdf1.md](pdf1.md) | Strawberry cultivation, diseases, pests and physiological disorders: lecture material | T3 | 2026-07-19 | current |
| `PDF2` | [pdf2.md](pdf2.md) | Diagnosis of the causes of physiological disorders of strawberry and methods of corrective fertilization | T1 | 2026-07-19 | current |
| `PDF3` | [pdf3.md](pdf3.md) | Diagnosis and solution of nutrient disorders of horticultural crops | undetermined | 2026-07-19 | current |
| `W100` | [w100.md](w100.md) | Strawberry: the plant | T2 | 2026-12-25 | current |
| `W101` | [w101.md](w101.md) | Control of flowering and runnering in strawberry | T2 | 2026-12-25 | current |
| `W102` | [w102.md](w102.md) | A roadmap for research in octoploid strawberry | T2 | 2026-12-25 | current |
| `W103` | [w103.md](w103.md) | Investigation of growth characteristics of commercial cultivars and classification into cropping system based on degree and duration of dormancy in strawberry | T2 | 2026-12-25 | current |
| `W104` | [w104.md](w104.md) | Flower bud differentiation and growth characteristics of strawberry through automatic control of temperature and day length | T2 | 2026-12-25 | current |
| `W105` | [w105.md](w105.md) | Effect of low temperature-darkness treatment on floral initiation and flowering response of Korean strawberry cultivars | T2 | 2026-12-25 | current |
| `W106` | [w106.md](w106.md) | Effect of cold treatment for mother plants of new strawberry cultivars bred in Korea on the production of runners and daughter plants | T2 | 2026-12-25 | current |
| `W107` | [w107.md](w107.md) | Techniques of pollinator use by crop: greenhouse strawberry | T1 | 2026-12-25 | current |
| `W108` | [w108.md](w108.md) | Issue of agricultural technology of the month: the yield of high-income greenhouse strawberry depends on the growth environment | T1 | 2026-12-25 | current |
| `W109` | [w109.md](w109.md) | Effect of germination temperature, spermine and putrescine on pollen viability of strawberry | T2 | 2026-12-25 | current |
| `W110` | [w110.md](w110.md) | Bee pollination improves crop quality, shelf life and commercial value | T2 | 2026-12-25 | current |
| `W111` | [w111.md](w111.md) | Poor pollination | T2 | 2026-12-25 | current |
| `W112` | [w112.md](w112.md) | Low temperature injury to strawberries | T2 | 2026-12-25 | current |
| `W113` | [w113.md](w113.md) | Roles of abscisic acid in regulating ripening and quality of strawberry, a model non-climacteric fruit | T2 | 2026-12-25 | current |
| `W114` | [w114.md](w114.md) | Strawberry: guidelines for the conduct of tests for distinctness, uniformity and stability (TG/22/11) | T1 | 2026-12-25 | current |
| `W115` | [w115.md](w115.md) | Breeding of new cultivar 'Hongsil' in forcing culture of strawberry for export | T2 | 2026-12-25 | current |
| `W116` | [w116.md](w116.md) | Breeding of inbred lines 'Wongyo 3115' and 'Wongyo 3116' in strawberry | T2 | 2026-12-25 | current |
| `W117` | [w117.md](w117.md) | Breeding of 'Seeberry' F1 hybrid strawberry | T2 | 2026-12-25 | current |
| `W118` | [w118.md](w118.md) | Genomic selection for F1 hybrid breeding in strawberry (Fragaria x ananassa) | T2 | 2026-12-25 | current |
| `W119` | [w119.md](w119.md) | Development of F1-hybrid strawberry of seed propagation type named 'Yotsuboshi' by collaborative breeding among institutes | T2 | 2026-12-25 | current |
| `W120` | [w120.md](w120.md) | Results of the localization of strawberry cultivars in numbers (RDA Green Magazine, February 2022) | T1 | 2026-12-25 | current |
| `W121` | [w121.md](w121.md) | Everything about Korean strawberries in data (RDA Green Magazine, February 2020) | T1 | 2026-12-25 | current |
| `W122` | [w122.md](w122.md) | Interview with a researcher of the Vegetable Research Division of the National Institute of Horticultural and Herbal Science on strawberry cultivars (RDA Green Magazine, February 2022) | T1 | 2026-12-25 | current |
| `W123` | [w123.md](w123.md) | Korean strawberries: history, ways of growing and representative domestic cultivars (RDA Green Magazine, February 2020) | T1 | 2026-12-25 | current |
| `W124` | [w124.md](w124.md) | 'Kuemsil', a strawberry variety suitable for forcing culture (Korean Journal of Breeding Science 52(2):184-189) | T2 | 2026-12-25 | current |
| `W125` | [w125.md](w125.md) | 'Altaking': an exportable strawberry variety with large-sized fruit (Korean Journal of Breeding Science 53(4):508) | T2 | 2026-12-25 | current |
| `W126` | [w126.md](w126.md) | 'Arihyang', a strawberry variety with highly firm and large-sized fruit for forcing culture (Korean Journal of Breeding Science 50(4):497-503) | T2 | 2026-12-25 | current |
| `W127` | [w127.md](w127.md) | Breeding of new cultivar 'Hongsil' in forcing culture of strawberry for export (Korean Journal of Plant Resources 31(1):90-94) | T2 | 2026-12-25 | current |
| `W128` | [w128.md](w128.md) | Breeding of 'Daewang' strawberry for forcing culture with good taste and fragrance (Korean Journal of Horticultural Science and Technology 31(5):648-651) | T2 | 2026-12-25 | current |
| `W129` | [w129.md](w129.md) | A new strawberry 'Jukhyang' with high sugar content and firmness (Acta Horticulturae 1117:39-44), abstract | T2 | 2026-12-25 | current |
| `W130` | [w130.md](w130.md) | Characteristics of new ever-bearing strawberry 'Jangha' bred for high soluble solids contents (Horticultural Science and Technology 35(3):381-386) | T2 | 2026-12-25 | current |
| `W131` | [w131.md](w131.md) | Breeding of new ever-bearing strawberry 'Miha' with high hardness (Korean Journal of Plant Resources 37(1):87-92) | T2 | 2026-12-25 | current |
| `W132` | [w132.md](w132.md) | Comparative transcriptome and metabolome analyses of two strawberry cultivars with different storability (PLoS ONE 15(12):e0242556) | T2 | 2026-12-25 | current |
| `W133` | [w133.md](w133.md) | Press release of the Rural Development Administration: combined technical support raises exports of the strawberry 'Kingsberry' | T1 | 2026-12-25 | current |
| `W134` | [w134.md](w134.md) | Interview with the chairman of the Kingsberry growers' association of Nonsan (RDA Green Magazine, November 2021) | T3 | 2026-12-25 | current |
| `W135` | [w135.md](w135.md) | Comparative analysis of the fruit characteristics of four strawberry cultivars commonly grown in South Korea (Korean Journal of Horticultural Science and Technology 34(3):396-404) | T2 | 2026-12-25 | current |
| `W136` | [w136.md](w136.md) | Characteristics and trends of strawberry cultivars throughout the cultivation season in a greenhouse (Horticulturae 7(2):30) | T2 | 2026-12-25 | current |
| `W137` | [w137.md](w137.md) | Act on the Protection of New Varieties of Plants of the Republic of Korea, in force 2025-10-01 (Act No. 21065) | T1 | 2026-12-25 | current |
| `W138` | [w138.md](w138.md) | Characteristics of strawberry cultivars commonly grown in California (UC IPM Pest Management Guidelines: Strawberry) | T2 | 2026-12-25 | current |
| `W139` | [w139.md](w139.md) | Strawberries in data: harvest by prefecture and the main cultivars of the leading prefectures (aff, magazine of the Ministry of Agriculture, Forestry and Fisheries of Japan, December 2026) | T1 | 2026-12-25 | current |
| `W140` | [w140.md](w140.md) | Good strawberry transplants begin with the management of the mother plant | T1 | 2026-12-25 | current |
| `W141` | [w141.md](w141.md) | Strawberry plants after harvest used as mother plants for cutting propagation | T1 | 2026-12-25 | current |
| `W142` | [w142.md](w142.md) | Management of strawberry transplants against the diseases and pests of summer | T1 | 2026-12-25 | current |
| `W143` | [w143.md](w143.md) | Transplanting and early management of strawberry in forcing culture | T1 | 2026-12-25 | current |
| `W144` | [w144.md](w144.md) | Timely control of the main fungal diseases of strawberry | T1 | 2026-12-25 | current |
| `W145` | [w145.md](w145.md) | Management of the mother plant for good transplants of summer strawberry | T1 | 2026-12-25 | current |
| `W146` | [w146.md](w146.md) | Planting materials, controlled environment berry production information | T2 | 2026-12-25 | current |
| `W147` | [w147.md](w147.md) | Manual for raising farm income by crop, vegetables: strawberry | T1 | 2026-12-25 | current |
| `W148` | [w148.md](w148.md) | Effects of transplanting and runner releasing times of mother plants for the control of daughter plant production time in cutting strawberries | T2 | 2026-12-25 | current |
| `W149` | [w149.md](w149.md) | Impact of transplant timing of mother plants for seedling strawberries on growth and development of daughter plants and initial field stage | T2 | 2026-12-25 | current |
| `W150` | [w150.md](w150.md) | Impact of runner development of mother plants during seedling strawberries on daughter plants growth and development during phase of first cluster | T2 | 2026-12-25 | current |
| `W151` | [w151.md](w151.md) | Medium depths and fixation dates of Seolhyang strawberry runner plantlets in nursery field influence the seedling quality and early growth after transplanting | T2 | 2026-12-25 | current |
| `W152` | [w152.md](w152.md) | Effects of cutting condition on quality of nursery plant and fruit yield in Sulhyang strawberry | T2 | 2026-12-25 | current |
| `W153` | [w153.md](w153.md) | Effect of low temperature-darkness treatment on floral initiation and flowering response of Korean strawberry cultivars | T2 | 2026-12-25 | current |
| `W154` | [w154.md](w154.md) | Influence of the differences in altitude during raising seedlings on daughter plant characteristics and subsequent strawberry production | T2 | 2026-12-25 | current |
| `W155` | [w155.md](w155.md) | Flower bud differentiation and growth characteristics of strawberry through automatic control of temperature and day length | T2 | 2026-12-25 | current |
| `W156` | [w156.md](w156.md) | Effect of runner cutting time on growth and yield during nursery of strawberry, cultivars Maehyang and Seolhyang | T2 | 2026-12-25 | current |
| `W157` | [w157.md](w157.md) | Anthracnose of strawberry: etiological and ecological characteristics, and management | T2 | 2026-12-25 | current |
| `W158` | [w158.md](w158.md) | Recent advances in strawberry plug transplant technology | T2 | 2026-12-25 | current |
| `W159` | [w159.md](w159.md) | EPPO standard PM 4/11 (2), certification scheme for strawberry | T1 | 2026-12-25 | current |
| `W160` | [w160.md](w160.md) | Strawberry, the foremost fruit vegetable of winter: public interest, cropping types and use | T1 | 2026-12-25 | current |
| `W161` | [w161.md](w161.md) | Our fresh strawberry: the webzine Green Magazine of the Rural Development Administration, 2020-02 | T1 | 2026-12-25 | current |
| `W162` | [w162.md](w162.md) | Transplanting and early management of strawberry in forcing culture | T1 | 2026-12-25 | current |
| `W163` | [w163.md](w163.md) | Transplanting and field management of strawberry (farming video, scenario) | T1 | 2026-12-25 | current |
| `W164` | [w164.md](w164.md) | The growing environment decides the yield of greenhouse strawberry | T1 | 2026-12-25 | current |
| `W165` | [w165.md](w165.md) | Summer strawberry culture in the highlands (farming video, scenario) | T1 | 2026-12-25 | current |
| `W166` | [w166.md](w166.md) | Growth and yield as affected by controlled crowns of the new ever-bearing strawberry Goha in highlands | T2 | 2026-12-25 | current |
| `W167` | [w167.md](w167.md) | Deepest dormancy period in strawberry Reiko and time for starting insulation in semi-forcing with lighting in Daegu area | T2 | 2026-12-25 | current |
| `W168` | [w168.md](w168.md) | How to reduce salts in the soil of protected cultivation | T1 | 2026-12-25 | current |
| `W169` | [w169.md](w169.md) | Relationship between fertilizer application level and soil chemical properties for strawberry cultivation under greenhouse in Chungnam Province | T2 | 2026-12-25 | current |
| `W170` | [w170.md](w170.md) | Operating manual for raising farm income by commodity, vegetables: strawberry | T1 | 2026-12-25 | current |
| `W171` | [w171.md](w171.md) | Control of Fusarium wilt of the strawberry caused by Fusarium oxysporum f. sp. fragariae of solarization with compost and calcium cyanamide application | T2 | 2026-12-25 | current |
| `W172` | [w172.md](w172.md) | How to manage the environment of a plastic house in winter | T1 | 2026-12-25 | current |
| `W173` | [w173.md](w173.md) | Analysis of heat transfer characteristics in response to water flow rate and temperature in greenhouses with water curtain system | T2 | 2026-12-25 | current |
| `W174` | [w174.md](w174.md) | Effect of heating by infrared heating lamps on growth of strawberry and heating cost | T2 | 2026-12-25 | current |
| `W175` | [w175.md](w175.md) | Southern Regional Strawberry Plasticulture Production Guide, Second Edition | T2 | 2026-12-25 | current |
| `W176` | [w176.md](w176.md) | Bulletin 2067, Growing Strawberries | T2 | 2026-12-25 | current |
| `W177` | [w177.md](w177.md) | Low Tunnel Strawberry Production Guide | T2 | 2026-12-25 | current |
| `W178` | [w178.md](w178.md) | Non-fumigant alternatives for soil disinfestation (UC IPM Pest Management Guidelines: Strawberry) | T2 | 2026-12-25 | current |
| `W179` | [w179.md](w179.md) | Characteristics of new ever-bearing strawberry Jangha bred for high soluble solids contents | T2 | 2026-12-25 | current |
| `W180` | [w180.md](w180.md) | Strawberry hydroponic cultivation (scenario of an agricultural video) | T1 | 2026-12-25 | current |
| `W181` | [w181.md](w181.md) | Transplanting and early management of strawberry in forcing culture (leaflet 2024-8) | T1 | 2026-12-25 | current |
| `W182` | [w182.md](w182.md) | Effect of various composition of nutrient solution on growth and yield of strawberry 'Maehyang' in coir substrate hydroponics | T2 | 2026-12-25 | current |
| `W183` | [w183.md](w183.md) | Optimum nutrient concentration to improve growth and quality of strawberry cultivars 'Berrystar' and 'Jukhyang' in hydroponics | T2 | 2026-12-25 | current |
| `W184` | [w184.md](w184.md) | Effect of nutrient solution strength on pH of drainage solution and root activity of strawberry 'Sulhyang' in hydroponics | T2 | 2026-12-25 | current |
| `W185` | [w185.md](w185.md) | Comparison of growth characteristics of strawberry according to integrated solar radiation control by growth stages | T2 | 2026-12-25 | current |
| `W186` | [w186.md](w186.md) | Growth and quality of strawberry 'Sulhyang' as affected by a complex nutrient solution supplying control system using integrated solar irradiance and substrate moisture contents in hydroponics | T2 | 2026-12-25 | current |
| `W187` | [w187.md](w187.md) | Controlled Environment Berry Production Information: pages Fertigation, Production Systems - Substrate Systems and Production Systems - Structures | T2 | 2026-12-25 | current |
| `W188` | [w188.md](w188.md) | Nutrient solutions and water quality for soilless cultures (brochure 191, revised version) | T2 | 2026-12-25 | current |
| `W189` | [w189.md](w189.md) | Nutrient dynamics and resource-use efficiency in greenhouse strawberries: effects of control variables in closed-loop hydroponics | T2 | 2026-12-25 | current |
| `W190` | [w190.md](w190.md) | Briefing: spreading recirculating hydroponics to conserve the environment and save resources | T1 | 2026-12-25 | current |
| `W191` | [w191.md](w191.md) | Analysis on the effect of the crown heating system and warm nutrient supply on energy usage in greenhouse, strawberry growth and production | T2 | 2026-12-25 | current |
| `W192` | [w192.md](w192.md) | Medium cooling by latent heat of evaporation for elevated-bench strawberry, contributing to flower induction in the hot season (technical manual, first edition) | T1 | 2026-12-25 | current |
| `W193` | [w193.md](w193.md) | Modeling of medium temperature drops of the elevated-bench hydroponics for strawberry cultivation during low temperature season | T2 | 2026-12-25 | current |
| `W194` | [w194.md](w194.md) | Effects of coir substrate application and substrate volume on the growth and yields of strawberry in a hydroponically cultured system | T2 | 2026-12-25 | current |
| `W195` | [w195.md](w195.md) | Size of the growing trough and plant spacing in elevated-bench culture of strawberry (research result of fiscal year 2002) | T2 | 2026-12-25 | current |
| `W196` | [w196.md](w196.md) | Press release: how to start a smart strawberry farm | T1 | 2026-12-25 | current |
| `W197` | [w197.md](w197.md) | Influence of bicarbonate concentrations in nutrient solution on the growth, occurrence of daughter plants and nutrient uptake in vegetative propagation of 'Seolhyang' strawberry | T2 | 2026-12-25 | current |
| `W198` | [w198.md](w198.md) | Analysis of groundwater purification requirements for water supply to protected horticulture | T2 | 2026-12-25 | current |
| `W199` | [w199.md](w199.md) | A study on the possibility of recycling coir organic substrates for using strawberry hydroponics media | T2 | 2026-12-25 | current |
| `W200` | [w200.md](w200.md) | Enforcement Rule of the Act on the promotion of environment-friendly agriculture and fisheries and the management of and support for organic foods, under the Ministry of Agriculture, Food and Rural Affairs | T1 | 2026-12-25 | current |
| `W201` | [w201.md](w201.md) | Detailed implementation guidelines for the certification of organic food and pesticide-free agricultural products | T1 | 2026-12-25 | current |
| `W202` | [w202.md](w202.md) | Act on the promotion of environment-friendly agriculture and fisheries and the management of and support for organic foods | T1 | 2026-12-25 | current |
| `W203` | [w203.md](w203.md) | Standard of good agricultural practices | T1 | 2026-12-25 | current |
| `W204` | [w204.md](w204.md) | Detailed implementation guidelines for the certification of good agricultural practices | T1 | 2026-12-25 | current |
| `W205` | [w205.md](w205.md) | Agricultural and Fishery Products Quality Control Act | T1 | 2026-12-25 | current |
| `W206` | [w206.md](w206.md) | Introduction of the positive list system for pesticides | T1 | 2026-12-25 | current |
| `W207` | [w207.md](w207.md) | Thorough pesticide management for safety: the positive list system | T1 | 2026-12-25 | current |
| `W208` | [w208.md](w208.md) | Enforcement Decree of the Pesticide Control Act | T1 | 2026-12-25 | current |
| `W209` | [w209.md](w209.md) | Pesticide information in one place: the pesticide safety information system | T1 | 2026-12-25 | current |
| `W210` | [w210.md](w210.md) | Safety standard for hazardous substances in agricultural and fishery products at the production stage | T1 | 2026-12-25 | current |
| `W211` | [w211.md](w211.md) | Press release: a guide to the safe use of pesticides opens the export of strawberries to Vietnam wider | T1 | 2026-12-25 | current |
| `W212` | [w212.md](w212.md) | Press release: the Rural Development Administration asks for the safe management of pesticides on export produce | T1 | 2026-12-25 | current |
| `W213` | [w213.md](w213.md) | Microbiological hazard analysis for strawberry farms at the harvest stage to establish a good agricultural practices model based on the principle of HACCP | T2 | 2026-12-25 | current |
| `W214` | [w214.md](w214.md) | Microbial contamination levels of strawberries at domestic farms of South Korea | T2 | 2026-12-25 | current |
| `W215` | [w215.md](w215.md) | 2022 Organic production and IPM guide for strawberries | T2 | 2026-12-25 | current |
| `W216` | [w216.md](w216.md) | Fruit and soil quality of organic and conventional strawberry agroecosystems | T2 | 2026-12-25 | current |
| `W217` | [w217.md](w217.md) | Characteristics of growth, yield and disease and pest occurrence among major strawberry cultivars for organic forcing and semi-forcing culture | T2 | 2026-12-25 | current |
| `W218` | [w218.md](w218.md) | National Organic Program, 7 CFR Part 205: organic production and handling requirements | T1 | 2026-12-25 | current |
| `W219` | [w219.md](w219.md) | Regulation (EU) 2018/848 on organic production and labelling of organic products | T1 | 2026-12-25 | current |
| `W220` | [w220.md](w220.md) | UC IPM Pest Management Guidelines: Strawberry (UC ANR Publication 3468) | T2 | 2026-12-25 | current |
| `W221` | [w221.md](w221.md) | Press release: control of two-spotted spider mite in strawberry by predatory mites confirmed | T1 | 2026-12-25 | current |
| `W222` | [w222.md](w222.md) | Press release: field evaluation of pest control with natural enemies in greenhouse strawberry | T1 | 2026-12-25 | current |
| `W223` | [w223.md](w223.md) | Susceptibility of Phytoseiulus persimilis and Neoseiulus californicus (Acari: Phytoseiidae) to commonly used insecticides approved for managing arthropod pests in Florida strawberries (ENY-996) | T2 | 2026-12-25 | current |
| `W224` | [w224.md](w224.md) | Susceptibility of the predatory mite Phytoseiulus persimilis (Acari: Phytoseiidae) to several insecticides | T2 | 2026-12-25 | current |
| `W225` | [w225.md](w225.md) | Suppression of powdery mildew and two-spotted spider mite by UV-B radiation and mulching type of strawberry cultivation in the greenhouse | T2 | 2026-12-25 | current |
| `W226` | [w226.md](w226.md) | Use of ultraviolet light to suppress powdery mildew in strawberry fruit production fields (abstract) | T2 | 2026-12-25 | current |
| `W227` | [w227.md](w227.md) | Researchers harness the sun's rays to fight strawberry disease | T1 | 2026-12-25 | current |
| `W228` | [w228.md](w228.md) | Biological control of Bradysia difformis using the predatory mite Hypoaspis aculeifer in hydroponically cultivated strawberry | T2 | 2026-12-25 | current |
| `W229` | [w229.md](w229.md) | Control effect of a natural enemy application model on smart farm strawberry using ecological engineering technique | T2 | 2026-12-25 | current |
| `W230` | [w230.md](w230.md) | Biological control of Tetranychus urticae Koch on strawberry using the Natural Enemy in First (NEF) method | T2 | 2026-12-25 | current |
| `W231` | [w231.md](w231.md) | Comparison of chemical and biological control efficiency of two-spotted spider mites in strawberry greenhouses | T2 | 2026-12-25 | current |
| `W232` | [w232.md](w232.md) | Biological control of two-spotted spider mite (Tetranychus urticae) by the predatory mite (Phytoseiulus persimilis) in sustainable strawberry fields (abstract) | T2 | 2026-12-25 | current |
| `W233` | [w233.md](w233.md) | Starting is half the work: preventing diseases and pests of strawberry in advance (Green Magazine, February 2020) | T1 | 2026-12-25 | current |
| `W234` | [w234.md](w234.md) | Preventive releases of phytoseiid and anthocorid predators provided with supplemental food successfully control Scirtothrips in strawberry | T2 | 2026-12-25 | current |
| `W235` | [w235.md](w235.md) | Information on the mode of action of pesticides (Pesticide Safety Information System) | T1 | 2026-12-25 | current |
| `W236` | [w236.md](w236.md) | Press release: strawberry farms are asked to check the vitality of honeybee colonies for pollination | T1 | 2026-12-25 | current |
| `W237` | [w237.md](w237.md) | Farming-use technology: setting the safe release standard of honeybees for pesticides used on strawberry | T1 | 2026-12-25 | current |
| `W238` | [w238.md](w238.md) | Pest biodiversity and their characteristic damage caused to greenhouse strawberries in Jeju | T2 | 2026-12-25 | current |
| `W239` | [w239.md](w239.md) | Research result: selection of an insect net material effective in reducing the entry of thrips into strawberry greenhouses | T2 | 2026-12-25 | current |
| `W240` | [w240.md](w240.md) | Postharvest management of strawberries: how to judge the harvest time, pick and sort on the farm | T1 | 2026-12-25 | current |
| `W241` | [w241.md](w241.md) | Standard of agricultural products (notice No. 2025-6 of the National Agricultural Products Quality Management Service): strawberry, standard number 2071 | T1 | 2026-12-25 | current |
| `W242` | [w242.md](w242.md) | Strawberry, in: The commercial storage of fruits, vegetables, and florist and nursery stocks (Agriculture Handbook Number 66) | T1 | 2026-12-25 | current |
| `W243` | [w243.md](w243.md) | United States standards for grades of strawberries | T1 | 2026-12-25 | current |
| `W244` | [w244.md](w244.md) | UNECE standard FFV-35 concerning the marketing and commercial quality control of strawberries, 2017 edition | T1 | 2026-12-25 | current |
| `W245` | [w245.md](w245.md) | Changes in marketability of strawberry Maehyang for export as affected by harvest time of the day and temperature of precooling and storage | T2 | 2026-12-25 | current |
| `W246` | [w246.md](w246.md) | Effect of precooling and storage temperatures on the post-harvest management of the fruits in Maehyang and Soogyeong strawberries for export | T2 | 2026-12-25 | current |
| `W247` | [w247.md](w247.md) | Effect of different days of postharvest treatment and CO2 concentrations on the quality of Seolhyang strawberry during storage | T2 | 2026-12-25 | current |
| `W248` | [w248.md](w248.md) | Changes in marketability of strawberry Maehyang for export as affected by concentration of gaseous chlorine dioxide treatment | T2 | 2026-12-25 | current |
| `W249` | [w249.md](w249.md) | Current postharvest management and packaging technology of strawberries in Korea | T2 | 2026-12-25 | current |
| `W250` | [w250.md](w250.md) | Precooling strawberries (Circular 942) | T2 | 2026-12-25 | current |
| `W251` | [w251.md](w251.md) | Effect of various fruit-loads on yield, fruit quality and growth of Seolhyang strawberry | T2 | 2026-12-25 | current |
| `W252` | [w252.md](w252.md) | The Korean strawberry: history, culture systems and cultivars (webzine of the Rural Development Administration, February 2020) | T1 | 2026-12-25 | current |
| `W253` | [w253.md](w253.md) | Farm income information of Nongsaro: management results of greenhouse strawberry, soil culture and hydroponic culture | T1 | 2026-12-25 | current |
| `W254` | [w254.md](w254.md) | Characteristics of everbearing strawberry cultivars and the effect of precooling treatment to maintain quality of Charlotte cultivar grown on highland in summer season | T2 | 2026-12-25 | current |
| `W255` | [w255.md](w255.md) | Effects of shipping temperature and precooling treatment of everbearing strawberry cultivars Goha and Flamenco grown on highland through export simulation | T2 | 2026-12-25 | current |
| `W260` | [w260.md](w260.md) | Agricultural Outlook 2025, chapter 7: supply, demand and outlook of fruit vegetables | T1 | 2026-12-25 | current |
| `W261` | [w261.md](w261.md) | Survey of the distribution of agricultural products 2025: strawberry | T1 | 2026-12-25 | current |
| `W262` | [w262.md](w262.md) | Press release: the distribution cost rate of agricultural products in 2025 was 47.8 percent, down 1.4 percentage points from the year before | T1 | 2026-12-25 | current |
| `W263` | [w263.md](w263.md) | Press release: Strawberry Export Continues Amidst COVID-19 Crisis | T1 | 2026-12-25 | current |
| `W264` | [w264.md](w264.md) | Press release: dedicated strawberry cargo flights extended from Singapore to Hong Kong | T1 | 2026-12-25 | current |
| `W265` | [w265.md](w265.md) | Press release: freshness-keeping technology supports the strawberry export of Korea | T1 | 2026-12-25 | current |
| `W266` | [w266.md](w266.md) | Press release: strawberries harvested at 80 percent ripeness exported by ship in a controlled atmosphere container | T1 | 2026-12-25 | current |
| `W267` | [w267.md](w267.md) | Press release: a controlled atmosphere container opens the export of fresh produce by ship | T1 | 2026-12-25 | current |
| `W268` | [w268.md](w268.md) | Press release: a program for the quality management of controlled atmosphere export of fresh produce | T1 | 2026-12-25 | current |
| `W269` | [w269.md](w269.md) | Webzine interview: a researcher of postharvest technology on the freshness of export produce | T1 | 2026-12-25 | current |
| `W270` | [w270.md](w270.md) | Press release: strawberry exports by May 2021 and the measures for premium export | T1 | 2026-12-25 | current |
| `W271` | [w271.md](w271.md) | Press release: dedicated cargo flights carried the strawberry exports to Hong Kong and Singapore | T1 | 2026-12-25 | current |
| `W272` | [w272.md](w272.md) | Press release: Korean-developed New Varieties of Agricultural Produce Boost Export Market Diversification | T1 | 2026-12-25 | current |
| `W273` | [w273.md](w273.md) | Press release: pesticide safety management of agricultural products for export | T1 | 2026-12-25 | current |
| `W274` | [w274.md](w274.md) | Export quarantine procedure for fresh strawberry fruit of Korea to Australia (APQA Notice 2024-25) | T1 | 2026-12-25 | current |
| `W275` | [w275.md](w275.md) | Export quarantine procedure for fresh strawberry fruit of Korea to Canada (APQA Notice 2025-8) | T1 | 2026-12-25 | current |
| `W276` | [w276.md](w276.md) | Export quarantine procedure for fresh strawberry fruit of Korea to the Philippines (APQA Notice 2024-18) | T1 | 2026-12-25 | current |
| `W277` | [w277.md](w277.md) | Export quarantine procedure for fresh strawberry fruit of Korea to Brazil (APQA Notice 2025-18) | T1 | 2026-12-25 | current |
| `W278` | [w278.md](w278.md) | Easy-to-find practical law: the duty to label the origin of agricultural products | T1 | 2026-12-25 | current |
| `W279` | [w279.md](w279.md) | Press release: a safety statement becomes mandatory on the packages of standard-specification mushrooms, fruits and vegetables | T1 | 2026-12-25 | current |
| `W280` | [w280.md](w280.md) | Agricultural Outlook 2026, chapter 7: Trends and outlook of supply and demand of fruit vegetables | T2 | 2026-12-25 | current |
| `W281` | [w281.md](w281.md) | Agricultural Outlook 2025, chapter 7: Trends and outlook of supply and demand of fruit vegetables | T2 | 2026-12-25 | current |
| `W282` | [w282.md](w282.md) | Agricultural Outlook 2024, chapter 15: Trends and outlook of supply and demand of fruit vegetables | T2 | 2026-12-25 | current |
| `W283` | [w283.md](w283.md) | Agricultural Outlook 2023, chapter 15: Trends and outlook of supply and demand of fruit vegetables | T2 | 2026-12-25 | current |
| `W284` | [w284.md](w284.md) | Agricultural Outlook 2022, chapter 15: Trends and outlook of supply and demand of fruit vegetables | T2 | 2026-12-25 | current |
| `W285` | [w285.md](w285.md) | Agricultural products income data book of 2025 (national) | T1 | 2026-12-25 | current |
| `W286` | [w286.md](w286.md) | Status of protected vegetable greenhouses and production of vegetables, 2023 | T1 | 2026-12-25 | current |
| `W287` | [w287.md](w287.md) | KAMIS agricultural products distribution information: outline of the price survey and surveyed items | T1 | 2026-12-25 | current |
| `W288` | [w288.md](w288.md) | FAOSTAT, Crops and livestock products: production data, bulk download of all data | T1 | 2026-12-25 | current |
| `W289` | [w289.md](w289.md) | The localization of strawberry cultivars in numbers | T1 | 2026-12-25 | current |
| `W290` | [w290.md](w290.md) | A choice for consumers, competitiveness for farmers: the localization of strawberry cultivars | T1 | 2026-12-25 | current |
| `W291` | [w291.md](w291.md) | Fresh Korean strawberry: the sweet and sour charm that captivates Korea | T1 | 2026-12-25 | current |
| `W292` | [w292.md](w292.md) | Explanatory press material: strawberry price at the level of the year before, production to rise in the medium term | T1 | 2026-12-25 | current |
| `W293` | [w293.md](w293.md) | Achievements and policy tasks of future agriculture response as a new growth industry (R 2024-02) | T2 | 2026-12-25 | current |
| `W294` | [w294.md](w294.md) | Statistical analysis of production efficiency on the strawberry farms using smart farming | T2 | 2026-12-25 | current |
| `W295` | [w295.md](w295.md) | Study on the development strategy of a regionally fostered crop: the strawberry of Namyangju | T2 | 2026-12-25 | current |
| `W296` | [w296.md](w296.md) | Management of strawberry transplants against diseases and pests of summer | T1 | 2026-12-25 | current |
| `W297` | [w297.md](w297.md) | Pick your own (U-pick) | T2 | 2026-12-25 | current |
| `W298` | [w298.md](w298.md) | Why the strawberry of winter tastes best | T1 | 2026-12-25 | current |
| `W299` | [w299.md](w299.md) | Fields of interest and trend of opinion on strawberry | T1 | 2026-12-25 | current |
| `W300` | [w300.md](w300.md) | UC IPM Pest Management Guidelines: Strawberry, chapters on diseases (UC ANR Publication 3468) | T2 | 2026-12-25 | current |
| `W301` | [w301.md](w301.md) | UC IPM Pest Management Guidelines: Strawberry, chapters on invertebrates (UC ANR Publication 3468) | T2 | 2026-12-25 | current |
| `W302` | [w302.md](w302.md) | Ohio State University Extension fact sheets on strawberry diseases (PLPATH-FRU-05, 09, 18, 32, 35, 36) | T2 | 2026-12-25 | current |
| `W303` | [w303.md](w303.md) | Development of control method for strawberry bacterial angular spot disease (Xanthomonas fragariae) | T2 | 2026-12-25 | current |
| `W304` | [w304.md](w304.md) | Angular leaf spot of strawberry caused by Xanthomonas fragariae (abstract) | T2 | 2026-12-25 | current |
| `W305` | [w305.md](w305.md) | Export quarantine procedure for fresh strawberry fruit of Korea to Australia (APQA Notice 2024-25) | T1 | 2026-12-25 | current |
| `W306` | [w306.md](w306.md) | Export quarantine procedure for fresh strawberry fruit of Korea to the Philippines (APQA Notice 2024-18) | T1 | 2026-12-25 | current |
| `W307` | [w307.md](w307.md) | Export quarantine procedure for fresh strawberry fruit of Korea to Canada (APQA Notice 2025-8) | T1 | 2026-12-25 | current |
| `W308` | [w308.md](w308.md) | Export quarantine procedure for fresh strawberry fruit of Korea to Brazil (APQA Notice 2025-18) | T1 | 2026-12-25 | current |
| `W309` | [w309.md](w309.md) | Pestalotia leaf spot and fruit rot of strawberry (EDIS publication PP357) | T2 | 2026-12-25 | current |
| `W310` | [w310.md](w310.md) | The Strawberry Advisory System: a web-based decision support tool for timing fungicide applications in strawberry (EDIS publication AE450) | T2 | 2026-12-25 | current |
| `W311` | [w311.md](w311.md) | Grey mould of strawberry, a devastating disease caused by the ubiquitous necrotrophic fungal pathogen Botrytis cinerea | T2 | 2026-12-25 | current |
| `W312` | [w312.md](w312.md) | Influence of temperature and wetness duration on infection of strawberry flowers by Botrytis cinerea and disease incidence of fruit originating from infected flowers (abstract) | T2 | 2026-12-25 | current |
| `W313` | [w313.md](w313.md) | Use of leaf wetness and temperature to time fungicide applications to control Botrytis fruit rot of strawberry in Florida (abstract) | T2 | 2026-12-25 | current |
| `W314` | [w314.md](w314.md) | Powdery mildew of strawberry (EDIS publication PP-208, PP129) | T2 | 2026-12-25 | current |
| `W315` | [w315.md](w315.md) | Effects of temperature and water vapor pressure on conidial germination and lesion expansion of Sphaerotheca macularis f. sp. fragariae (abstract) | T2 | 2026-12-25 | current |
| `W316` | [w316.md](w316.md) | Molecular insights and diagnostic advances in strawberry-infecting viruses | T2 | 2026-12-25 | current |
| `W317` | [w317.md](w317.md) | Fusarium wilt of strawberry: etiological and ecological characteristics, and management | T2 | 2026-12-25 | current |
| `W318` | [w318.md](w318.md) | Detection and distribution of Fusarium oxysporum f. sp. fragariae race 2 in California (abstract) | T2 | 2026-12-25 | current |
| `W319` | [w319.md](w319.md) | Sap beetles in strawberries | T2 | 2026-12-25 | current |
| `W320` | [w320.md](w320.md) | Controlled Environment Berry Production Information: page Environment | T2 | 2026-12-25 | current |
| `W321` | [w321.md](w321.md) | Controlled Environment Berry Production Information: page Photosynthetic Lighting | T2 | 2026-12-25 | current |
| `W322` | [w322.md](w322.md) | Controlled Environment Berry Production Information: page Photoperiodic Lighting | T2 | 2026-12-25 | current |
| `W323` | [w323.md](w323.md) | Transplanting and early management of strawberry in forcing culture | T1 | 2026-12-25 | current |
| `W324` | [w324.md](w324.md) | The growth environment decides the yield of high-income protected strawberry | T1 | 2026-12-25 | current |
| `W325` | [w325.md](w325.md) | Efficient cooling management of the greenhouse in the hot summer | T1 | 2026-12-25 | current |
| `W326` | [w326.md](w326.md) | Cooling technologies of agricultural facilities against damage by high temperature | T1 | 2026-12-25 | current |
| `W327` | [w327.md](w327.md) | Measures against the decrease of sunshine in protected cultivation | T1 | 2026-12-25 | current |
| `W328` | [w328.md](w328.md) | Comparative analysis of the cultivation environment changes, the emerging budding, flowering and yields in high bed strawberry due to the application of crown heating system | T2 | 2026-12-25 | current |
| `W329` | [w329.md](w329.md) | Energy saving effect for high bed strawberry using a crown heating system | T2 | 2026-12-25 | current |
| `W330` | [w330.md](w330.md) | Spot cooling system development for ever-bearing strawberry by using low density polyethylene pipe | T2 | 2026-12-25 | current |
| `W331` | [w331.md](w331.md) | Development of techniques for stable production of strawberry in the off-season (test research report of 2021) | T2 | 2026-12-25 | current |
| `W332` | [w332.md](w332.md) | Effects of carbon dioxide application on the plant growth and productivity of strawberry in greenhouse | T2 | 2026-12-25 | current |
| `W333` | [w333.md](w333.md) | Effect of external light environment and growing degree days on strawberry production | T2 | 2026-12-25 | current |
| `W334` | [w334.md](w334.md) | Effects of daylength extension by red light in strawberry cultivation | T2 | 2026-12-25 | current |
| `W335` | [w335.md](w335.md) | Effect of supplemental lighting from different light sources on growth and yield of strawberry | T2 | 2026-12-25 | current |
| `W336` | [w336.md](w336.md) | Effect of photoperiod of supplemental lighting with light-emitting diodes on growth and yield of strawberry | T2 | 2026-12-25 | current |
| `W337` | [w337.md](w337.md) | Effects of humidification based on vapor pressure deficit (VPD) on plant growth, fruit yield, and fruit quality traits in June-bearing strawberry | T2 | 2026-12-25 | current |
| `W338` | [w338.md](w338.md) | Relationship between vapor pressure deficit condition and water-stress status in strawberry | T2 | 2026-12-25 | current |
| `W339` | [w339.md](w339.md) | Photosynthetic validation of decision tree-based water stress thresholds in strawberry under varying vapor pressure deficit and CO2 conditions | T2 | 2026-12-25 | current |
| `W340` | [w340.md](w340.md) | Effect of MS medium strength on the sprouting rate and growth characteristics in meristem culture of strawberry Seolhyang | T2 | 2026-12-25 | current |
| `W341` | [w341.md](w341.md) | Comparison of in vitro propagation and occurrence of morphological and genetic variation in strawberry tissue culture with various plant hormone treatments | T2 | 2026-12-25 | current |
| `W342` | [w342.md](w342.md) | Occurrence and identification of genetic variation and variation continuity in strawberry tissue culture caused by benzyladenine treatment | T2 | 2026-12-25 | current |
| `W343` | [w343.md](w343.md) | Growth inhibition of in vitro plantlets and improvement of survival rate of acclimated plants of strawberry by polyethylene glycol during bioreactor culture | T2 | 2026-12-25 | current |
| `W344` | [w344.md](w344.md) | Optimization of flurprimidol concentration for improvement of acclimatization rate and in vitro growth inhibition in bioreactor culture of strawberry plantlets | T2 | 2026-12-25 | current |
| `W345` | [w345.md](w345.md) | Efficient cryopreservation of in vitro grown shoot tips of strawberry germplasm using droplet-vitrification | T2 | 2026-12-25 | current |
| `W346` | [w346.md](w346.md) | Strawberry program of Foundation Plant Services: production of meristem plants | T2 | 2026-12-25 | current |
| `W347` | [w347.md](w347.md) | FPS strawberry ordering information, effective 2025-04-01 | T2 | 2026-12-25 | current |
| `W348` | [w348.md](w348.md) | The UF/IFAS Strawberry Clean Plant Program | T2 | 2026-12-25 | current |
| `W349` | [w349.md](w349.md) | An optimized protocol for micropropagation and acclimatization of strawberry variety Aroma | T2 | 2026-12-25 | current |
| `W350` | [w350.md](w350.md) | Temporary immersion bioreactors: efficient technique for the propagation of the Pircinque strawberry | T2 | 2026-12-25 | current |
| `W351` | [w351.md](w351.md) | Influence of chemotherapy on development and production of virus free in vitro strawberry plants | T2 | 2026-12-25 | current |
| `W352` | [w352.md](w352.md) | Occurrence of strawberry viruses in Fragaria germplasm and evaluation of cryotherapy as an eradication method for strawberry viruses | T2 | 2026-12-25 | current |
| `W353` | [w353.md](w353.md) | Heat treatment and meristem culture for the production of virus-free strawberry plants | T2 | 2026-12-25 | current |
| `W354` | [w354.md](w354.md) | Mass propagation of strawberry by shoot tip culture | T2 | 2026-12-25 | current |
| `W355` | [w355.md](w355.md) | Cold storage of strawberry shoot apex and cultured plant in vitro | T2 | 2026-12-25 | current |
| `W356` | [w356.md](w356.md) | Nursery propagation systems for high-quality strawberry production: micropropagated and in vivo mother plants in soilless culture | T2 | 2026-12-25 | current |
| `W357` | [w357.md](w357.md) | Micropropagated strawberries on the field | T2 | 2026-12-25 | current |
| `W358` | [w358.md](w358.md) | Yield of fruit from meristem propagated strawberry plants | T2 | 2026-12-25 | current |
| `W359` | [w359.md](w359.md) | Influence of in vitro propagation on the economically important traits of strawberry cv. Marmolada | T2 | 2026-12-25 | current |
| `W360` | [w360.md](w360.md) | Seed Industry Act of Korea | T1 | 2026-12-25 | current |
| `W361` | [w361.md](w361.md) | Enforcement Decree of the Seed Industry Act of Korea | T1 | 2026-12-25 | current |
| `W362` | [w362.md](w362.md) | Enforcement Rule of the Seed Industry Act of Korea, with the criteria of the disease-free certification | T1 | 2026-12-25 | current |
| `W363` | [w363.md](w363.md) | Requirements for field quarantine in the exporting country for plants exempt from post-entry isolation (Notice 2025-20) | T1 | 2026-12-25 | current |
| `W364` | [w364.md](w364.md) | Incidence of aphid-transmitted strawberry viruses in Korea and phylogenetic analysis of Korean isolates of Strawberry mottle virus | T2 | 2026-12-25 | current |
| `W365` | [w365.md](w365.md) | Strawberry virus diseases occurring in Korea, 2007-2008 | T2 | 2026-12-25 | current |
| `W366` | [w366.md](w366.md) | Optimal RNA extraction methods and development of synthetic clones for seven strawberry viruses | T2 | 2026-12-25 | current |
| `W367` | [w367.md](w367.md) | Briefing: new technology for the mass production of disease-free strawberry plants | T1 | 2026-12-25 | current |
| `W368` | [w368.md](w368.md) | Press release: Jeju produces its own strawberry foundation plants | T2 | 2026-12-25 | current |
| `W369` | [w369.md](w369.md) | Press release: training is required to start a seedling business (2026) | T1 | 2026-12-25 | current |
| `W370` | [w370.md](w370.md) | Significance and detection of latent infection of Colletotrichum gloeosporioides on strawberry | T2 | 2026-12-25 | current |
| `W371` | [w371.md](w371.md) | Infection of daughter plants by Fusarium oxysporum f. sp. fragariae through runner propagation of strawberry | T2 | 2026-12-25 | current |
| `W372` | [w372.md](w372.md) | Characterization and recent advances in detection of strawberry viruses | T2 | 2026-12-25 | current |
| `W373` | [w373.md](w373.md) | Studies on stable production by the use of virus-free strawberry plants, part 3: time of renewal of the mother plants | T2 | 2026-12-25 | current |
| `W374` | [w374.md](w374.md) | Test program against anthracnose for the production of healthy strawberry plants | T2 | 2026-12-25 | current |
| `W375` | [w375.md](w375.md) | Guideline for the management of diseases and pests in self-contained runner production with an isolated facility and converted paddy fields | T2 | 2026-12-25 | current |
| `W376` | [w376.md](w376.md) | Outline of the supply of superior horticultural planting material in Aichi | T2 | 2026-12-25 | current |
| `W377` | [w377.md](w377.md) | Certification scheme fruit plants: explanatory guide to strawberries (Fragaria) | T1 | 2026-12-25 | current |
| `W378` | [w378.md](w378.md) | Commission Implementing Directive 2014/98/EU on fruit plant propagating material | T1 | 2026-12-25 | current |
| `W379` | [w379.md](w379.md) | Regulations for California certified strawberry plants (3 CCR 3049 to 3049.5) | T1 | 2026-12-25 | current |
| `W380` | [w380.md](w380.md) | Recent progress of strawberry year-round production technology in Japan | T2 | 2026-12-25 | current |
| `W381` | [w381.md](w381.md) | Propagation and floral induction of transplant for forcing long-term production of seasonal flowering strawberries in Japan | T2 | 2026-12-25 | current |
| `W382` | [w382.md](w382.md) | Manual for the introduction of large-scale strawberry production technology (Hokkaido base of next-generation greenhouse horticulture) | T1 | 2026-12-25 | current |
| `W383` | [w383.md](w383.md) | Super-forcing cropping type that raises the yield before the turn of the year in the cultivar Kirapika | T2 | 2026-12-25 | current |
| `W384` | [w384.md](w384.md) | Effect of day and night temperature on floral induction in night cooling with a short day | T2 | 2026-12-25 | current |
| `W385` | [w385.md](w385.md) | Intermittent cold storage to promote flower bud differentiation of strawberry: theory and practice | T1 | 2026-12-25 | current |
| `W386` | [w386.md](w386.md) | Intermittent night cooling that promotes flower bud differentiation of the first cluster | T2 | 2026-12-25 | current |
| `W387` | [w387.md](w387.md) | Low-temperature nursery treatments to promote flower bud differentiation of the cultivar Toyonoka | T2 | 2026-12-25 | current |
| `W388` | [w388.md](w388.md) | Cultivars and cropping types of vegetables in Fukuoka Prefecture | T2 | 2026-12-25 | current |
| `W389` | [w389.md](w389.md) | Continuous emergence of flower clusters by night cooling with a short day and top-dressing in the nursery | T2 | 2026-12-25 | current |
| `W390` | [w390.md](w390.md) | Suitable planting time of the cultivar Kanakomachi in soil culture | T2 | 2026-12-25 | current |
| `W391` | [w391.md](w391.md) | Hours of chilling and use of lighting in semi-forcing culture of the cultivar Sachinoka | T2 | 2026-12-25 | current |
| `W392` | [w392.md](w392.md) | History of strawberry production and research in Tochigi | T2 | 2026-12-25 | current |
| `W393` | [w393.md](w393.md) | Time of cold storage in semi-forcing culture with cold-stored plants | T2 | 2026-12-25 | current |
| `W394` | [w394.md](w394.md) | Covering date of tunnel strawberry (ecological studies on early ripening of semi-forced strawberry, part 1) | T2 | 2026-12-25 | current |
| `W395` | [w395.md](w395.md) | Effect of the planting time by zone and of the mulch on open-field summer and autumn strawberry from long cold-stored plants | T2 | 2026-12-25 | current |
| `W396` | [w396.md](w396.md) | Methods of chilling in low-temperature-cut culture of strawberry | T2 | 2026-12-25 | current |
| `W397` | [w397.md](w397.md) | Production of strawberries in summer and autumn under the cool climate of the Tohoku region | T1 | 2026-12-25 | current |
| `W398` | [w398.md](w398.md) | Technique of summer and autumn harvest with the everbearing cultivar Natsuotome | T2 | 2026-12-25 | current |
| `W399` | [w399.md](w399.md) | Effect and conditions of the introduction of everbearing cultivars in a district of summer and autumn strawberry | T2 | 2026-12-25 | current |
| `W400` | [w400.md](w400.md) | Development of next-generation, very high-yielding and high-income production technology for strawberry | T2 | 2026-12-25 | current |
| `W401` | [w401.md](w401.md) | Cultivation technique of the strawberry Tochiotome, New Technology Series No. 3 | T2 | 2026-12-25 | current |
| `W402` | [w402.md](w402.md) | Keeping one adventitious bud is effective in Tochiaika, station news No. 437 | T2 | 2026-12-25 | current |
| `W403` | [w403.md](w403.md) | Characteristics and cultivation technique of Benihoppe, revised edition | T2 | 2026-12-25 | current |
| `W404` | [w404.md](w404.md) | Manual of supply expansion with the Shizuoka strawberry Kirapika, volume on the extension of the season | T2 | 2026-12-25 | current |
| `W405` | [w405.md](w405.md) | Planting before flower bud differentiation on continuous ridges in soil culture of Kirapika, New Agricultural Technology No. 642 | T2 | 2026-12-25 | current |
| `W406` | [w406.md](w406.md) | Shading of early Amaou in houses covered with film all year | T2 | 2026-12-25 | current |
| `W407` | [w407.md](w407.md) | Soil properties and base nitrogen in the continuous use of ridges with Amaou | T2 | 2026-12-25 | current |
| `W408` | [w408.md](w408.md) | Labour for flower thinning falls by 70% in large-scale culture of Yubeni by removing clusters with fruit of 5 g or less at a distance of 27 cm | T2 | 2026-12-25 | current |
| `W409` | [w409.md](w409.md) | Date of the start of lighting and growth of the strawberry Yumenoka | T2 | 2026-12-25 | current |
| `W410` | [w410.md](w410.md) | Case analysis of elevated culture and ground-bed culture of strawberry | T2 | 2026-12-25 | current |
| `W411` | [w411.md](w411.md) | Guideline of environmental control for strawberry | T2 | 2026-12-25 | current |
| `W412` | [w412.md](w412.md) | System of cultivation techniques for the seed-propagated strawberry Yotsuboshi | T2 | 2026-12-25 | current |
| `W413` | [w413.md](w413.md) | Development of the low-cost Nagasaki elevated bench system | T2 | 2026-12-25 | current |
| `W414` | [w414.md](w414.md) | Direct planting of cell plants of seed-propagated strawberry cultivars, Technology for Extension No. 99 | T2 | 2026-12-25 | current |
| `W415` | [w415.md](w415.md) | Local application of carbon dioxide raises the yield of strawberry and cuts the fuel for it | T2 | 2026-12-25 | current |
| `W416` | [w416.md](w416.md) | Manual of strawberry business with an income of 15 million yen by low-cost local temperature control | T2 | 2026-12-25 | current |
| `W417` | [w417.md](w417.md) | Manual of the Ehime circulating elevated bench culture of strawberry | T2 | 2026-12-25 | current |
| `W418` | [w418.md](w418.md) | Practice manual of integrated pest management by crop: strawberry | T1 | 2026-12-25 | current |
| `W419` | [w419.md](w419.md) | Elucidation of the growth characteristics of ever-bearing strawberry under year-round cultivation | T2 | 2026-12-25 | current |
| `W420` | [w420.md](w420.md) | Vegetable culture, harvest and cultivated area per vegetable (CBS StatLine table 37738) | T1 | 2026-12-25 | current |
| `W421` | [w421.md](w421.md) | Agriculture, crops, animals, land use and labour at national level (CBS StatLine table 81302ned) | T1 | 2026-12-25 | current |
| `W422` | [w422.md](w422.md) | The ETFE greenhouse: an unlit through-crop of strawberry in Bleiswijk, 2021 to 2022 (report WPR-1291) | T2 | 2026-12-25 | current |
| `W423` | [w423.md](w423.md) | Energy use of low-chill strawberry: a fresh spring and summer crop in Bleiswijk, 2022 to 2023 (report WPR-1428) | T2 | 2026-12-25 | current |
| `W424` | [w424.md](w424.md) | Resilient cropping system for strawberry 2024: final report of the results 2020 to 2024 (report WPR-1358) | T2 | 2026-12-25 | current |
| `W425` | [w425.md](w425.md) | Fossil-free year-round strawberry: day extension with red light and plant temperature (Plant Lighting, project 23001) | T2 | 2026-12-25 | current |
| `W426` | [w426.md](w426.md) | Exchange of knowledge on lit strawberry culture, 2006 to 2007 (LUCEL) | T3 | 2026-12-25 | current |
| `W427` | [w427.md](w427.md) | Belgian strawberries available nearly all year (Research Centre Hoogstraten) | T3 | 2026-12-25 | current |
| `W428` | [w428.md](w428.md) | Literature study on the molecular knowledge of the balance between vegetative and generative growth of strawberry plants (report 1303) | T2 | 2026-12-25 | current |
| `W429` | [w429.md](w429.md) | Organic strawberries: a challenge for the organic grower (BioKennisbericht) | T2 | 2026-12-25 | current |
| `W430` | [w430.md](w430.md) | Strawberry on ridges compared with culture on the flat field (PPO, project 3250154800) | T2 | 2026-12-25 | current |
| `W431` | [w431.md](w431.md) | Chilling unit model for greenhouse production of strawberry cv. Elsanta (Acta Horticulturae 708) | T2 | 2026-12-25 | current |
| `W432` | [w432.md](w432.md) | Innovative strawberry culture: year-round culture with everbearing cultivars under glass, 2006 (DLV Plant) | T3 | 2026-12-25 | current |
| `W433` | [w433.md](w433.md) | Effects of planting distance and peat volume on strawberry production in bag and bucket culture (Acta Horticulturae 348) | T2 | 2026-12-25 | current |
| `W434` | [w434.md](w434.md) | The use of cold stored plant material in Central Europe (Acta Horticulturae 567) | T2 | 2026-12-25 | current |
| `W435` | [w435.md](w435.md) | Longer harvest season with low input of energy and carbon dioxide: unlit cultivation of low-chill strawberry (report WPR-1483) | T2 | 2026-12-25 | current |
| `W436` | [w436.md](w436.md) | Energy use of low-chill strawberries: cultivation in a greenhouse with a film roof (report WPR-1428) | T2 | 2026-12-25 | current |
| `W437` | [w437.md](w437.md) | Strawberry fossil-free all year: effects of day extension with red light and of temperature on dormancy and truss induction | T2 | 2026-12-25 | current |
| `W438` | [w438.md](w438.md) | Energy-saving cultivation of strawberry: through-crop (fact sheet) | T3 | 2026-12-25 | current |
| `W439` | [w439.md](w439.md) | Photosynthesis of strawberry under glass (report GTB-1411) | T2 | 2026-12-25 | current |
| `W440` | [w440.md](w440.md) | LED's pollinate: behavior of pollinators under LED light in greenhouse crops (report WPR-1289) | T2 | 2026-12-25 | current |
| `W441` | [w441.md](w441.md) | Preventing tipburn on strawberry cultivar 'Clery' (abstract) | T2 | 2026-12-25 | current |
| `W442` | [w442.md](w442.md) | Energy and disease control: controlling the (micro)climate against powdery mildew in strawberry (report WPR-1168) | T2 | 2026-12-25 | current |
| `W443` | [w443.md](w443.md) | Resilient cultivation system for strawberry 2024: final report of results 2020 to 2024 (report WPR-1358) | T2 | 2026-12-25 | current |
| `W444` | [w444.md](w444.md) | Econutri strawberry trial: cultivation with sodium (report WPR-1523) | T2 | 2026-12-25 | current |
| `W445` | [w445.md](w445.md) | Reuse of water in the cultivation of strawberry on benches (leaflet) | T2 | 2026-12-25 | current |
| `W446` | [w446.md](w446.md) | Decree on activities in the living environment (Besluit activiteiten leefomgeving), section 4.76, cultivation on substrate in a glasshouse | T1 | 2026-12-25 | current |
| `W447` | [w447.md](w447.md) | Task times for glasshouse vegetable growing (report 93-14) | T2 | 2026-12-25 | current |
| `W448` | [w448.md](w448.md) | The climate-proof and risk-proof greenhouse: the 'ETF-onE' house (report WPR-1291) | T2 | 2026-12-25 | current |
| `W449` | [w449.md](w449.md) | Measure, Control, Grow: bring the plant into the control loop (report WPR-1456) | T2 | 2026-12-25 | current |
| `W450` | [w450.md](w450.md) | Strawberry Fertility Management: Tools for Producing a Quality Strawberry Crop, with a press release on tissue testing | T2 | 2026-12-25 | current |
| `W451` | [w451.md](w451.md) | Strawberry plant nutrient sufficiency levels revised | T2 | 2026-12-25 | current |
| `W452` | [w452.md](w452.md) | Effect of boron deficiency on tip burn and malformed fruit incidence in strawberries | T2 | 2026-12-25 | current |
| `W453` | [w453.md](w453.md) | California Crop Fertilization Guidelines: Strawberry | T2 | 2026-12-25 | current |
| `W454` | [w454.md](w454.md) | Strawberry nutrient sufficiency ranges | T2 | 2026-12-25 | current |
| `W455` | [w455.md](w455.md) | Strawberry Diagnostic Key: nutrition entries | T2 | 2026-12-25 | current |
| `W456` | [w456.md](w456.md) | Deficiency disease of calcium and boron of strawberry Amaotome reproduced by water culture | T2 | 2026-12-25 | current |
| `W457` | [w457.md](w457.md) | Examination of the nutrient diagnosis method of Tochiotome | T2 | 2026-12-25 | current |
| `W458` | [w458.md](w458.md) | Characterization of Toxicity Symptom and Determination of Tissue Threshold Levels of Boron for Diagnostic Criteria in Domestically Bred Strawberries | T2 | 2026-12-25 | current |
| `W459` | [w459.md](w459.md) | Characterization of Toxicity Symptoms of Molybden and Determination of Tissue Threshold Levels for Diagnostic Criteria in Korean Bred Strawberries | T2 | 2026-12-25 | current |
| `W460` | [w460.md](w460.md) | Characterization of Copper Toxicity Symptoms and Determination of Tissue Critical Concentration for Diagnostic Criteria in Korean Bred Strawberries | T2 | 2026-12-25 | current |
| `W461` | [w461.md](w461.md) | Growth and Nutrient Uptake of Seolhyang Strawberry (Fragaria x ananassa Duch) Responded to Elevated Nitrogen Concentrations in Nutrient Solution | T2 | 2026-12-25 | current |
| `W462` | [w462.md](w462.md) | Visual Symptom and Tissue Nutrient Contents in Dry Matter and Petiole Sap for Diagnostic Criteria of Phosphorus Nutrition for Seolhyang Strawberry Cultivation | T2 | 2026-12-25 | current |
| `W463` | [w463.md](w463.md) | Influence of Fertilizer Type on Physiological Responses during Vegetative Growth in Seolhyang Strawberry | T2 | 2026-12-25 | current |
| `W464` | [w464.md](w464.md) | Effect of nitrogen types and the electrical conductivity of a nutrient solution on gray mold caused Botrytis cinerea on strawberry plants | T2 | 2026-12-25 | current |
| `W465` | [w465.md](w465.md) | Effects of NO3-N to NH4-N ratio in nutrient solution on growth, yield, fruit quality and cation absorption of strawberry Akihime | T2 | 2026-12-25 | current |
| `W466` | [w466.md](w466.md) | Case Study of N Deficiency Symptom of Strawberry in the Soil Applied with Sea Deposit Compost | T2 | 2026-12-25 | current |
| `W467` | [w467.md](w467.md) | Controlled Environment Berry Production Information: page Tipburn | T2 | 2026-12-25 | current |
| `W468` | [w468.md](w468.md) | Nitrogen Management in Organic Strawberries | T2 | 2026-12-25 | current |
| `W469` | [w469.md](w469.md) | Nutrient uptake of strawberry plants (cv. Elsanta) grown on substrate | T2 | 2026-12-25 | current |
| `W470` | [w470.md](w470.md) | A review of surface disorders in strawberry: insights and challenges | T2 | 2026-12-25 | current |
| `W471` | [w471.md](w471.md) | Frost/freeze protection in strawberry (SPES-841) | T2 | 2026-12-25 | current |
| `W472` | [w472.md](w472.md) | The dependence of calcium transport and leaf tipburn in strawberry on relative humidity and nutrient solution concentration (abstract) | T2 | 2026-12-25 | current |
| `W473` | [w473.md](w473.md) | Influence of lower leaf defoliation treatment on the growth, yield and quality of strawberries | T2 | 2026-12-25 | current |
| `W474` | [w474.md](w474.md) | Characterization of the strawberry dried calyx disorder in Florida and Spain (HS1134) | T2 | 2026-12-25 | current |
| `W475` | [w475.md](w475.md) | Factors of the poorly colored fruit of the strawberry 'Saga i9' in the severe cold season | T2 | 2026-12-25 | current |
| `W476` | [w476.md](w476.md) | Effect of soil and temperature on the occurrence of tip mottled fruit in the strawberry 'Tochigi i27' (Skyberry) | T2 | 2026-12-25 | current |
| `W477` | [w477.md](w477.md) | Studies on the occurrence of malformed strawberry fruit, part 1: the effect of high temperature | T2 | 2026-12-25 | current |
| `W478` | [w478.md](w478.md) | House culture of strawberry in a region of snow, low temperature and little sunshine, part 1: occurrence of malformed fruit | T2 | 2026-12-25 | current |
| `W479` | [w479.md](w479.md) | Effect of temperature on soluble solids content in strawberry in Queensland, Australia | T2 | 2026-12-25 | current |
| `W480` | [w480.md](w480.md) | Sugar concentration in strawberry is influenced by temperature during fruit development | T2 | 2026-12-25 | current |
| `W481` | [w481.md](w481.md) | Pollen quality and performance in strawberry plants exposed to high-temperature stress (abstract) | T2 | 2026-12-25 | current |
| `W482` | [w482.md](w482.md) | Countermeasures against high temperature in strawberry production (table by growth stage) | T1 | 2026-12-25 | current |
| `W483` | [w483.md](w483.md) | Abnormal development of flower bud and fruit in strawberry: factors affecting deformed or malfunctioning floral organs and fruit (abstract) | T2 | 2026-12-25 | current |
| `W484` | [w484.md](w484.md) | Fasciation in strawberry floral organs and possible implications for floral transition | T2 | 2026-12-25 | current |
| `W485` | [w485.md](w485.md) | Strawberry diagnostic key: disorders, herbicide injury, phytoplasma, black root rot and cyclamen mite | T2 | 2026-12-25 | current |
| `W486` | [w486.md](w486.md) | South Carolina field update of 2026-04-20: near-record heat brings sunscald in strawberries | T2 | 2026-12-25 | current |
| `W487` | [w487.md](w487.md) | Strawberry: other problems | T2 | 2026-12-25 | current |
| `W488` | [w488.md](w488.md) | Influence of abnormally high temperatures on growth, yield and physiological active substances of strawberry | T2 | 2026-12-25 | current |
| `W489` | [w489.md](w489.md) | Berry diagnostic tool: strawberry leaves and fruit | T2 | 2026-12-25 | current |
| `W490` | [w490.md](w490.md) | Agricultural drainage water management in arid and semi-arid areas, Annex 1: crop salt tolerance data (Irrigation and Drainage Paper 61) | T1 | 2026-12-25 | current |
| `W491` | [w491.md](w491.md) | Fruit yield and survival of five commercial strawberry cultivars under field cultivation and salinity stress (Scientia Horticulturae 243, 401-410) | T2 | 2026-12-25 | current |
| `W492` | [w492.md](w492.md) | Evaluation of salinity effects on strawberry production (slides of a trial in Ventura County, season 2017 to 2018) | T2 | 2026-12-25 | current |
| `W493` | [w493.md](w493.md) | Setting of fertilizer use prescription standards in support of the public direct payment (test report 2025) | T2 | 2026-12-25 | current |
| `W494` | [w494.md](w494.md) | Salinity in berries and its management during the drought (article of the farm advisors) | T2 | 2026-12-25 | current |
| `W495` | [w495.md](w495.md) | Regulation on the inspection of compliance with the fertilizer use standard, Notice 2025-31 | T1 | 2026-12-25 | current |
| `W496` | [w496.md](w496.md) | Characteristics of fertility on strawberry cultivated soil of plastic film house in Chungnam Province in Korea (Korean Journal of Soil Science and Fertilizer 43(2), 160-165) | T2 | 2026-12-25 | current |
| `W497` | [w497.md](w497.md) | Guide to the use of inorganic fertilizer 2022 | T3 | 2026-12-25 | current |
| `W498` | [w498.md](w498.md) | Fertilizer application standards for crops, chapter V: soil diagnosis standards | T2 | 2026-12-25 | current |
| `W499` | [w499.md](w499.md) | Strawberry fertility management (revised April 2024) | T2 | 2026-12-25 | current |
| `W500` | [w500.md](w500.md) | Strawberry nutrient management guide for Oregon and Washington (EM 9234) | T2 | 2026-12-25 | current |
| `W501` | [w501.md](w501.md) | Discussion on dilution factor for electrical conductivity measured by saturation-paste extract and 1:5 soil to water extract, and CEC of Korean soils (Korean Journal of Soil Science and Fertilizer 34(1), 71-75) | T2 | 2026-12-25 | current |
| `W502` | [w502.md](w502.md) | Water quality for agriculture, chapter 4: toxicity problems (Irrigation and Drainage Paper 29, revision 1) | T1 | 2026-12-25 | current |
| `W503` | [w503.md](w503.md) | Estimation of the electrical conductivity of the saturated paste from diluted soil extracts in soils of cut roses (Korean Journal of Soil Science and Fertilizer) | T2 | 2026-12-25 | current |
| `W504` | [w504.md](w504.md) | Matric potential-based irrigation management of field-grown strawberry: effects on yield and water use efficiency (Agricultural Water Management 161, 102-113) | T2 | 2026-12-25 | current |
| `W505` | [w505.md](w505.md) | Effect of root-zone temperature on the growth and fruit quality of hydroponically grown strawberry plants (Journal of Agricultural Science 8(5), 122) | T2 | 2026-12-25 | current |
| `W506` | [w506.md](w506.md) | Effect of root zone temperature on root and shoot growth of strawberry (Journal of Bio-Environment Control 17(1), 14-19) | T2 | 2026-12-25 | current |
| `W507` | [w507.md](w507.md) | Growth and fruit production of strawberry cultivars (Fragaria sp.) affected by waterlogging (Revista Colombiana de Ciencias Horticolas 1(1), 21-32) | T2 | 2026-12-25 | current |
| `W508` | [w508.md](w508.md) | Soil acidification: how to lower soil pH (AGF-507) | T2 | 2026-12-25 | current |
| `W509` | [w509.md](w509.md) | Testing container media (laboratory exercise) | T2 | 2026-12-25 | current |
| `W520` | [w520.md](w520.md) | Layered analysis of Korean national standards for plug-and-play interoperability in smart greenhouses | T2 | 2026-12-25 | current |
| `W521` | [w521.md](w521.md) | Strategies about the optimal measurement matrix of environment factors inside a plastic greenhouse | T2 | 2026-12-25 | current |
| `W522` | [w522.md](w522.md) | Effect of inaccurate measurements on energy consumption in greenhouse horticulture | T2 | 2026-12-25 | current |
| `W523` | [w523.md](w523.md) | Survey of the state of smart agriculture and analysis of its results, 2025 | T1 | 2026-12-25 | current |
| `W524` | [w524.md](w524.md) | Press release: a design that fits the crop comes first when a smart farm is introduced | T1 | 2026-12-25 | current |
| `W525` | [w525.md](w525.md) | Step controllers optimize greenhouse energy use | T2 | 2026-12-25 | current |
| `W526` | [w526.md](w526.md) | Auxiliary power units for greenhouse operations (AE63) | T2 | 2026-12-25 | current |
| `W527` | [w527.md](w527.md) | Calibration of humidity sensors for agriculture (FST-70) | T2 | 2026-12-25 | current |
| `W528` | [w528.md](w528.md) | Fan and pad greenhouse evaporative cooling systems (CIR1135) | T2 | 2026-12-25 | current |
| `W529` | [w529.md](w529.md) | What is a weather station and can it benefit ornamental growers? (Bulletin 1475) | T2 | 2026-12-25 | current |
| `W530` | [w530.md](w530.md) | The present and the future of the smart farm in Korea, with its three generations (web magazine of the administration, November 2023) | T1 | 2026-12-25 | current |
| `W531` | [w531.md](w531.md) | Greenhouse heating checklist (CIR791) | T2 | 2026-12-25 | current |
| `W532` | [w532.md](w532.md) | Sensor-controlled fertigation management for higher yield and quality in greenhouse hydroponic strawberries | T2 | 2026-12-25 | current |
| `W533` | [w533.md](w533.md) | The smart farm for the single-span house gives growers under cover room to breathe (web magazine of the administration, June 2020) | T1 | 2026-12-25 | current |
| `W534` | [w534.md](w534.md) | Development of the program of the master growers for the integrated environmental control system for strawberry and tomato | T2 | 2026-12-25 | current |
| `W535` | [w535.md](w535.md) | Guide to the introduction of smart farming, strawberry: field cases of higher productivity by environmental control | T2 | 2026-12-25 | current |
| `W536` | [w536.md](w536.md) | Combined environmental control of air temperature and carbon dioxide for a stable production of strawberry | T1 | 2026-12-25 | current |
| `W537` | [w537.md](w537.md) | Management of nutrients and water under environmental control of the strawberry Marihime | T2 | 2026-12-25 | current |
| `W538` | [w538.md](w538.md) | Check sheet of energy efficiency for covered cropping, Korean edition | T1 | 2026-12-25 | current |
| `W539` | [w539.md](w539.md) | Glasshouse humidity management: series of pages of the project GrowSave | T2 | 2026-12-25 | current |
| `W540` | [w540.md](w540.md) | Crop based climate regimes for energy saving in greenhouse cultivation (thesis) | T2 | 2026-12-25 | current |
| `W541` | [w541.md](w541.md) | Optimizing the opening and closing times of a multi-layered thermal curtain for a greenhouse with water heat storage | T2 | 2026-12-25 | current |
| `W542` | [w542.md](w542.md) | Comparison of a standard climatic regime and a 24-hour temperature integration regime in pot pelargonium culture (Acta Horticulturae 1099) | T2 | 2026-12-25 | current |
| `W543` | [w543.md](w543.md) | The effect of daytime, nighttime and mean diurnal temperatures on the growth of Morioka-16 strawberry fruit and plants | T2 | 2026-12-25 | current |
| `W544` | [w544.md](w544.md) | Wind dependent control of greenhouse temperature (Acta Horticulturae 174) | T2 | 2026-12-25 | current |
| `W545` | [w545.md](w545.md) | Variations of carbon dioxide concentration in a strawberry greenhouse using dry ice | T2 | 2026-12-25 | current |
| `W546` | [w546.md](w546.md) | Method for controlling greenhouse light (patent US 5,818,734) | T3 | 2026-12-25 | current |
| `W547` | [w547.md](w547.md) | An integrated environmental control system and supplemental lighting increase strawberry production in subtropical regions (Research Highlights 2023) | T1 | 2026-12-25 | current |
| `W548` | [w548.md](w548.md) | Step controllers optimize greenhouse energy use | T2 | 2026-12-25 | current |
| `W549` | [w549.md](w549.md) | Multivariable control of nighttime temperature and humidity in greenhouses combining heating and dehumidification | T2 | 2026-12-25 | current |
| `W550` | [w550.md](w550.md) | Temperature control of greenhouse using ventilation window adjustments by a fuzzy algorithm | T2 | 2026-12-25 | current |
| `W551` | [w551.md](w551.md) | Fuzzy control application to an irrigation system of hydroponic crops under greenhouse: case cultivation of strawberries (Fragaria vesca) | T2 | 2026-12-25 | current |
| `W552` | [w552.md](w552.md) | Model predictive control via output feedback neural network for improved multi-window greenhouse ventilation control | T2 | 2026-12-25 | current |
| `W553` | [w553.md](w553.md) | RL-guided MPC for autonomous greenhouse control | T2 | 2026-12-25 | current |
| `W554` | [w554.md](w554.md) | GreenLight-Gym: reinforcement learning benchmark environment for control of greenhouse production systems | T2 | 2026-12-25 | current |
| `W555` | [w555.md](w555.md) | GreenLight - An open source model for greenhouses with supplemental lighting: evaluation of heat requirements under LED and HPS lamps | T2 | 2026-12-25 | current |
| `W556` | [w556.md](w556.md) | Cherry tomato production in intelligent greenhouses - sensors and AI for control of climate, irrigation, crop yield, and quality | T2 | 2026-12-25 | current |
| `W557` | [w557.md](w557.md) | Simulation of strawberry yield using dry matter distribution based on the potential growth of the sink-source organs | T2 | 2026-12-25 | current |
| `W558` | [w558.md](w558.md) | Prediction of greenhouse strawberry production using machine learning algorithm | T2 | 2026-12-25 | current |
| `W559` | [w559.md](w559.md) | Probabilistic deep learning framework for greenhouse microclimate prediction with time-varying uncertainty and covariance analysis | T2 | 2026-12-25 | current |
| `W560` | [w560.md](w560.md) | Comparison of three evapotranspiration models for a greenhouse cooling strategy with natural ventilation and variable high pressure fogging | T2 | 2026-12-25 | current |
| `W561` | [w561.md](w561.md) | Environmental measurement system with sensor failure detection and abnormal output value correction functions for greenhouse horticulture | T2 | 2026-12-25 | current |
| `W562` | [w562.md](w562.md) | Colletotrichum crown rot (anthracnose crown rot) of strawberry (EDIS publication PP156) | T2 | 2026-12-25 | current |
| `W563` | [w563.md](w563.md) | Phytophthora crown rot of strawberry (EDIS publication PP350) | T2 | 2026-12-25 | current |
| `W564` | [w564.md](w564.md) | Charcoal rot of strawberry caused by Macrophomina phaseolina (EDIS publication PP161) | T2 | 2026-12-25 | current |
| `W565` | [w565.md](w565.md) | UC IPM Pest Management Guidelines: Strawberry, anthracnose, Phytophthora crown and root rot, red stele (UC ANR Publication 3468) | T2 | 2026-12-25 | current |
| `W566` | [w566.md](w566.md) | Black root rot of strawberry (NC State Extension publication) | T2 | 2026-12-25 | current |
| `W567` | [w567.md](w567.md) | Strawberry: non-chemical control of diseases, section of the pest control guideline of Aichi Prefecture | T2 | 2026-12-25 | current |
| `W568` | [w568.md](w568.md) | Plant protection news No. 9: thorough prevention of strawberry anthracnose and Fusarium wilt (Tochigi Prefecture) | T2 | 2026-12-25 | current |
| `W569` | [w569.md](w569.md) | Crown and root rot of strawberry caused by Neopestalotiopsis clavispora in Korea | T2 | 2026-12-25 | current |
| `W570` | [w570.md](w570.md) | Crown rot of strawberry caused by Phytophthora cactorum (abstract) | T2 | 2026-12-25 | current |
| `W571` | [w571.md](w571.md) | Morphological and molecular characteristics of fungal species associated with crown rot of strawberry in South Korea (abstract) | T2 | 2026-12-25 | current |
| `W572` | [w572.md](w572.md) | Biological control of strawberry bud rot caused by Rhizoctonia solani AG2-1 with antagonistic microorganism (abstract) | T2 | 2026-12-25 | current |
| `W573` | [w573.md](w573.md) | Root and crown diseases of strawberry in Wisconsin | T2 | 2026-12-25 | current |
| `W576` | [w576.md](w576.md) | Occurrence information on crop diseases and pests, issue 2 of 2015 | T1 | 2026-12-25 | current |
| `W577` | [w577.md](w577.md) | Gray mold of strawberry (Nongsaro disease information) | T1 | 2026-12-25 | current |
| `W578` | [w578.md](w578.md) | Powdery mildew of strawberry (Nongsaro disease information) | T1 | 2026-12-25 | current |
| `W579` | [w579.md](w579.md) | Leaf spot (snake eye) of strawberry, Mycosphaerella fragariae (Nongsaro disease information) | T1 | 2026-12-25 | current |
| `W580` | [w580.md](w580.md) | Double spot of strawberry (Nongsaro disease information) | T1 | 2026-12-25 | current |
| `W581` | [w581.md](w581.md) | Studies on the strawberry leaf blight caused by Dendrophoma obscurans (abstract) | T2 | 2026-12-25 | current |
| `W582` | [w582.md](w582.md) | Neopestalotiopsis leaf, fruit, and crown rot of strawberry | T2 | 2026-12-25 | current |
| `W583` | [w583.md](w583.md) | Strawberry (Fragaria spp.) - Slime Mold (Pacific Northwest Plant Disease Management Handbook) | T2 | 2026-12-25 | current |
| `W584` | [w584.md](w584.md) | Leaf Spot Diseases of Strawberry (PP359) | T2 | 2026-12-25 | current |
| `W585` | [w585.md](w585.md) | Preventing Botrytis in protected strawberry - to spray or not to spray? | T3 | 2026-12-25 | current |
| `W586` | [w586.md](w586.md) | How to use a disease risk prediction model to control strawberry powdery mildew | T3 | 2026-12-25 | current |
| `W587` | [w587.md](w587.md) | Leather rot of strawberry | T2 | 2026-12-25 | current |
| `W588` | [w588.md](w588.md) | Powdery mildew of strawberry | T2 | 2026-12-25 | current |
| `W589` | [w589.md](w589.md) | Gray mold crown rot of strawberry | T2 | 2026-12-25 | current |
| `W590` | [w590.md](w590.md) | Evaluation of acaricidal effect against two-spotted spider mite collected from strawberry in greenhouse | T2 | 2026-12-25 | current |
| `W591` | [w591.md](w591.md) | Biological traits of the lesser strawberry aphid (Chaetosiphon minus) in strawberry under plastic houses | T2 | 2026-12-25 | current |
| `W592` | [w592.md](w592.md) | Efficient occurrence monitoring by yellow sticky traps for major flying pests in strawberry greenhouses | T2 | 2026-12-25 | current |
| `W593` | [w593.md](w593.md) | Mass-rearing method of the fungus gnat, Bradysia difformis, in laboratory | T2 | 2026-12-25 | current |
| `W594` | [w594.md](w594.md) | Broad mite, Polyphagotarsonemus latus (Featured Creatures, EENY-183) | T2 | 2026-12-25 | current |
| `W595` | [w595.md](w595.md) | Cyclamen mite, Phytonemus pallidus (Featured Creatures, EENY-178) | T2 | 2026-12-25 | current |
| `W596` | [w596.md](w596.md) | Thrips in Florida strawberry crops (ENY-882) | T2 | 2026-12-25 | current |
| `W597` | [w597.md](w597.md) | Bulb mite (Rhizoglyphus robini) of garlic: control after winter (Agricultural Technology of the Month) | T1 | 2026-12-25 | current |
| `W598` | [w598.md](w598.md) | Life history and life table of Tetranychus urticae on eggplant at different temperatures (abstract) | T2 | 2026-12-25 | current |
| `W599` | [w599.md](w599.md) | Monitoring of insecticide resistance of the western flower thrips and a management system (research report 2025) | T2 | 2026-12-25 | current |
| `W600` | [w600.md](w600.md) | Tarsonemid mite on strawberry: identification, spread and monitoring | T2 | 2026-12-25 | current |
| `W601` | [w601.md](w601.md) | Control of tarsonemid mite on strawberry: biological | T2 | 2026-12-25 | current |
| `W602` | [w602.md](w602.md) | Aphids on strawberry: crop monitoring | T2 | 2026-12-25 | current |
| `W603` | [w603.md](w603.md) | Comparison of temperature-dependent development of Aphis gossypii under constant and fluctuating temperature | T2 | 2026-12-25 | current |
| `W604` | [w604.md](w604.md) | UC IPM Pest Management Guidelines: Strawberry, Nematodes (UC ANR Publication 3468) | T2 | 2026-12-25 | current |
| `W605` | [w605.md](w605.md) | Incidence of major plant-parasitic nematodes in main producing areas of strawberry in Korea (Research in Plant Disease 22(4): 249-256) | T2 | 2026-12-25 | current |
| `W606` | [w606.md](w606.md) | Incidence of plant-parasitic nematodes in strawberry nursery and nematode dispersal by daughter plant (Research in Plant Disease 23(2): 186-192) | T2 | 2026-12-25 | current |
| `W608` | [w608.md](w608.md) | Deroceras laeve (field slug), pest page of Nongsaro | T1 | 2026-12-25 | current |
| `W609` | [w609.md](w609.md) | Organic technology note 8: traps for the control of slugs | T1 | 2026-12-25 | current |
| `W610` | [w610.md](w610.md) | Foliar or bud nematodes in Florida strawberries (ENY/IN1184) | T2 | 2026-12-25 | current |
| `W611` | [w611.md](w611.md) | Beneficial nematodes for black vine weevil control in strawberry | T2 | 2026-12-25 | current |
| `W612` | [w612.md](w612.md) | UC IPM Year-Round IPM Program for strawberry: identifying vertebrates and their damage | T2 | 2026-12-25 | current |
| `W613` | [w613.md](w613.md) | Strawberry clipper weevils in strawberry | T2 | 2026-12-25 | current |
| `W614` | [w614.md](w614.md) | Strawberry sap beetle management in Maryland strawberry production (FS-2023-0656) | T2 | 2026-12-25 | current |
| `W615` | [w615.md](w615.md) | Spodoptera litura (tobacco cutworm), insect page of Nongsaro | T1 | 2026-12-25 | current |
| `W616` | [w616.md](w616.md) | Protecting strawberries from birds (EB1641) | T2 | 2026-12-25 | current |
| `W617` | [w617.md](w617.md) | Pest Notes: Voles (meadow mice) (UC ANR Publication 7439) | T2 | 2026-12-25 | current |
| `W618` | [w618.md](w618.md) | Climate change increases net CO2 assimilation in the leaves of strawberry, but not yield | T2 | 2026-12-25 | current |
| `W619` | [w619.md](w619.md) | Model development of the phenological cycle from flower to fruit of strawberries (Fragaria x ananassa) | T2 | 2026-12-25 | current |
| `W620` | [w620.md](w620.md) | Higher temperatures decrease fruit size in strawberry growing in the subtropics | T2 | 2026-12-25 | current |
| `W621` | [w621.md](w621.md) | Effect of white shading agent on the environment and the growth of strawberry seedlings in the hot season | T2 | 2026-12-25 | current |
| `W622` | [w622.md](w622.md) | Light intensity inside plastic house influences the growth and nutrient uptake of daughter plants in nursery and early stages after transplanting in strawberry propagation | T2 | 2026-12-25 | current |
| `W623` | [w623.md](w623.md) | Effect of a burn-type CO2 generator on the greenhouse environment, growth and yield of strawberry | T2 | 2026-12-25 | current |
| `W624` | [w624.md](w624.md) | Effect of low-light intensity on growth, yield and quality of strawberries | T2 | 2026-12-25 | current |
| `W625` | [w625.md](w625.md) | Effects of groundwater cooling treatment on growth, yield and quality of strawberries under high temperature conditions | T2 | 2026-12-25 | current |
| `W626` | [w626.md](w626.md) | Management of crops and facilities against natural disasters in winter | T1 | 2026-12-25 | current |
| `W627` | [w627.md](w627.md) | Crop management after heavy snow and cold wave (No. 2021-3) | T2 | 2026-12-25 | current |
| `W628` | [w628.md](w628.md) | The strawberry Sagahonoka has an effective lower limit temperature of 7 °C, and its days to ripeness shorten as the house temperature rises | T2 | 2026-12-25 | current |
| `W629` | [w629.md](w629.md) | Effective accumulated temperature from flowering to harvest of the strawberry Ibarakiss | T2 | 2026-12-25 | current |
| `W630` | [w630.md](w630.md) | Briefing on the multi-layer thermal curtain with aerogel | T1 | 2026-12-25 | current |
| `W631` | [w631.md](w631.md) | Temperatures above 30 °C decrease leaf growth in strawberry under global warming | T2 | 2026-12-25 | current |
| `W632` | [w632.md](w632.md) | Extension Gardener Handbook, chapter 7: Diagnostics | T2 | 2026-12-25 | current |
| `W633` | [w633.md](w633.md) | Diagnosis of plant problems (approach to plant disease diagnosis) | T2 | 2026-12-25 | current |
| `W634` | [w634.md](w634.md) | Research plan 2022: diagnosis of field problems of diseases and pests and survey of disease occurrence | T2 | 2026-12-25 | current |
| `W635` | [w635.md](w635.md) | Strawberry disorders, identification and management: physical and physiological disorders | T2 | 2026-12-25 | current |
| `W636` | [w636.md](w636.md) | Cal Poly Strawberry Center Disease Diagnostic Service: best practices for submitting a plant sample | T2 | 2026-12-25 | current |
| `W637` | [w637.md](w637.md) | Submitting samples from a crop in the field | T2 | 2026-12-25 | current |
| `W638` | [w638.md](w638.md) | How to collect and package plant disease specimens for diagnosis (M1562) | T2 | 2026-12-25 | current |
| `W639` | [w639.md](w639.md) | Salt toxicity in strawberries | T2 | 2026-12-25 | current |
| `W640` | [w640.md](w640.md) | Strawberry diagnostic key: anthracnose crown rot | T2 | 2026-12-25 | current |
| `W641` | [w641.md](w641.md) | Strawberry diagnostic key: Phytophthora crown rot | T2 | 2026-12-25 | current |
| `W642` | [w642.md](w642.md) | Integrated service on weather and on diseases and pests: how far smart agricultural technology has come (Green Magazine, September 2025) | T1 | 2026-12-25 | current |
| `W643` | [w643.md](w643.md) | Press release of the Rural Development Administration: field test kits for viruses of horticultural crops on sale | T1 | 2026-12-25 | current |
| `W644` | [w644.md](w644.md) | Soil testing is the basis of the proper use of fertilizer (Agricultural Technology of the Month) | T1 | 2026-12-25 | current |
| `W645` | [w645.md](w645.md) | Survey of the occurrence of sulfur dioxide gas in plastic film houses (abstract) | T2 | 2026-12-25 | current |
| `W646` | [w646.md](w646.md) | Growth and yield of six strawberry cultivars after short-day and low-temperature treatment at the nursery stage | T2 | 2026-12-25 | current |
| `W647` | [w647.md](w647.md) | Breeding of the ever-bearing strawberry Doha | T2 | 2026-12-25 | current |
| `W648` | [w648.md](w648.md) | Breeding of the ever-bearing strawberry Jinha | T2 | 2026-12-25 | current |
| `W649` | [w649.md](w649.md) | Characteristics of the new ever-bearing strawberry Yeolha for high yield | T2 | 2026-12-25 | current |
| `W650` | [w650.md](w650.md) | Breeding of the new strawberry cultivar Tochigi i37 go | T2 | 2026-12-25 | current |
| `W651` | [w651.md](w651.md) | Breeding history and traits of the strawberry cultivar Kirapika, New Agricultural Technology No. 608 | T2 | 2026-12-25 | current |
| `W652` | [w652.md](w652.md) | Analysis of volatile organic compounds in Korean-bred strawberries: insights for improving fruit flavor | T2 | 2026-12-25 | current |
| `W653` | [w653.md](w653.md) | Traits of the strawberry lines Fukuoka S6 go and Fukuoka S7 go, result sheet of 2000 | T2 | 2026-12-25 | current |
| `W654` | [w654.md](w654.md) | Highberry, a strawberry cultivar for forcing culture, abstract of the release paper | T2 | 2026-12-25 | current |
| `W655` | [w655.md](w655.md) | Chilling hours, starch in the roots and yield of tray plants of the strawberries Sonata and Albion | T2 | 2026-12-25 | current |
| `W656` | [w656.md](w656.md) | Strawberry plant named Albion, United States plant patent 16,228 | T2 | 2026-12-25 | current |
| `W657` | [w657.md](w657.md) | Strawberry plant named Monterey, United States plant patent 19,767 | T2 | 2026-12-25 | current |
| `W658` | [w658.md](w658.md) | Strawberry plant named San Andreas, United States plant patent 19,975 | T2 | 2026-12-25 | current |
| `W659` | [w659.md](w659.md) | Plant breeders' rights, crop report strawberry, Sonata | T1 | 2026-12-25 | current |
| `W660` | [w660.md](w660.md) | Growth stages of mono- and dicotyledonous plants: BBCH Monograph, 2nd edition, with the strawberry key | T1 | 2026-12-25 | current |
| `W661` | [w661.md](w661.md) | Physicochemical properties and antioxidant activities of 'Seolhyang' and 'Janghee' strawberries from different ripening stages grown in Korea | T2 | 2026-12-25 | current |
| `W662` | [w662.md](w662.md) | Comparison of bioactive compounds content among different tissues of June-bearing strawberry fruit (Korean Journal of Horticultural Science and Technology 28(6)) | T2 | 2026-12-25 | current |
| `W663` | [w663.md](w663.md) | FoodData Central, SR Legacy: Strawberries, raw (FDC ID 167762) | T1 | 2026-12-25 | current |
| `W664` | [w664.md](w664.md) | Analysis of volatile organic compounds in Korean-bred strawberries: insights for improving fruit flavor (Frontiers in Plant Science 15) | T2 | 2026-12-25 | current |
| `W665` | [w665.md](w665.md) | The effects of different degrees of defoliation on 'Seolhyang' strawberry's fruit characteristics, plant growth and changes in nonstructural carbohydrates (Protected Horticulture and Plant Factory 28(1)) | T2 | 2026-12-25 | current |
| `W666` | [w666.md](w666.md) | Estimated phyllochron in low tunnel cultivated strawberry cultivars (Ciencia Rural 46(9)) | T2 | 2026-12-25 | current |
| `W667` | [w667.md](w667.md) | Relationships of carbohydrate and nitrogen content with strawberry transplant vigor and fruiting pattern in annual production systems (The Americas Journal of Plant Science and Biotechnology 4) | T2 | 2026-12-25 | current |
| `W668` | [w668.md](w668.md) | Strawberries (home garden fact sheet) | T2 | 2026-12-25 | current |
| `W669` | [w669.md](w669.md) | Effect of fruit thinning for hydroponics on the new domestic strawberry cultivars Daewang, Ssanta, Okmae, Seolhyang and Maehyang (Current Research on Agriculture and Life Sciences 31(4)) | T2 | 2026-12-25 | current |
| `W670` | [w670.md](w670.md) | TERMINAL FLOWER1 is a breeding target for a novel everbearing trait and tailored flowering responses in cultivated strawberry (Plant Biotechnology Journal) | T2 | 2026-12-25 | current |
| `W671` | [w671.md](w671.md) | Changes in fruit weight and soluble solids content of 'Seolhyang' strawberry by fruit setting order of the flower cluster (abstract) | T2 | 2026-12-25 | current |
| `W672` | [w672.md](w672.md) | Environmental and molecular regulation of flowering in cultivated strawberry (Fragaria x ananassa) (Horticulture Research) | T2 | 2026-12-25 | current |
| `W674` | [w674.md](w674.md) | Growth of mother plants and occurrence of daughter plants of Maehyang strawberry as affected by different EC levels of nutrient solution during the nursery period | T2 | 2026-12-25 | current |
| `W675` | [w675.md](w675.md) | Optimum nutrient solution strength for Korean strawberry cultivar Daewang during seedling period | T2 | 2026-12-25 | current |
| `W676` | [w676.md](w676.md) | Effect of fertilizer application and planting method on growth and yield of Seolhyang strawberry in seedling stage | T2 | 2026-12-25 | current |
| `W677` | [w677.md](w677.md) | Changes in moisture contents of rice-hull based root media and growth responses of Seolhyang strawberry during vegetative propagation | T2 | 2026-12-25 | current |
| `W678` | [w678.md](w678.md) | Reducing red light proportion in full-spectrum LEDs enhances runner plant propagation by promoting the growth and development of mother plants in strawberry | T2 | 2026-12-25 | current |
| `W679` | [w679.md](w679.md) | Effect of light intensity on rooting and growth of hydroponic strawberry runner plants in a LED plant factory | T2 | 2026-12-25 | current |
| `W680` | [w680.md](w680.md) | Growth of runner plants grown in a plant factory as affected by light intensity and container volume | T2 | 2026-12-25 | current |
| `W681` | [w681.md](w681.md) | Establishing a labor-saving seedling raising and cultivation system of the seed propagation type strawberry Yotsuboshi (Episode 53) | T2 | 2026-12-25 | current |
| `W682` | [w682.md](w682.md) | Comparison of labor period, work time, and seedling growth in cutting and pinning transplants on Maehyang strawberry | T2 | 2026-12-25 | current |
| `W683` | [w683.md](w683.md) | Determination of optimal collecting date and exogenous auxin dipping treatments in cutting transplants of Seolhyang strawberry | T2 | 2026-12-25 | current |
| `W684` | [w684.md](w684.md) | Rooting rate and survival rate as affected by humidification period and medium type of Maehyang strawberry on cutting propagation | T2 | 2026-12-25 | current |
| `W685` | [w685.md](w685.md) | Growth and rooting rate of Maehyang strawberry as affected by irrigation method on cutting propagation in summer season | T2 | 2026-12-25 | current |
| `W686` | [w686.md](w686.md) | Methods for strawberry transplant establishment in Florida (EDIS HS1376) | T2 | 2026-12-25 | current |
| `W687` | [w687.md](w687.md) | Evaluating the effect of temperature and light during cold storage of strawberry transplants and runner tips | T2 | 2026-12-25 | current |
| `W688` | [w688.md](w688.md) | Substrate system outperforms water-culture systems for hydroponic strawberry production | T2 | 2026-12-25 | current |
| `W689` | [w689.md](w689.md) | Advanced strawberry farming: effect of UV light and fruiting characteristics on resource efficiency in vertical indoor farms | T2 | 2026-12-25 | current |
| `W690` | [w690.md](w690.md) | Fertilisation, nutrient solutions and calculations of recipes | T2 | 2026-12-25 | current |
| `W691` | [w691.md](w691.md) | Nutrient solutions for greenhouse crops | T3 | 2026-12-25 | current |
| `W692` | [w692.md](w692.md) | Greenhouse report of 24 May 2023: is pH the important water quality parameter | T2 | 2026-12-25 | current |
| `W693` | [w693.md](w693.md) | Maintaining drip irrigation systems | T2 | 2026-12-25 | current |
| `W694` | [w694.md](w694.md) | Irrigation system check-ups | T2 | 2026-12-25 | current |
| `W695` | [w695.md](w695.md) | Soil-less substrates for greenhouse strawberry production in the Southeastern US | T2 | 2026-12-25 | current |
| `W696` | [w696.md](w696.md) | Reuse of coir, peat, and wood fiber in strawberry production | T2 | 2026-12-25 | current |
| `W697` | [w697.md](w697.md) | Recirculating hydroponic culture of tomato, technique of the month | T1 | 2026-12-25 | current |
| `W698` | [w698.md](w698.md) | Structure, irrigation and fertilizer of the self-built elevated strawberry bench of Aomori | T2 | 2026-12-25 | current |
| `W699` | [w699.md](w699.md) | Development of the elevated culture system for strawberry of the Ibaraki horticultural institute | T2 | 2026-12-25 | current |
| `W700` | [w700.md](w700.md) | Low-cost elevated culture of summer strawberry | T2 | 2026-12-25 | current |
| `W701` | [w701.md](w701.md) | Greenhouse strawberry production: operating costs | T2 | 2026-12-25 | current |
| `W702` | [w702.md](w702.md) | Estimation of groundwater use and discharge for water curtain cultivation in the Cheongwon and Chungju areas (The Journal of Engineering Geology 22(4):387-398) | T2 | 2026-12-25 | current |
| `W703` | [w703.md](w703.md) | Analysis of groundwater conductivity and water temperature changes in greenhouse complex by water curtain cultivation (Journal of the Korean Society of Agricultural Engineers 65(6):93-103) | T2 | 2026-12-25 | current |
| `W704` | [w704.md](w704.md) | Regulation on the disaster-resistant design standard of horticultural and special-crop facilities and the registration of disaster-resistant facility specifications (Notice 2025-108) | T1 | 2026-12-25 | current |
| `W705` | [w705.md](w705.md) | Cope with heavy snow and cold waves in winter in this way: management of facilities, crops and livestock (leaflet) | T1 | 2026-12-25 | current |
| `W706` | [w706.md](w706.md) | Development of a method to estimate the seasonal heating load for plastic greenhouses (Journal of the Korean Society of Agricultural Engineers 57(5):37-42) | T2 | 2026-12-25 | current |
| `W707` | [w707.md](w707.md) | Integrated weed management: Strawberry, UC IPM Pest Management Guidelines | T2 | 2026-12-25 | current |
| `W708` | [w708.md](w708.md) | Weed control options for strawberries on plastic | T2 | 2026-12-25 | current |
| `W709` | [w709.md](w709.md) | Chapter 16. Strawberry Production (Vegetable Production Handbook of Florida, HS736/CV134) | T2 | 2026-12-25 | current |
| `W710` | [w710.md](w710.md) | 2006 sample costs to produce organic strawberries, fresh market, Central Coast, Santa Cruz and Monterey Counties (ST-CC-06-O) | T2 | 2026-12-25 | current |
| `W711` | [w711.md](w711.md) | 2010 sample costs to produce strawberries, Central Coast region, Santa Cruz and Monterey Counties (ST-CC-10) | T2 | 2026-12-25 | current |
| `W712` | [w712.md](w712.md) | Performance of strawberries on black versus white plastic mulches in Indiana (Facts for Fancy Fruit) | T2 | 2026-12-25 | current |
| `W713` | [w713.md](w713.md) | Strawberry: renovation | T2 | 2026-12-25 | current |
| `W714` | [w714.md](w714.md) | Irrigation for frost protection of strawberries (Factsheet 22-043) | T1 | 2026-12-25 | current |
| `W715` | [w715.md](w715.md) | Development and prospective of day-neutral strawberry cultivars for year-round production (proceedings of the Plant Resources Society of Korea, spring 2023) | T2 | 2026-12-25 | current |
| `W716` | [w716.md](w716.md) | Adequate mineral content of crops (table of the soil information system Heuktoram) | T1 | 2026-12-25 | current |
| `W717` | [w717.md](w717.md) | Yield and inorganic ion contents in drained solution by different substrate for hydroponically grown strawberry | T2 | 2026-12-25 | current |
| `W718` | [w718.md](w718.md) | Silicon transporters and effects of silicon amendments in strawberry under high tunnel and field conditions | T2 | 2026-12-25 | current |
| `W719` | [w719.md](w719.md) | Benefits of using silicon as a nutrient in sustainable strawberry production | T2 | 2026-12-25 | current |
| `W720` | [w720.md](w720.md) | Oxyfertigation and transplanting conditions of strawberries | T2 | 2026-12-25 | current |
| `W721` | [w721.md](w721.md) | Nickel nutrition in plants (HS1191) | T2 | 2026-12-25 | current |
| `W722` | [w722.md](w722.md) | Fertigation systems and nutrient solutions (chapter 10 of a greenhouse course) | T2 | 2026-12-25 | current |
| `W723` | [w723.md](w723.md) | Nutrient solution formulation for hydroponic (perlite, rockwool, NFT) tomatoes in Florida (HS796) | T2 | 2026-12-25 | current |
| `W724` | [w724.md](w724.md) | Soluble salts | T2 | 2026-12-25 | current |
| `W725` | [w725.md](w725.md) | Foliar applications of biostimulants promote growth, yield and fruit quality of strawberry plants grown under nutrient limitation | T2 | 2026-12-25 | current |
| `W726` | [w726.md](w726.md) | Enhancing yield, physiological, and quality traits of strawberry cultivated under organic management by applying different non-microbial biostimulants | T2 | 2026-12-25 | current |
| `W727` | [w727.md](w727.md) | Increased growth response of strawberry roots to a commercial extract from Durvillaea potatorum and Ascophyllum nodosum | T2 | 2026-12-25 | current |
| `W728` | [w728.md](w728.md) | Influence of Ca fertilization on the growth and appearance of physiological disorders in mother plants and occurrence of daughter plants in propagation of Seolhyang strawberry through soil cultivation | T2 | 2026-12-25 | current |
| `W729` | [w729.md](w729.md) | Effect of calcium foliar spray technique on mechanical properties of strawberries | T2 | 2026-12-25 | current |
| `W730` | [w730.md](w730.md) | Ammonia gas injury of strawberry: a page of symptoms | T2 | 2026-12-25 | current |
| `W731` | [w731.md](w731.md) | Air pollution damage on greenhouse vegetables | T2 | 2026-12-25 | current |
| `W732` | [w732.md](w732.md) | Greenhouse vegetables and ethylene damage | T2 | 2026-12-25 | current |
| `W733` | [w733.md](w733.md) | Effect of nitrogen dioxide gas on Chinese cabbage, radish, tomato and cucumber (abstract) | T2 | 2026-12-25 | current |
| `W734` | [w734.md](w734.md) | Does elevated ozone have differing effects in flowering and deblossomed strawberry? (abstract) | T2 | 2026-12-25 | current |
| `W735` | [w735.md](w735.md) | Cultivar-specific impairment of strawberry growth, photosynthesis, carbohydrate and nitrogen accumulation by ozone (abstract) | T2 | 2026-12-25 | current |
| `W736` | [w736.md](w736.md) | Press release: flooded strawberry seedlings survive more than twice as often with fast control | T1 | 2026-12-25 | current |
| `W737` | [w737.md](w737.md) | Dipping strawberry plants in fungicides before planting to control anthracnose | T2 | 2026-12-25 | current |
| `W738` | [w738.md](w738.md) | Effect of high temperature stress on the reproductive growth of strawberry cultivars Nyoho and Toyonoka (abstract) | T2 | 2026-12-25 | current |
| `W739` | [w739.md](w739.md) | Responses of two strawberry cultivars to severe high temperature stress at different flower development stages (abstract) | T2 | 2026-12-25 | current |
| `W740` | [w740.md](w740.md) | Temperature has a greater effect on fruit growth than defoliation or fruit thinning in strawberries in the subtropics | T2 | 2026-12-25 | current |
| `W741` | [w741.md](w741.md) | Effect of temperature during flower bud formation on achene number and fresh weight of strawberries (abstract) | T2 | 2026-12-25 | current |
| `W742` | [w742.md](w742.md) | Effect of simulated 2,4-D and dicamba drift on strawberry plant and fruit development | T2 | 2026-12-25 | current |
| `W743` | [w743.md](w743.md) | Microcracking of strawberry fruit cuticles: mechanism and factors | T2 | 2026-12-25 | current |
| `W744` | [w744.md](w744.md) | Practical use of high-concentration carbon dioxide fumigation against the main pests of strawberry (Bulletin of the Tochigi Agricultural Experiment Station 76: 1-25) | T2 | 2026-12-25 | current |
| `W745` | [w745.md](w745.md) | The potential for using aerated steam to eradicate strawberry mite and two-spotted spider mite on strawberry transplants (Experimental and Applied Acarology 88: 243-262) | T2 | 2026-12-25 | current |
| `W746` | [w746.md](w746.md) | Phytophthora crown rot of strawberry (EDIS publication PP350) | T2 | 2026-12-25 | current |
| `W747` | [w747.md](w747.md) | Root inoculation of strawberry with the entomopathogenic fungi Metarhizium robertsii and Beauveria bassiana reduces incidence of the twospotted spider mite and selected insect pests and plant diseases in the field (Journal of Pest Science 93: 261-274) | T2 | 2026-12-25 | current |
| `W748` | [w748.md](w748.md) | Management of flower thrips in Florida strawberries with Steinernema feltiae and the insecticide sulfoxaflor (Florida Entomologist 101(1)) | T2 | 2026-12-25 | current |
| `W749` | [w749.md](w749.md) | Aphids on strawberry: biological control | T2 | 2026-12-25 | current |
| `W750` | [w750.md](w750.md) | Five ways to control western flower thrips in strawberry crops | T2 | 2026-12-25 | current |
| `W751` | [w751.md](w751.md) | Effect of spray application technique on spray deposition in greenhouse strawberries and tomatoes (Pest Management Science 66(2): 203-212) | T2 | 2026-12-25 | current |
| `W752` | [w752.md](w752.md) | Spray equipment and calibration (publication AE73) | T2 | 2026-12-25 | current |
| `W753` | [w753.md](w753.md) | General cautions on the use of crop protection agents (pesticide search of the digital agriculture service of Jeju) | T2 | 2026-12-25 | current |
| `W754` | [w754.md](w754.md) | Self-check list for the safety of farm work | T1 | 2026-12-25 | current |
| `W755` | [w755.md](w755.md) | Evaluation of site-specific tactics using bifenazate and Neoseiulus californicus for management of Tetranychus urticae in strawberries (Experimental and Applied Acarology) | T2 | 2026-12-25 | current |
| `W756` | [w756.md](w756.md) | Pollination (Controlled Environment Berry Production Information) | T2 | 2026-12-25 | current |
| `W758` | [w758.md](w758.md) | An analysis of economic efficiency of environmental friendly farms and conventional farms: the case of strawberries and tomatoes farms | T2 | 2026-12-25 | current |
| `W759` | [w759.md](w759.md) | Conversion to organic strawberry management changes ecological processes | T2 | 2026-12-25 | current |
| `W760` | [w760.md](w760.md) | Press release: lower barriers to entry for the direct payment for environment-friendly farming | T1 | 2026-12-25 | current |
| `W761` | [w761.md](w761.md) | Press release: the rates of the direct payment for environment-friendly farming rise for the first time in seven years | T1 | 2026-12-25 | current |
| `W762` | [w762.md](w762.md) | Guideline for the support of certification costs of environment-friendly produce 2025, with the low-carbon certification | T2 | 2026-12-25 | current |
| `W763` | [w763.md](w763.md) | Guideline for the crop disaster insurance project 2026 | T1 | 2026-12-25 | current |
| `W764` | [w764.md](w764.md) | Tasks for the response to heat waves for rural residents (KREI Issue Plus No. 58) | T1 | 2026-12-25 | current |
| `W765` | [w765.md](w765.md) | Heat wave advisory in summer: safety rules for health in farm work | T1 | 2026-12-25 | current |
| `W766` | [w766.md](w766.md) | Press release: the low-carbon certification of agricultural produce is reformed after twelve years | T1 | 2026-12-25 | current |
| `W767` | [w767.md](w767.md) | GLOBALG.A.P. general regulations: rules for individual producers, version 6.0, April 2025 | T3 | 2026-12-25 | current |
| `W768` | [w768.md](w768.md) | Environmental standards of water quality: rivers | T2 | 2026-12-25 | current |
| `W769` | [w769.md](w769.md) | Norovirus transmission mitigation strategies during simulated produce harvest and packing | T2 | 2026-12-25 | current |
| `W770` | [w770.md](w770.md) | Recycling of farm waste | T2 | 2026-12-25 | current |
| `W771` | [w771.md](w771.md) | Soil contamination survey with the concern standard of zone 1 | T2 | 2026-12-25 | current |
| `W772` | [w772.md](w772.md) | Study on strawberry Maehyang qualities packed with MA film of different oxygen transmission rate during simulated export distribution conditions | T2 | 2026-12-25 | current |
| `W773` | [w773.md](w773.md) | Effects of modified atmosphere packaging (MAP) and vaporized ethyl pyruvate (EP) treatment for the shelf life of Seolhyang strawberries | T2 | 2026-12-25 | current |
| `W774` | [w774.md](w774.md) | Changes in fruit quality and antioxidant activity depending on ripening levels, storage temperature, and storage periods in strawberry cultivars | T2 | 2026-12-25 | current |
| `W775` | [w775.md](w775.md) | Strawberry fruit resistance to simulated handling | T2 | 2026-12-25 | current |
| `W776` | [w776.md](w776.md) | Effect of impact and vibration on quality and damage in the British strawberries (doctoral thesis) | T2 | 2026-12-25 | current |
| `W777` | [w777.md](w777.md) | Implication of temperature changes during the strawberry supply chain | T2 | 2026-12-25 | current |
| `W778` | [w778.md](w778.md) | Practical long-term storage of strawberries in refrigerated containers at ice temperature | T2 | 2026-12-25 | current |
| `W779` | [w779.md](w779.md) | Development of weight prediction 2D image technology using the surface shape characteristics of strawberry cultivars | T2 | 2026-12-25 | current |
| `W780` | [w780.md](w780.md) | Development of prediction model for sugar content of strawberry using NIR spectroscopy | T2 | 2026-12-25 | current |
| `W781` | [w781.md](w781.md) | In-field food waste in California strawberry production: an analysis of harvester extraction rates | T2 | 2026-12-25 | current |
| `W782` | [w782.md](w782.md) | Comparison of labor costs between Florida and Mexican strawberry industries (FE1023) | T2 | 2026-12-25 | current |
| `W783` | [w783.md](w783.md) | A small autonomous field robot for strawberry harvesting | T2 | 2026-12-25 | current |
| `W784` | [w784.md](w784.md) | A strawberry harvest-aiding system with crop-transport co-robots: design, development, and field evaluation | T2 | 2026-12-25 | current |
| `W785` | [w785.md](w785.md) | Freezing fruits (FN182) | T2 | 2026-12-25 | current |
| `W786` | [w786.md](w786.md) | Press release: public seasonal work is widened for 2026 | T1 | 2026-12-25 | current |
| `W787` | [w787.md](w787.md) | Press release: 102 thousand foreign workers for agriculture in the first half of 2026 | T1 | 2026-12-25 | current |
| `W788` | [w788.md](w788.md) | Explanatory press material: the crop insurance widens its crops and regions | T1 | 2026-12-25 | current |
| `W789` | [w789.md](w789.md) | Implementation guideline of the program for successor farmers, 2026 | T1 | 2026-12-25 | current |
| `W790` | [w790.md](w790.md) | Analysis of the economic feasibility and perception of smart farms (strawberries) in Chungcheongnam-do | T2 | 2026-12-25 | current |
| `W791` | [w791.md](w791.md) | Assessing the adoption potential of a smart greenhouse farming system for tomatoes and strawberries using the TOA-MD model | T2 | 2026-12-25 | current |
| `W792` | [w792.md](w792.md) | Analysis of management performance of young farmers in a smart farm innovation valley | T2 | 2026-12-25 | current |
| `W793` | [w793.md](w793.md) | 2024 sample costs to produce and harvest strawberries, Central Coast region: Santa Cruz, Monterey and San Benito counties | T2 | 2026-12-25 | current |
| `W794` | [w794.md](w794.md) | The US strawberry industry: an overview of production and trade (FE1179) | T2 | 2026-12-25 | current |
| `W795` | [w795.md](w795.md) | Press release: K-Food Plus exports of the first half of 2026 | T1 | 2026-12-25 | current |
| `W796` | [w796.md](w796.md) | Export value of agricultural, forestry and fishery products and food of Japan, 2025 | T1 | 2026-12-25 | current |
| `W797` | [w797.md](w797.md) | Press release: Miryang strawberry registered as a geographical indication | T1 | 2026-12-25 | current |
| `W798` | [w798.md](w798.md) | Press release: results of the food consumption behavior survey of 2025 | T1 | 2026-12-25 | current |
| `W799` | [w799.md](w799.md) | Press release: cases of the online wholesale market of agricultural and fishery products | T1 | 2026-12-25 | current |
| `W820` | [w820.md](w820.md) | Cladosporium cladosporioides and C. tenuissimum cause blossom blight in strawberry in Korea | T2 | 2026-12-25 | current |
| `W821` | [w821.md](w821.md) | Cause of the flower mold of strawberry and selection of control materials | T2 | 2026-12-25 | current |
| `W822` | [w822.md](w822.md) | Preparation and use of egg-yolk and cooking-oil mixture (organic farming technical leaflet 5) | T1 | 2026-12-25 | current |
| `W823` | [w823.md](w823.md) | Setting the control threshold for the flower thrips Frankliniella intonsa on strawberry | T2 | 2026-12-25 | current |
| `W824` | [w824.md](w824.md) | Disease and pest control system for fresh strawberry that meets the residue limits of export destinations (manual, 2018 edition) | T2 | 2026-12-25 | current |
| `W825` | [w825.md](w825.md) | Pest control with natural enemies in the months when thrips and spider mites are many (February to June) on strawberry | T2 | 2026-12-25 | current |
| `W826` | [w826.md](w826.md) | Western flower thrips control in strawberry (factsheet 14/15) | T2 | 2026-12-25 | current |
| `W827` | [w827.md](w827.md) | Aphids and their control on strawberry (factsheet 26/05) | T2 | 2026-12-25 | current |
| `W828` | [w828.md](w828.md) | Electric heating sulfur smoker Agri-Top (product leaflet) | T3 | 2026-12-25 | current |
| `W829` | [w829.md](w829.md) | Control of spider mites on strawberry by release of two species of phytoseiid mite | T2 | 2026-12-25 | current |
| `W830` | [w830.md](w830.md) | Comprehensive control plan of diseases and pests: strawberry (Hokkaido control guide, section 38) | T2 | 2026-12-25 | current |
| `W831` | [w831.md](w831.md) | Manual of spider mite control of strawberry with carbon dioxide at a high concentration | T2 | 2026-12-25 | current |
| `W832` | [w832.md](w832.md) | Environment-friendly control of strawberry pests: manual for dissemination | T3 | 2026-12-25 | current |
| `W833` | [w833.md](w833.md) | How to use a sulphur burner | T3 | 2026-12-25 | current |
| `W834` | [w834.md](w834.md) | Control of strawberry powdery mildew under protection (factsheet 29/16) | T2 | 2026-12-25 | current |
| `W836` | [w836.md](w836.md) | Agricultural disaster prevention manual for advisors | T2 | 2026-12-25 | current |
| `W837` | [w837.md](w837.md) | Measures against damage to farm products in the cold season (notice of December 2026) | T2 | 2026-12-25 | current |
| `W838` | [w838.md](w838.md) | Manual of strawberry culture with fuel-saving technology (heat pumps, trial of 2022 to 2023) | T2 | 2026-12-25 | current |
| `W839` | [w839.md](w839.md) | Energy-saving strawberry culture with a heat-storage climate control system suited to Tochigi (Research results No. 34) | T2 | 2026-12-25 | current |
| `W840` | [w840.md](w840.md) | Growth of strawberry by LED light source and installation condition (Protected Horticulture and Plant Factory 24(2):106-112) | T2 | 2026-12-25 | current |
| `W841` | [w841.md](w841.md) | Effects of supplemental LED lightings on fruit quality and yield of strawberry (Journal of Agriculture and Life Science 47) | T2 | 2026-12-25 | current |
| `W842` | [w842.md](w842.md) | LEDs supplemental light treatment promotes flowering and increases yield of 'Kuemsil' strawberries (Horticulture, Environment, and Biotechnology) | T2 | 2026-12-25 | current |
| `W843` | [w843.md](w843.md) | Press release on the spread of supplemental lighting technology for greenhouse strawberry | T1 | 2026-12-25 | current |
| `W844` | [w844.md](w844.md) | Tip burn (hydroponic strawberry information website) | T2 | 2026-12-25 | current |
| `W845` | [w845.md](w845.md) | The effect of humidity on the performance of greenhouse grown strawberry (Acta Horticulturae 567) | T2 | 2026-12-25 | current |
| `W846` | [w846.md](w846.md) | New heating management of forcing strawberry with heating at the end of the day | T2 | 2026-12-25 | current |
| `W847` | [w847.md](w847.md) | Strawberry cold protection made a difference (Facts for Fancy Fruit) | T2 | 2026-12-25 | current |
| `W848` | [w848.md](w848.md) | Thermal vulnerability and potential cultivation areas of four day-neutral strawberries in Chile: implications for climate adaptation (Plants 14(20):3205) | T2 | 2026-12-25 | current |
| `W849` | [w849.md](w849.md) | Heating characteristics of a greenhouse with a multi-layer thermal curtain of silica aerogel (Protected Horticulture and Plant Factory 29(4):320-325) | T2 | 2026-12-25 | current |
| `W850` | [w850.md](w850.md) | Frost damage and protection in strawberry and saskatoon orchards | T1 | 2026-12-25 | current |
| `W851` | [w851.md](w851.md) | Phenotypic parameters of growth and photosynthesis of strawberry under various light intensity conditions (Frontiers in Plant Science 12:647585) | T2 | 2026-12-25 | current |
| `W852` | [w852.md](w852.md) | Manual of irrigation and fertilization of strawberry on elevated beds by measuring the drainage, fourth edition | T2 | 2026-12-25 | current |
| `W853` | [w853.md](w853.md) | Nutrient solution formula for a closed hydroponic system for strawberries | T2 | 2026-12-25 | current |
| `W854` | [w854.md](w854.md) | Continuous use of the ridges in strawberry growing in the southern Boso region | T2 | 2026-12-25 | current |
| `W855` | [w855.md](w855.md) | Distribution of soil moisture in the ridge under drip fertigation of strawberry | T2 | 2026-12-25 | current |
| `W856` | [w856.md](w856.md) | Estimation of the amount of nitrogen mineralization from 12 different organic fertilizers distributed in Aichi Prefecture | T2 | 2026-12-25 | current |
| `W857` | [w857.md](w857.md) | Nitrogen mineralization of oil cakes according to changes in temperature, moisture, soil depth and soil texture | T2 | 2026-12-25 | current |
| `W858` | [w858.md](w858.md) | Effect of different cultivation systems on soil glomalin content and nutrient uptake of strawberry in controlled horticultural land | T2 | 2026-12-25 | current |
| `W859` | [w859.md](w859.md) | Fertilization and control of diseases and pests in organic growing of strawberry | T2 | 2026-12-25 | current |
| `W860` | [w860.md](w860.md) | Forcing culture of strawberry without pesticides and with organic fertilizer | T2 | 2026-12-25 | current |
| `W861` | [w861.md](w861.md) | Nutritional status of nitrogen in relation to soil fertility, and nitrogen applied with organic and liquid fertilizer in forcing strawberry | T2 | 2026-12-25 | current |
| `W862` | [w862.md](w862.md) | Effects of nitrogen and potassium sources on growth and yield of strawberry Seolhyang and Maehyang in fertigation culture | T2 | 2026-12-25 | current |
| `W863` | [w863.md](w863.md) | Effect of repeated use of the substrate on the yield of strawberry on elevated beds | T2 | 2026-12-25 | current |
| `W868` | [w868.md](w868.md) | Effects of leaf management during the winter season on the yield and soluble solid contents of fruits in forcing cultivation of strawberry Seolhyang | T2 | 2026-12-25 | current |
| `W869` | [w869.md](w869.md) | Effect of cold storage method for Sulhyang strawberry mother plants on mother plant growth and the number of runners and daughters | T2 | 2026-12-25 | current |
| `W870` | [w870.md](w870.md) | Application guide for the use of seed in organic and pesticide-free cultivation | T2 | 2026-12-25 | current |
| `W871` | [w871.md](w871.md) | Comparison of environmental-friendly and chemical spray calendar for controlling diseases and insect pests of strawberry during nursery seasons | T2 | 2026-12-25 | current |
| `W872` | [w872.md](w872.md) | Study on physiological characteristics for the productivity of new strawberries | T1 | 2026-12-25 | current |
| `W873` | [w873.md](w873.md) | Items of the seed distribution survey of the Korea Seed and Variety Service | T1 | 2026-12-25 | current |
| `W874` | [w874.md](w874.md) | Strawberry: care of nursery plants prior to planting | T1 | 2026-12-25 | current |
| `W875` | [w875.md](w875.md) | Strawberries: production planting | T2 | 2026-12-25 | current |
| `W876` | [w876.md](w876.md) | Effect of planting dates, root pruning before and uprooting after transplanting of plantlets on growth, budding and yield of strawberry Seolhyang | T2 | 2026-12-25 | current |
| `W877` | [w877.md](w877.md) | Effect of timing of nutrient starvation during transplant production on the growth of runner plants and yield of strawberry Seolhyang | T2 | 2026-12-25 | current |
| `W878` | [w878.md](w878.md) | Notice 2019-207 of the Rural Development Administration on the disposal of national plant variety protection rights | T1 | 2026-12-25 | current |
| `W884` | [w884.md](w884.md) | Field support on poor growth of strawberry and the pH of the root zone, Cheongju | T1 | 2026-12-25 | current |
| `W885` | [w885.md](w885.md) | Field support on physiological disorders of strawberry on coir, Hwaseong | T1 | 2026-12-25 | current |
| `W886` | [w886.md](w886.md) | Field support on foreign matter in a strawberry substrate, Cheongju | T1 | 2026-12-25 | current |
| `W887` | [w887.md](w887.md) | Field support on uneven growth by a substrate that does not take up water, Boryeong | T1 | 2026-12-25 | current |
| `W888` | [w888.md](w888.md) | Elevated hydroponic culture of strawberry: supply of the nutrient solution (video scenario) | T1 | 2026-12-25 | current |
| `W889` | [w889.md](w889.md) | Transplanting of strawberry and management of the field (video scenario) | T2 | 2026-12-25 | current |
| `W890` | [w890.md](w890.md) | Field support on the fall of the yield after the middle of the season on elevated beds, Paju | T1 | 2026-12-25 | current |
| `W891` | [w891.md](w891.md) | Work schedule of strawberry in forcing culture | T1 | 2026-12-25 | current |
| `W892` | [w892.md](w892.md) | Work schedule of strawberry in summer culture with ever-bearing cultivars | T1 | 2026-12-25 | current |
| `W893` | [w893.md](w893.md) | Techniques for quality strawberry production 2007 (teaching text) | T2 | 2026-12-25 | current |
| `W894` | [w894.md](w894.md) | Development of hydroponic culture of ever-bearing summer strawberry (test research report of 2010) | T2 | 2026-12-25 | current |
| `W895` | [w895.md](w895.md) | Hydroponic culture possibility and optimal solution strength of Pechika ever-bearing strawberry on highland in summer | T2 | 2026-12-25 | current |
| `W896` | [w896.md](w896.md) | Effects of crotalaria incorporation into soil as a green manure on growth of strawberry and inorganic soil nitrogen level | T2 | 2026-12-25 | current |
| `W897` | [w897.md](w897.md) | Guide to the support programs for agriculture, forestry, livestock and fisheries 2026 | T1 | 2026-12-25 | current |
| `W898` | [w898.md](w898.md) | Disinfection of coir substrate that saves money and prevents disease (press release) | T1 | 2026-12-25 | current |
| `W899` | [w899.md](w899.md) | A combined smart-farm model for single-span strawberry houses (page of an official video) | T1 | 2026-12-25 | current |
| `W900` | [w900.md](w900.md) | Consolidated maximum residue limits of pesticides in food, Singapore | T1 | 2026-12-25 | current |
| `W901` | [w901.md](w901.md) | Conditions for specific types of food for import: fresh fruits and vegetables, Singapore | T1 | 2026-12-25 | current |
| `W902` | [w902.md](w902.md) | Notification No. 460 of the Ministry of Public Health of Thailand on food containing pesticide residues, unofficial translation | T1 | 2026-12-25 | current |
| `W903` | [w903.md](w903.md) | Shipping fruit to Thailand this season: verify maximum residue limits (report TH2026-0013) | T1 | 2026-12-25 | current |
| `W904` | [w904.md](w904.md) | Standards for pesticide residue limits in foods, Taiwan | T1 | 2026-12-25 | current |
| `W905` | [w905.md](w905.md) | Plant import, Hong Kong | T1 | 2026-12-25 | current |
| `W906` | [w906.md](w906.md) | Hong Kong pesticide MRL database, all pesticides for strawberry | T1 | 2026-12-25 | current |
| `W907` | [w907.md](w907.md) | Electronic phytosanitary certificates now with Thailand and Chile, release of 2024-08 | T1 | 2026-12-25 | current |
| `W908` | [w908.md](w908.md) | Determination of the harvest date and ripening phase of Seolhyang strawberry | T2 | 2026-12-25 | current |
| `W909` | [w909.md](w909.md) | Development of an optimum cushioning packaging system of strawberry for domestic parcel delivery service | T2 | 2026-12-25 | current |
| `W910` | [w910.md](w910.md) | Fresh produce handling, sanitation, and safety measures: strawberry, raspberry, blackberry, and blueberry (FSHN0212) | T2 | 2026-12-25 | current |
| `W911` | [w911.md](w911.md) | Easy-to-find practical law: the returning farmer | T1 | 2026-12-25 | current |
| `W912` | [w912.md](w912.md) | Easy-to-find practical law: farmland, its use, conversion and lease | T1 | 2026-12-25 | current |
| `W913` | [w913.md](w913.md) | Easy-to-find practical law: facility standard of the instant sale manufacturing and processing business | T1 | 2026-12-25 | current |
| `W914` | [w914.md](w914.md) | Comparison of the physicochemical quality characteristics of strawberry jams by processing methods | T2 | 2026-12-25 | current |
| `W915` | [w915.md](w915.md) | Special period for putting farmland leases in order, release of 2026-05 | T1 | 2026-12-25 | current |
| `W916` | [w916.md](w916.md) | Fast control at the start of an occurrence to prevent damage by mites on cucumber | T1 | 2026-12-25 | current |
| `W917` | [w917.md](w917.md) | Two-spotted spider mites and cyclamen mites found in strawberries | T2 | 2026-12-25 | current |
| `W918` | [w918.md](w918.md) | Drip irrigation inspection checklist for agriculture | T2 | 2026-12-25 | current |
| `W919` | [w919.md](w919.md) | Occurrence of Fusarium wilt and twospotted spider mite under plastic mulched and non-plastic mulched bed in hydroponic culture of strawberry | T2 | 2026-12-25 | current |
| `W940` | [w940.md](w940.md) | Strategies for effective management of Botrytis and anthracnose fruit rot in strawberries | T2 | 2026-12-25 | current |
| `W941` | [w941.md](w941.md) | Control efficacy of gray mold on strawberry fruits by timing of chemical and microbial fungicide applications | T2 | 2026-12-25 | current |
| `W942` | [w942.md](w942.md) | Strawberry: comparison of five non-pesticide mildew control products on strawberry (project SF 113, final report 2011) | T2 | 2026-12-25 | current |
| `W943` | [w943.md](w943.md) | High efficacy and low risk of phytotoxicity of sulfur in the suppression of strawberry powdery mildew (abstract) | T2 | 2026-12-25 | current |
| `W944` | [w944.md](w944.md) | Two-spotted spider mite (pest information of Nongsaro, crop strawberry) | T1 | 2026-12-25 | current |
| `W945` | [w945.md](w945.md) | Control of the main diseases and pests of strawberry (video text of Nongsaro) | T1 | 2026-12-25 | current |
| `W946` | [w946.md](w946.md) | Managing thrips, tarnished plant bugs, and mites in strawberry fields | T2 | 2026-12-25 | current |
| `W947` | [w947.md](w947.md) | Environment-friendly control of major diseases at strawberry cultivation regions in Korea (abstract) | T2 | 2026-12-25 | current |
| `W948` | [w948.md](w948.md) | Cultivation management of summer-autumn strawberry | T2 | 2026-12-25 | current |
| `W949` | [w949.md](w949.md) | Measures against high temperature in the period of raising strawberry plants | T2 | 2026-12-25 | current |
| `W950` | [w950.md](w950.md) | The state of energy use in the agricultural sector | T2 | 2026-12-25 | current |
| `W951` | [w951.md](w951.md) | Analysis and monitoring of environmental parameters in a single-span greenhouse during strawberry cultivation | T2 | 2026-12-25 | current |
| `W952` | [w952.md](w952.md) | Effect of glazing configuration as an energy-saving strategy in naturally ventilated greenhouses for strawberry cultivation | T2 | 2026-12-25 | current |
| `W953` | [w953.md](w953.md) | Flower bud differentiation of strawberry considered from the temperature of the medium | T2 | 2026-12-25 | current |
| `W956` | [w956.md](w956.md) | Drought Tip: Managing Salts by Leaching (ANR Publication 8550) | T2 | 2026-12-25 | current |
| `W957` | [w957.md](w957.md) | Water quality for agriculture, chapter 2: salinity problems (Irrigation and Drainage Paper 29, revision 1) | T1 | 2026-12-25 | current |
| `W958` | [w958.md](w958.md) | Effect of the day and night temperature and the amount of fertilizer in the nursery on the flower bud differentiation of the strawberry 'Saga i9' | T2 | 2026-12-25 | current |
| `W959` | [w959.md](w959.md) | Amount of fertilizer nitrogen in the night-cooled nursery of the strawberry 'Ibara Kiss' | T2 | 2026-12-25 | current |
| `W960` | [w960.md](w960.md) | Conditions of occurrence and measures for the poorly colored fruit of the strawberry 'Yubeni' | T2 | 2026-12-25 | current |
| `W961` | [w961.md](w961.md) | Effects of drip irrigation with fertilizer and of hot water soil sterilization on strawberry under no-tillage | T2 | 2026-12-25 | current |
| `W964` | [w964.md](w964.md) | Effects of low-temperature treatment at the nursery stage on flower bud differentiation and fruit yield of the strawberry Seolhyang | T2 | 2026-12-25 | current |
| `W965` | [w965.md](w965.md) | A study on the induction and acceleration of flower bud differentiation of the strawberry Seolhyang | T2 | 2026-12-25 | current |
| `W966` | [w966.md](w966.md) | Influence of calcium fertilization on the growth and physiological disorders of mother plants and on the occurrence of daughter plants in the propagation of the strawberry Seolhyang through soil cultivation | T2 | 2026-12-25 | current |
| `W967` | [w967.md](w967.md) | Kuemsil strawberry, the success story of Gyeongsangnam-do with 40 billion won of exports a year | T3 | 2026-12-25 | current |
| `W972` | [w972.md](w972.md) | Characteristics of flower-bud differentiation and its development of various strawberry cultivars in the cultivation regions | T2 | 2026-12-25 | current |
| `W973` | [w973.md](w973.md) | Strawberry, chapter 1 of the practical education text for new-year farmers (vegetables and field crops) | T2 | 2026-12-25 | current |
| `W974` | [w974.md](w974.md) | AgriMet crop coefficients: strawberries | T1 | 2026-12-25 | current |
| `W975` | [w975.md](w975.md) | Living mulches, rolled cover crops, and plastic mulch: effects on soil properties, weed suppression, and yield in organic strawberry systems | T2 | 2026-12-25 | current |
| `W976` | [w976.md](w976.md) | CIR1141, Fertilization of strawberries in Florida | T2 | 2026-12-25 | current |
| `W977` | [w977.md](w977.md) | Strawberry, in Guidance on the core cultivation techniques of 135 main crops, fruit vegetables part II | T2 | 2026-12-25 | current |
| `W978` | [w978.md](w978.md) | Answer of the provincial extension service to a question on growing strawberry in the open field of Jeju | T2 | 2026-12-25 | current |
| `W979` | [w979.md](w979.md) | Hydromulches offer yield protection comparable to plastic mulch in organic strawberry production | T2 | 2026-12-25 | current |
| `W980` | [w980.md](w980.md) | Consumption behaviour and marketing strategy for environment-friendly agricultural products | T2 | 2026-12-25 | current |
| `W981` | [w981.md](w981.md) | Postharvest lab research targets strawberry and blueberry fruit quality and shelf life | T2 | 2026-12-25 | current |
| `W982` | [w982.md](w982.md) | Ultra-niche crop series: plasticulture strawberries postharvest handling and food safety, fact sheet FS1258 | T2 | 2026-12-25 | current |
| `W983` | [w983.md](w983.md) | Postharvest physico-chemical quality of strawberry fruit cultivar No. 72 | T2 | 2026-12-25 | current |
| `W984` | [w984.md](w984.md) | Forced-air cooling systems for post-harvest fresh fruits and vegetables, factsheet 24-031 | T1 | 2026-12-25 | current |
| `W985` | [w985.md](w985.md) | Combined effects of 1-MCP and modified atmosphere packaging on flavor quality and volatile profile of cold-stored strawberries | T2 | 2026-12-25 | current |
| `W986` | [w986.md](w986.md) | The strawberry crop is good and the price keeps falling | T1 | 2026-12-25 | current |
| `W987` | [w987.md](w987.md) | The crop of strawberry and citrus is good, and rising shipment points to a stable price | T1 | 2026-12-25 | current |
| `W988` | [w988.md](w988.md) | Misshapen strawberry fruits, cold damage and frost injury | T2 | 2026-12-25 | current |
| `W989` | [w989.md](w989.md) | Strawberries: fruit is deformed, very small, or nubby at the tips | T2 | 2026-12-25 | current |
| `W990` | [w990.md](w990.md) | Field observation report on emerging and recurrent plant diseases in Korea, 2025 | T2 | 2026-12-25 | current |
| `W991` | [w991.md](w991.md) | Resistance analysis of cultivars and occurrence survey of Fusarium wilt on strawberry | T2 | 2026-12-25 | current |
<!-- /generated -->
