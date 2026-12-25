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

## Batch `root-zone-second`

- One FAIL is left: ontology/sources/w499.md and ontology/sources/w450.md hold the same URL and must name one family. w499.md now has `family: W450`; w450.md needs the line `family: W450` in its head. W450 belongs to the batch nutrients-second, so I did not edit it. Merging W499 into W450 is the cleaner alternative.
- All other files of the batch validate; `kb.py ground` and `graded.py check` pass. `kb.py confidence --write` ran and raised salt-injury.md from low to moderate; it can also have touched units of other batches. harness/scripts/check.sh was not run.
- Whether the Korean soil EC values of W496 (mean 2.28, optimum below 1.2 dS/m) already hold the factor of 5 stays undetermined; the analysis manual of 2000 was not reached.
- W503 and W506 are read by abstract only, as their full texts are a scan and a paid document.
- The Korean standard fertilizer amounts stand at second hand (W497, tier T3).
- The manifest root-zone-second.json still lists W498 and W499 as T1; the source units now say T2.
- The index ontology/knowledge/substrate/README.md is not regenerated; `python3 tools/kb.py index` does it.

## Batch `nutrients-second`

- All 20 source URLs loaded again. W452, W462, W465 and W469 are still read as abstracts only.
- ontology/knowledge/nutrients/README.md does not list the five new units; it is outside the files of this batch.
- kb.py validate, kb.py ground and graded.py check pass for the whole repository. check.sh and kb.py index were not run.
- `agreement` moves no grade yet: every unit stays at `moderate` while it is a draft. On confirmation the eleven units with `agreement` can rise to `high`. PDF2 and PDF3 carry no `family`, but no agreement rests on that pair alone.
- The agreement of NUT_CU is the weakest: the California harvest range of W451 (2.6 to 4.9 ppm) begins below 3 ppm. The reviewer who confirms the unit has to judge it again.
- Open conflicts named in the units: N concentration for best growth, cation uptake under ammonium, leaf position of Mo deficiency, night humidity and tipburn, reliability of petiole nitrate, the B range of Keumhyang, Mn under rising P, and Cu within W463.

## Batch `physiological-second`

- No agreement was set for hard-fruit, chlorosis-chem, growth-arrest, leaf-curl, root-disorder, albinism, fruit-cracking, bronzing, phyllody and fasciation: their central statement rests on one source, or the second source speaks only to a side point.
- The agreement of poor-color rests on matching the Korean mottled fruit of PDF1 p50 with the Japanese disorder by symptom and cause; Limits of the unit marks the match as unverified.
- W472, W478, W481 and W483 were read as abstracts only. Albinism and fruit-cracking and most of bronzing rest on the review W470, whose primary studies were not read.
- Some quotes match the extracted text only in pieces, because of two-column layout, table cells or OCR damage. They were compared with the split text or the page image: W170 pages 5, 8, 9 and 12, W477 p70 and W488 p153.
- W485 and W489 give the URL of one page only, while the records come from several pages of the same site. All cited pages loaded; only the locator names them.
- ontology/knowledge/physiological/README.md was outside this batch; python3 tools/kb.py index has to be run for its tables to list the 8 new units.
- reference/ground/W333.tsv row W333.q10, older than this batch, holds 311 characters against the limit of 300; it was left unchanged.
- python3 tools/kb.py confidence --write ran over the whole knowledge base; git status lists no additional changed file. All files of the batch now hold moderate. harness/scripts/check.sh was not run.

## Batch `d19-diseases-root-crown`

- W570 and W572 were checked as abstracts and W571 through the PubMed E-utilities record; the PubMed page itself answered with status 203
- W565 head URL is the guideline index; the text stands in the chapter pages below it
- Index tables and ontology/ko/labels.tsv not regenerated or edited
- kb.py confidence --write ran over the whole knowledge base while other batches were working
- W485 and W566 repeat the same NC State statements in black-root-rot; both citations are kept
- No bacterial wilt unit existed at review time, so the differential unit does not link one

## Batch `d19-control-systems`

- The Reading sections of ontology/sources/w196.md and w326.md do not name the newly rendered rows (W196.q06 to q11, W326.q08 to q12); left unedited because the files are outside this batch
- The KS standards are cited only through the paper W520; their own texts were not read
- W521 measures at 2, 5 and 7 m of the width and recommends 2 and 8 m; the source does not explain it, and the unit names it in Limits
- Ground W520.q32 spans a page break in the PDF, so an automatic text match fails; it was confirmed by reading both parts
- kb.py confidence --write runs over the whole ontology, so it can also have stored grades in files of other batches
- kb.py ground and validate pass; check.sh and kb.py index were not run, and the unit table of control/README.md is still empty

## Batch `d19-control-methods`

- All 14 new sources and W172 were fetched again and every new ground row was found in them; statements on earlier registered sources were compared with their stored ground rows, not refetched
- W541, W542, W543 and W544 rest on abstracts and W540 on the thesis summary; no full text was compared
- Set-point hours of W536 and the curves of W535 were checked against the page images and stay rounded readings
- No source gives an order of priority between devices, a proportional band width in °C or a strawberry trial of temperature integration
- Units on heating, screens and ventilation mix strawberry programs with values from other crops; `indirect` was left unset there and the limits name it
- The generated table of ontology/knowledge/control/README.md is empty; `kb.py index` and `check.sh` were not run
- `kb.py confidence --write` works on the whole knowledge base, so it can also have written grades of files outside this batch

## Batch `d19-control-algorithms`

- ontology/sources/w548.md still fails validate: ontology/sources/w525.md holds the same URL and needs the line 'family: F-W525'; it belongs to the batch on control systems and was not edited
- W548 and W525 double each other; merging them into one source unit is the cleaner end state
- The other 28 files of the batch pass validate, and kb.py ground reports no problem for the whole base
- kb.py confidence --write acts on the whole base, so it can also have stored derived grades in units of other batches
- The index in ontology/knowledge/control/README.md was not regenerated; run kb.py index after the batches finish
- No agreement was set: no central statement of a unit is stated alike by two independent sources
- Figures were not compared, and W555 was checked by its cited passages and tables rather than read whole

## Batch `d19-diseases-leaf-fruit`

- Every file of this batch and kb.py ground pass; the full validate has 1 FAIL in another batch: w548.md and w525.md share a URL without a family
- kb.py index --check reports stale generated blocks, including ontology/sources/README.md; index was not run
- The hand-written table of diseases/README.md does not list leaf-spot-differential or other later units
- PDF1's independence is assumed for the two agreements that use it; its publisher is undetermined
- W464 gained row q12; it is a shared ground record
- Older two-column rows (W364.q02, q05-q13; W464.q08) do not match by automated text extraction; key wording was seen in layout text only in part
- gray-mold and powdery-mildew exceed the 150-line target
- Labels for the new rows are unchanged; no new ids of units or sources were added

## Batch `d19-pests-field`

- Whole-repository validate has 1 FAIL outside this batch: w548.md and w525.md share a URL without one family
- flower-weevil: derived 'moderate' comes partly from W613 on another species; no 'indirect' value fits species
- Pests README, ko labels and the kb index are not updated; check.sh not run
- No Korean source for symphylans, earwigs, birds or mammals on strawberry; no Korean action thresholds
- confidence --write was run repository-wide as instructed and may have touched heads of other batches

## Batch `d19-pests-greenhouse`

- pests/README.md (outside this batch's files) does not list broad-mite or lesser-strawberry-aphid and still says every unit rests on PDF1
- kb index --check reports stale generated blocks, among them ontology/sources/README.md; not written here because other batches share them
- W600 reading now also covers the AHDB series main page, which has no source unit of its own
- Some Korean PDF rows match only after column and line breaks are read by eye; kb ground passes
- W599 publication year rests on the server upload path; its mortality figures were not read
- No Korean action threshold for mite, aphid, thrips or whitefly on greenhouse strawberry was found by the author

## Batch `d19-environment`

- All 14 new sources (W618 to W631) loaded again and their rows stand in them; five rows of W619 and W620 differ from the PDF text only in the spacing and form of the degree sign
- The 32 reused sources were compared through their stored ground rows only and were not fetched again
- The 13 targets-* and control-* units are unchanged from the snapshot and were not checked again
- statements_checked counts groups of ground ids on new or changed lines, so a sentence or table row with several groups counts more than once
- W333 cites the Rural Development Administration for its flower induction values, and the publisher of PDF1 is undetermined; their independence rests on no known link
- W147 agrees with PDF1 nearly point by point and a shared origin is undetermined, so no agreement was set on that pair
- W618, W620 and W631 share one author and carry no family; they were not used as a pair for agreement
- W625: the gain in fruit number of Seolhyang (7.7 to 12.5) is not significant in its table; the unit says so
- confidence --write ran over the whole knowledge base as asked, so heads of units outside this batch can have changed
- check.sh was not run; validate, ground and index --check pass on the whole knowledge base

## Batch `d19-diagnosis-method`

- check.sh fails at kb-graph on a file of another batch: w548.md and w525.md share a URL without one family
- All new rows were found in the refetched sources (W632 to W645, W485.q26 to q40); older sources cited here (such as W183, W187, W300, W455) were compared with their stored ground rows only, not refetched
- The six new units are not yet in ontology/ko/labels.tsv; their rows stand in the label file of the batch
- No Korean instruction for a strawberry disease sample was found by the author; the unit rests on clinics in the United States
- Most second sources speak of plants in general or of field crops in the United States; each unit says so in Limits
- Units with an agreement stay at moderate until they are confirmed; growth-stage-ranking (low) and ethylene-equipment (very-low) were not extended
- W485 also carries rows q33 to q39 cited by physiological/wind-and-hail-damage.md; they were found in the refetched source, but that unit was not reviewed here

## Batch `d19-cultivars`

- Side effect outside the batch: I ran `kb.py index --help`; the tool ignores --help and rewrote the generated tables of ontology/sources/README.md and nine domain README files
- For nine of those ten files, text outside the generated blocks equals the snapshot; control/README.md has no snapshot to compare; I did not revert them, and the index has to run again after the last batch
- `kb.py confidence --write` ran over the whole knowledge base as the task orders, so it can have set grades in units of other batches
- The whole-base validate still fails on one file of another batch: w548.md and w525.md share a URL without one common family
- cultivars/README.md has a handwritten table that lists only Seolhyang and no generated block, so the 13 new units and most earlier ones are missing; not changed
- That Tochiaika is the trade name of Tochigi i37 go rests on a pamphlet without a source unit; the Limits of the unit say so
- Highberry rests on an abstract at AGRIS only; the figures of W646 were not checked
- Quotes were matched by script against fresh downloads of all 18 sources; all new rows were found; statements were compared with their rows, with source context read for doubtful ones only
- statements_checked and corrections_count are estimates from the citations and the edits, not exact counts
- W647, W648, W649 with W130 and W131 come from one institute but share no family; they must not be paired under `agreement`
- check.sh was not run

## Batch `d19-propagation`

- kb.py index not run and no README edited, so the propagation index may lack the 5 new units; check.sh not run
- Many Korean quotes do not match contiguously in pdftotext output because of the two-column layout; compared as fragments, not by page image
- W106, W412 and W414 are older sources; only the statements and rows used by this batch were rechecked
- kb.py confidence --write was run as instructed; it recomputes grades across the whole ontology

## Batch `d19-physiology`

- The Reading sections of w485.md and w147.md do not name the hail, wind and nursery-flooding pages now cited; left unedited as shared with other batches
- The hand-written table in ontology/knowledge/physiological/README.md does not list the 6 new units, and kb.py index was not run
- PHY_FLOODING_INJURY_OF_SEEDLINGS: W147 and W736 both come from the Rural Development Administration, so no agreement was set
- Flooding survival at 12 and 24 hours is read by eye from a chart; the image was checked and the values of about 60% and 80% fit
- W732 also says that unvented gas burners are not to be used for greenhouse vegetables; the gas unit does not hold this yet
- The W485 wind page also advises sanitation, a gray mold spray and small-grain wind breaks; the wind unit does not hold these yet
- kb.py confidence --write runs over the whole knowledge base, so it can have updated grades outside this batch
- tools/graded.py check was not run, because this batch changed no diagnosis; check.sh was not run

## Batch `d19-botany`

- W663 water: the ground row says 90.95 g (the API the author read); the portal endpoint shows 91.0; all other values match.
- W660-W672 table-row quotes join cells with semicolons and drop footnote marks; values match the tables but the strings are not contiguous.
- botany/README.md index shows as changed against the snapshot; kb.py index --check and check.sh were not run.
- W671 was read as its abstract only.
- Some botany units set system, practice or cropping_type to [all] although their trials cover one system; left as is.
- kb.py confidence --write ran over the whole knowledge base, as instructed; it can touch files of other batches.

## Batch `d19-nutrition-rootzone`

- statements_checked is the number of ground rows of W716 to W729 (6 of them added here); W721.q03, W728.q03 and W728.q07 cross a page or column break and were matched by eye
- Older sources cited in the batch (W180 to W644, PDF2, PDF3) were compared with their stored ground rows or text and not fetched again
- One full validate run failed on w548.md (same URL as w525.md, another batch); the next full run passed without a change from this batch
- Korean labels of the new units and sources were not checked
- check.sh was not run; no diagnosis was changed in this batch, so graded.py check was not run

## Batch `d19-soil-field-summer`

- The last whole-base run of kb.py validate shows one FAIL outside this batch: w548.md and w525.md hold the same URL and need one family; no line names a file of this batch, and kb.py ground passes
- The README index tables were not regenerated; kb.py index is still to run for the six new units
- W706.q11 spans a page break in the PDF, so the script does not match it; it was confirmed by eye
- No agreement set for the other 12 units: their central statement rests on one source, or the second source shares its agency, authors or series
- W705 is undated and may predate Notice 2025-108; W710 (2006) and W711 (2010) are old model-farm studies
- Sprinkler rotation (W175 at least 30 seconds, W714 at least one turn a minute) is a weak conflict: the wording of W175 is ambiguous; both stand side by side

## Batch `d19-hydroponics`

- statements_checked counts the new ground rows; each was matched against a fresh download of its source, and the statements citing them were read against the quotes
- ontology/knowledge/cropping-systems/README.md is stale after the title change of the vertical farm unit; run python3 tools/kb.py index (not run here, it writes files of other batches)
- The last whole-base kb.py validate reports one problem outside this batch: w548.md and w525.md share a URL without a common family
- NUT_NUTRIENT_SOLUTION_CALCULATION of another batch overlaps in topic (ppm, tomato, Arizona) with the calculation unit here (mmol/L, strawberry, Dutch); this side names the split, the other unit has no link back
- W691 prints strawberry targets equal to those of W188 for the main ions; the two are not independent, and no family field marks this
- W691 is tier T3 and alone carries the strawberry tank weights, the correction levels and the tank pH rules
- kb.py confidence --write ran over the whole base as instructed; the full check.sh was not run
- The corrected label title stands in (work directory of the session, not kept)

## Batch `d19-trade-economics`

- No agreement set: the 72.0 million dollar export value of 2025 stands in W795 and W272, but both are government figures and not independent
- The fit of the foreign-worker schemes to the strawberry season remains an inference of the author, marked as such in the limits
- W790 text loses syllables in the PDF, so rows q02, q03 and q05 hold fragments; their numbers match the PDF text and the formula
- kb index --check fails on ontology/knowledge/cropping-systems/README.md, which is not in this batch; it needs python3 tools/kb.py index
- check.sh was not run; only validate, ground, confidence and index --check were run
- kb.py confidence --write runs over the whole ontology, so it may have touched grades outside this batch

## Batch `d19-bacterial-wilt`

- The bacterial wilt topic is skipped and not done: no bacterial-wilt*.md unit exists and the manifest is empty, so there was nothing to verify or validate (false means not run, not failed)
- ontology/knowledge/diagnosis-method/nutrient-vs-disease/wilting-differential.md:74 says bacterial wilt has its own unit in the domain diseases; no such unit exists, and the line needs correction by the owner of that file
- No W510-W519 id is referenced under ontology/ or reference/; the withdrawn drafts remain unread in (work directory of the session, not kept)
- python3 tools/kb.py ground passed (1347 documents); confidence --write was not run because this batch has no files

## Batch `d19-ipm`

- ipm/README.md has a hand-written unit list that names only two units; the new and earlier added units are not listed (not edited).
- kb.py index --check fails on cropping-systems/README.md (stale generated block), which belongs to another batch.
- kb.py confidence --write was run as tasked and rewrites derived grades repository-wide.
- W744.q10 is split across two columns of the PDF, so a plain text search does not match it; it was checked by eye against the layout text.
- W147 rows q60-q65 are new against the snapshot but are not cited by this batch and were not reviewed here; kb ground passes.
- No source gives a Korean registration for CO2, steam or hot water transplant treatment, a greenhouse spray volume, or a Korean cost comparison in income terms.
- check.sh was not run.

## Batch `d19-certification-farm-practice`

- No agreement set: no two independent sources state the central statement of a unit; W762 and W766 both report the same national low-carbon scheme
- MKT_BUSINESS_RISKS still says crop insurance was not read, although CERT_CROP_DISASTER_INSURANCE now exists; file outside this batch
- kb.py index --check fails on ontology/knowledge/cropping-systems/README.md (stale block), outside this batch; the certification index is current
- Yield column of W758 (20,874 to 22,895 kg per 10 a) stays unexplained; its efficiency values rest on it and are flagged in the unit
- Direct payment rates come from the 2025 budget proposal; the guidelines for 2025 and 2026 with the rates in force were not read
- Soil and river water limits rest on copies by a district and a city; the statutes themselves were not read
- kb.py confidence --write ran over the whole ontology, so heads outside this batch may have been regraded
- check.sh was not run; validate on the batch files and kb.py ground both pass

## Batch `d19-harvest-postharvest`

- distribution/losses-along-the-chain.md line 82 still says no source states a measured loss on the farm; W781 now measures it for open fields in California. It belongs to another batch and was not edited.
- W776 and W777 come from the same group at Writtle College (C. Bishop supervised one and co-wrote the other); do not count them as independent. No family field was set.
- W782: the publication year 2017 could not be confirmed on the page; the source unit says it is inferred from its references.
- W776 was checked only in the passages that the unit cites, not as a whole thesis.
- The Korean labels for the bruising and sorting units are descriptive terms, not confirmed as titles used by a Korean source.
- The full check.sh was not run; only confidence, validate and ground were run.

## Batch `d19-fill-plant`

- kb ground on the whole base reported 93 problems (e.g. W918, W919 uncited rows), none for W158, W200 or W868-W878
- Only the d19-fill-plant changes were compared with sources; other differences from the snapshot in these three directories were not re-verified
- W878 (2019 licence notice) is not shown to cover strawberry; the unit says so
- W872 is an abstract only; W870 is a 2020 guide and needs comparison with the rule in force
- The days-to-harvest 'conflict' (26.7-29 days in late February against 60-70 winter, 30-45 spring) is a loose comparison, kept as stated

## Batch `d19-fill-protection`

- Checked against refetched pages: W820-W834 and the rows of W590, W747, W871 used by this batch; other second-source text in the diffs (e.g. W567, W568, W598, W749, W750, W755) predates it and was not re-fetched.
- Some table-derived rows (W822.q01, W828.q01, W828.q08, W830.q01/q06/q08) condense layout text and do not match character for character.
- W825's thrips threshold equals W823's and is probably derived from it; do not count the two as agreement.
- diagnoses/mite.md and powdery-mildew.md cite W822 and W834; they are outside this batch and were not reviewed or edited.
- The READMEs of these directories and the Korean labels were not touched; indexes need regenerating.

## Batch `d19-fill-nutrition`

- The last full validate run fails on one file of another batch: ontology/sources/w548.md shares its URL with w525.md and needs a common family; all 28 files of this batch passed one by one
- Scope: only the 14 extended and 2 new units of this batch were checked against sources; other changed units in the three directories (W7xx sources, e.g. ozone, gas, small fruit) come from other batches and were not verified
- Of the older sources, only the two new rows of W182 were compared with the fetched paper and PDF1 page 39 with its text; other older rows cited by new statements were checked against their stored ground record only
- W857 rows q01 to q03 and W859 rows q03 and q08 do not match the PDF text layer; they were confirmed by eye on the page images and the web abstract
- No agreement was set: no central statement of a unit is stated alike by two independent sources in what was read
- W863 repeats the EC and pH values of W852 without naming an origin; the unit says it is no independent proof, and no family is set
- Nutrient uptake: the conclusion that potassium is taken up faster than water is weak, because the W717 supply was diluted to EC 0.6 to 1.2; the unit states this caveat
- W861 was available as an abstract only; whether its 400 ppm is nitrate nitrogen or nitrate ion stays undetermined
- No Korean target of drainage or root-zone EC by stage was found; the drainage unit rests on Japanese and Dutch guides and Korean measurements
- ontology/diagnoses/calcium-deficiency.md cites W852.q03, which is unchanged; no diagnosis was edited, so graded.py was not run

## Batch `d19-fill-climate`

- Statements that cite only older ground rows (such as W172, W251, W505, W625) were compared with their stored ground rows; those sources were not fetched again
- ontology/knowledge/control/ is not in the snapshot, so its three extended units could not be diffed; they were read whole against their ground rows
- kb.py index --check reports 7 stale README files, ontology/sources/README.md among them; not rewritten because they are outside this batch
- ontology/knowledge/environment/README.md has no generated block and does not list the two new units
- statements_checked is approximate: it is the 121 ground rows of W836 to W851 after correction, plus the rows added to W170 and W435
- confidence --write ran over the whole knowledge base, as the task asks, so it can have regraded units of other batches
- ENV_CONTROL_HEATING_FAILURE_AND_COLD_EVENT stays at moderate despite the agreement, because a draft is capped there
- Two conflicts stay side by side: 90% loss against slight injury at -1 °C on the page of W850, and percent lower against percent of control in W851

## Batch `d19-fill-growing`

- kb.py index --check fails: 7 generated README tables are stale, among them cropping-systems and sources; the 4 new units are unlisted until `python3 tools/kb.py index` runs, which also rewrites files of other batches
- check.sh was not run
- Statements citing older sources were compared with their ground rows, not with the source pages fetched again; only W180 and W331 were fetched, for their added rows
- The snapshot predates other batches in this directory, so their edits show in the diff and were not re-verified here; no ground id of the snapshot was lost
- W897 is a county program guide kept at T1; the brief does not name a tier for a local government
- Registration of metam sodium and sodium hypochlorite for strawberry substrate in Korea was not checked; the units say so
- The Nonsan growth table of W893 names a planting date and no cropping type; reading it as open field is an inference stated in Limits
- docs outside the batch: drainage-ec-targets-and-correction.md in the substrate domain does not cite the Korean ranges of W886 to W888, as the author reported; not checked here
- kb.py confidence --write ran over the whole knowledge base, as the task ordered, and can have updated grades outside this batch

## Batch `d19-fill-diagnosis`

- Outside this batch: PHY_SUNSCALD (physiological/sunscald.md) still reads the 24 °C sugar threshold of W480.q03 as a shade measure against sunscald
- Web re-fetch covered only W916-W919 and the W238 rows; rows of earlier sources cited by the new diagnoses were compared with the statements, not with the live pages
- Index tables were not regenerated (python3 tools/kb.py index --check not run) and check.sh was not run
- Korean labels remain in the scratch label file; ontology/ko/labels.tsv was not written
- plant-fatigue: the root-aging row rests on PDF1 p41, an overwintering-care page; named in Limits, as PHY_PLANT_FATIGUE uses it the same way
- dried-calyx and bud-rot lean on a proxy humidity term (rh.low, rh.excess); review the ranking
- New diagnoses rest largely on observation rows without quantitative sources; no Korean source for charcoal rot, Verticillium wilt or sap beetle
- W238.q08-q12 were not matched by plain text extraction (two-column PDF); q12 was seen in the layout text, q08-q11 predate this batch or were not re-compared

## Batch `d19-fill-chain`

- The full validate shows one FAIL outside this batch: w548 and w525 share a URL without one `family`
- No agreement was added: W240 and W908 agree on 80 % for Seolhyang but disagree on the stage for cold storage, and W912 and W915 both restate the same Farmland Act; the agreements W242/W778 and W242/W772 were there before and were left
- Rows of older sources cited in the extended units (W240, W242, W772 to W778 and others) were compared with their ground records only; those sources were not fetched again
- freezing, bruising, online-channels and investment units are not in the snapshot, so their changes could not be diffed; bruising and online-channels were read against W909, freezing and investment were not compared with their own sources
- The Singapore list is a file of 2020 and the Thai text an unofficial translation hosted in India; both need a check with the authority before use
- The rule of Hong Kong for a pesticide without a row was not read
- kb.py index was not run, so the README tables of the four directories may lack the new units
