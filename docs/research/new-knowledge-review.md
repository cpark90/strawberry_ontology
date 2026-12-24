# Review of the new knowledge: open problems

The reviewers of the surveys of 2026-12-25 fetched each source again, corrected the units and left the points below open. A settled
point is removed from this record; one that concerns the content of a unit moves to `ontology/open-items.md`.

## Batch `propagation`

- statements_checked is the number of ground rows of W140 to W159 after the corrections, each compared with its source and with the statements that cite it; the 14 units hold 439 citations of these rows.
- The sources were downloaded with curl and read as extracted text, not with the web fetch tool, which returns a model's answer and not the exact wording. The pages of W147 that the units cite were read as page images.
- The Korean abstract of W151 (W151.q05) reads as if the labor of removing hull belonged to the August dates, while its results say July. The unit follows the results, and ontology/sources/w151.md names the ambiguity.
- Other units also cite sources W140 to W159, for example tissue-culture and disease-free units under ontology/knowledge/propagation and two units under ontology/knowledge/ipm. They are not in this batch and were not checked.
- Only `kb.py validate` and `kb.py ground` were run; `./harness/scripts/check.sh` was not run.

## Batch `cultivars`

- statements_checked (562) is the count of ground-id citations in the 15 units after correction, not a hand count of sentences; the units rest on 252 ground rows
- Sources were downloaded with curl, not the web fetch tool, so that the wording could be compared exactly; a few rows from two-column PDFs (W127, W128, W131) and rows with symbols the page garbles (W129) matched only in parts and were checked by eye
- The rows and corrections I added were written by me and were not checked by a second reviewer
- ontology/knowledge/cultivars/README.md is outside the batch: its table lists only Seolhyang and it names PDF1 as the only source
- Only abstracts were available for W126 (Arihyang) and W129 (Jukhyang), so fruit weight, firmness, soluble solids and yield of Arihyang and firmness of Jukhyang stay undetermined
- The points of care for Daewang in W128 (nursery, base fertilizer, day and night temperatures) are readable and not yet rendered in daewang.md
- The registration numbers of Jangha (6386, 2016) and Miha (9233, 2022) stand in W130 and W131 and are not rendered in summer-cultivars.md
- I ran kb.py validate and kb.py ground, both OK; I did not run harness/scripts/check.sh or kb.py index

## Batch `botany`

- Method: the 20 sources were downloaded again with curl instead of the web fetch tool, which returns a model's summary and cannot confirm exact wording. The ground records were compared with the text by script, ignoring case, spaces and punctuation. Ten rows of W101 did not match by script because citation tooltips break the page text; they were checked by reading.
- statements_checked counts groups of citations in the 14 units, not sentences.
- Contradictions inside W103, W104, W116 and W117 are stated in the units and cannot be settled from these sources.
- Only the English abstract of W119 (Yotsuboshi) is read; its Japanese full text was not opened.
- The result tables of W106 and the figures of the papers are not rendered; W109 also gives germination percentages by temperature that no unit holds.
- kb.py validate and kb.py ground pass; ./harness/scripts/check.sh was not run.

## Batch `cropping-and-soil`

- One web page stands under several source units: W143, W162, W181 and W323 are the same 2024 leaflet, and W108, W164 and W324 are the same cold-season page. They must count as one source each when confidence is derived; merging them is outside this batch.
- W167 rests on its abstract only, because the article PDF is a scan without a text layer.
- W175, W176 and W177 were searched and read at the cited parts, not read whole again.
- The 2011 manual (W170, task 6) also gives forcing-culture values that no unit renders: planting 10 to 15 September, 30 to 50 % shade for two weeks, harvest at about 25 °C by day and 5 to 6 °C at night.
- The full check `./harness/scripts/check.sh` was not run; `kb.py validate` on the batch files and `kb.py ground` both passed.

## Batch `hydroponics`

- statements_checked is the number of numbered items and table rows in the 12 units, counted with grep; it includes table header rows and leaves out summary sentences and Limits bullets.
- W199 still rests on its abstract; the PDF of the full text was not tried again in this verification.
- W185 contradicts itself: its text says the timer had a lower water use efficiency than the radiation treatments, but its table gives 19.8 for the timer and 19.0 for 150 J/cm2. The unit follows the table and does not mention the contradiction.
- The Korean label file of the batch was not checked.

## Batch `biological-control`

- All 20 source URLs loaded, and every ground row was matched against the fetched text except W230.q03, which a figure caption splits in the PDF text; it was read by eye and stands in the source.
- statements_checked is a count of the citation groups in the 14 units after correction, not of single sentences.
- W226 (UV-C, Florida) and W232 (Jeonnam trial) still rest on abstracts only; the full texts were not read, as their units state.
- The attached table of W235 loads at https://psis.rda.go.kr/nongTemp/etmcs04.pdf; the source unit names only the file, not this address.
- The W107 page refers to a list of pesticide safe release days for bumblebees that no batch source holds; it is a candidate for a further source.
- Only kb.py validate and kb.py ground were run, and both pass; the full check.sh was not run.

## Batch `certification`

- statements_checked is the number of ground rows of W200 to W219 after correction. Each row was matched by script, ignoring spaces, against the text fetched again on 2026-12-25, and the unit statements were read against these rows.
- W219: the EUR-Lex URL returned an empty page; the same Official Journal text was read from the Publications Office of the European Union. The limits of the unit were therefore not changed.
- W217: only the abstract is readable; the full text is a scanned image. W214: only the abstract grounds its unit.
- W210: the file states neither the number nor the date of the notice, so its version stays unidentified.
- No source read states how the growing period of a strawberry crop set with transplants is counted for certification, or in which class of crop strawberry falls.
- Only kb.py validate was run to a verdict; check.sh was not run, and the units stay at draft.

## Batch `harvest-postharvest`

- All 16 sources were fetched again with curl and read as extracted text, not with the web fetch tool, because the check of exact wording needs the full text. W244 was read from the same Internet Archive copy the author used; the site of the commission was not requested again.
- ontology/knowledge/postharvest/usda-and-unece-standards.md: the region facet [us, all] uses 'all' for the UNECE standard. The vocabulary has no value for an international standard, so it was left as it is.
- Appendix 2 (package dimensions) and appendix 4 (marking) of the Korean notice W241 were not read for the strawberry; the unit states this in its Limits.
- statements_checked counts the citation groups in the text and tables of the units after the corrections, not separate sentences.

## Batch `distribution`

- The statements that cite W249 and W211, source units outside this batch, were compared with their ground records only; those two sources were not fetched again.
- `python3 tools/kb.py index --check` fails: a generated block in ontology/sources/README.md is stale. That file is outside this batch and was not changed; `python3 tools/kb.py index` renews it.
- The eight korea.kr releases (W264 to W268, W270, W271, W273) hold no body text at their cited URL as plain HTML. They were read from the PDF attachments of the same pages, and every quote stands there.
- The channel shares of W261.q02 stand only in an image; they were compared with the rendered page 354 and agree. The ground record is a transcription and no text line of the source.
- statements_checked counts the citation groups in the bodies of the 14 units after the corrections; a table row counts as one.

## Batch `environment-second-sources`

- statements_checked is the number of distinct unit-to-ground-id citations after the corrections (352 over 248 ground rows), not a count of sentences.
- The ground quotes were matched by script against the fetched text. Quotes that did not match because of page breaks, columns or lost Greek letters and signs were compared by reading. W332.q16 is a table row flattened to one line, like the existing W325.q04.
- Figures and most article tables were not read, as the source units already state.
- W333 contradicts itself: its abstract says the accumulated yield of the second season was larger, and its results give 462.9 g against 464.6 g per plant. The unit states the numbers of the results but does not name the contradiction in Limits.
- Only kb.py validate and kb.py ground were run, and both passed; the full check.sh was not run.

## Batch `market`

- statements_checked (389) is a script count of cited table rows and cited sentences in the 14 units, not a hand count. The wording of every ground record was matched against the refetched source; the English statements were compared with the records by reading.
- ontology/sources/w285.md and w287.md: the listed URL is only the landing page. The W285 data stand in a PDF linked from it, and the W287 item list (q07, q08) stands on the same address with action=itemList; both were fetched and match.
- No source reconciles these conflicts, which stand side by side in the units: hydroponic share near 2020 (about 10 percent against about 36 percent in 2021), and yield and production of crop year 2023/24 in the 2025 and 2026 outlooks.
- The whole harness/scripts/check.sh was not run; only kb.py validate, kb.py ground and the market part of kb.py index --check were run, and none reported a problem.

## Batch `diseases-pests-additions`

- Bacterial wilt (Ralstonia solanacearum) has no unit; it needs a source outside W300 to W319.
- Only abstracts are held for W304, W312, W313, W315 and W318; the coefficients of the gray mold infection model are not available.
- In the units on gray mold and powdery mildew epidemiology, single table rows cite the Korean handbook (PDF1) while the facet region stays us; the reviewer who confirms the units can decide whether to add kr.
- The materials registered in Korea against Fusarium wilt rest on a 2024 review (W317), not on the register of the Rural Development Administration.
- The sources were fetched with curl rather than the web fetch tool, to compare the wording exactly. All 20 sources were reached. The ground rows match the fetched text, except the rows that join table cells (W301.q34, q53, q69; W317.q09, q24, q25, q28), whose cells were checked against the tables. The W301.q53 cells follow an order slightly different from the page.
- validate passed on all 38 files and kb.py ground returned OK for the repository; check.sh was not run.

## Batch `disease-free-system`

- All 20 sources were fetched again, W370 only after several HTTP 503 answers. The files were downloaded and compared directly rather than through the web fetch tool, which was tried once, on W370, and got a 503. Quotes from scans or mixed columns (W364, W365, W366, W373) were compared by eye.
- W378 now holds ground rows from the amending directive 2020/177 (CELEX 32020L0177), named in their locators. A source unit of its own is cleaner but needs a free id outside this batch. Amendments after 2020 were not read.
- ontology/knowledge/propagation/certified-plants.md still says that no source read gives the Korean stages, the viruses found in Korea or a Korean statute. The new units now cover this in part; its owner has to update the sentence. The file was not edited.
- No text read states whether a seller of strawberry runner plants registers as a seed business, or whether a ministerial notice adds strawberry to the disease-free certification. The Korea Seed and Variety Service is the authority to ask.
- The index of ontology/knowledge/propagation/ needs regenerating.
- The full check.sh was not run. `kb.py ground` reports one failure outside this batch: W310.q02 in reference/ground/W310.tsv is cited by no unit.
- Units of another batch (tissue-culture-*) appeared in the same directory during this check; apart from one quick text search on virus rates and renewal, they were not compared with this batch for conflicts.

## Batch `tissue-culture`

- statements_checked is the number of distinct ground records of W340 to W359 after the corrections; all are cited. Quotes were matched by script against freshly fetched text, and those of W354 and W355 (Japanese scans) and those broken by columns, pages or line numbers were compared by eye.
- All 20 URLs loaded again with a command-line download, not with the web fetch tool. W353, W357 and W359 are available as abstracts only, and the bodies of the tables of W349, W350 and W356 were not in the fetched text.
- W352 is a preprint read from a copy on another host. Its percentages do not match its counts, and its peer-reviewed version (10.1007/s42161-023-01570-3) was not compared.
- The records of W159 and W366, which belong to other batches, were read in the ground files only and not fetched again.
- The full check.sh was not run; kb.py validate and kb.py ground print OK. The generated index of the propagation directory was not refreshed. The units stay at status draft.

## Batch `japan-cropping-types`

- check.sh was not run, and the README index of ontology/knowledge/cropping-systems was not touched, so its generated table may need regeneration.
- kb.py ground reports no failure for W380 to W399; it still fails on records of other batches seen in the output, W420 and W421, which no unit cites yet.
- I read page images for W391 and W395 in full, for W393 pages 105, 109 and 110, and for W394 pages 55, 59 and 60. The other pages of W393 and W394, and all other sources, were checked by their text layer only.
- The Korean names of the ten units in the label file are the author's own wording and were not checked against a Korean source.
- I did not compare these units systematically with the existing Korean units for conflicts; no such comparison is recorded in the units.
- W383, W388, W390, W392 and W397 print no date of publication, so their source units keep published: undetermined.

## Batch `japan-methods`

- statements_checked counts the distinct ground ids cited by the 10 units: 352 of W400 to W419 and 31 of Korean sources.
- The 31 Korean ground ids cited by the comparison unit were compared with their ground records only; their 11 sources are not in this batch and were not fetched again.
- All 20 Japanese sources loaded and their records were compared with the text by script. Rows that did not match by script were looked up in the text, except W416.q05 to q08 and W418.q22, which were confirmed on the page image.
- Nine ground rows were added (W400.q16, W404.q29, W404.q30, W411.q30 to q32, W418.q33, W418.q34, W419.q23). I wrote these and the statements on them, so a further reviewer should confirm them.
- The Shizuoka unit and the existing unit japan-cropping-super-forcing.md hold the same 2022 trial of Kirapika from two documents (W404 and W383). The values compared agree; the overlap remains.
- The cultivar facet stays undetermined because no cultivar unit exists for Tochiotome, Benihoppe, Kirapika, Amaou, Yubeni, Yumenoka, Tochiaika or Natsuotome.
- kb.py validate and kb.py ground pass. check.sh was not run and the README indexes were not regenerated. The units stay draft.

## Batch `netherlands-cropping-systems`

- Four documents have two source units each, because the batch netherlands-method registered the same URLs: edepot 648400 (W422), 690328 (W423), 675277 (W424) and Kas als Energiebron 23001 (W425) also stand among W436, W437, W443 and W448. The orchestrator decides on a merge; those files are outside this batch.
- W431, W433 and W434 were checked against the abstracts on the publisher's pages only; the full texts were not read.
- statements_checked is the number of ground records compared with their sources (160 after the edits). Every PDF quote was matched on its named page, and the CBS figures were compared with the open-data tables. The figures drawn in the PDFs were not read.
- kb.py validate and kb.py ground returned OK. harness/scripts/check.sh and kb.py index were not run, and all nine units remain draft.

## Batch `netherlands-methods`

- Duplicate source units: W436, W437, W443 and W448 describe the same documents as W423, W425, W424 and W422 of the netherlands-cropping batch. This splits their ground records and can count one report as two sources; a merge touches files outside this batch.
- Content overlaps with the netherlands-cropping-* units (through-crop calendar and yields, low-chill crop, everbearing yields by substrate). No contradiction was seen in the parts read, but the last part of that comparison was not exhaustive, and those units do not link back.
- W440 dates the start of the Favori crop to 2019-08-29, while its bee observations belong to the crop of winter 2020 to 2021. The lighting and pollination units use both dates as printed, and neither names the mismatch in its Limits.
- W435 states the start of the 12-hour day as April 16 on p. 10 and as halfway through week 14 on p. 11; the lighting unit uses April 16 and does not name the difference.
- The full paper behind the Belgian abstract W441 is behind a payment, so the tipburn section rests on the abstract alone; its unit says so.
- python3 tools/kb.py validate on the 25 files, kb.py ground and kb.py index --check passed. harness/scripts/check.sh was not run, and the units stay at draft.
