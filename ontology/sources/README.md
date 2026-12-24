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
<!-- /generated -->
