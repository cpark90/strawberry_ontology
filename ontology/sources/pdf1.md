---
id: PDF1
type: source
title: "Strawberry cultivation, diseases, pests and physiological disorders: lecture material"
status: current
tier: T3
read: 2026-07-19
language: ko
file: reference/about_strawberry1.pdf
text: reference/text/pdf1_clean.txt
publisher: undetermined
published: undetermined
---
# Strawberry cultivation, diseases, pests and physiological disorders: lecture material

## Summary

The source is the lecture material of an advisor, the file `reference/about_strawberry1.pdf` of 119 pages. It covers the
cultivation of the strawberry in general, with the cultivar Seolhyang in the foreground, its diseases and pests and its
physiological disorders. It is the main ground of the knowledge base: for a diagnosis it gives the phenomenon and the
prescription, and `PDF3` gives the mechanism.

## Reading

- **Extraction**: the text was extracted from the PDF with `pdftotext`. The file `reference/text/pdf1.txt` is the raw extraction
  and is not modified. The file `reference/text/pdf1_clean.txt` is the cleaned text, in which typing errors and artifacts are
  corrected; it is the text for grounding and for reading.
- **Pages**: a marker line `===== PDF1 PAGE N =====` marks each page boundary, so a page citation matches the text. The cleaned
  text was verified to hold the pages 1 to 119 in sequence, with no page missing and none twice. A page citation is verified
  against the raw text or against the cleaned text, since both keep the page numbers.
- **Cleaning**: the text was corrected in six chunks in parallel. Table headers that the extraction had split into one
  character per line were joined again; the header that reads "calcium deficiency" is an example. Sentences broken by a line
  break were merged. Form feeds, surplus blank lines and page footers of the form `- NN -` were removed, and the bullet marks
  were kept.
- **Corrections**: only evident typing errors were corrected, for example `PH` to `pH`, a misspelled and wrongly spaced verb
  form and a misspelled word for root vigor. The technical terms of cultivation, the numbers, the cultivar names such as
  Seolhyang, the disease names and the product names stand as in the original. No correction changes a meaning.
- **Size**: the raw text has 6408 lines and the cleaned text 3452 lines (`wc -l` of the two files); the difference is the blank
  lines and the merged vertical fragments, and the count of characters is kept.
- **Pages that need a comparison with the page image**: on the pages below the extraction left the assignment of a text to a
  column uncertain, and the cleaning did not settle it without the original.

| pages | what is uncertain | how the cleaned text holds it |
|---|---|---|
| p61 to p65 | a table of two columns, deficiency and excess: whether a single bullet belongs to the column of deficiency or to the column of excess | the bullets are grouped only by row: symptom, cause, measure |
| p47 and p49 | the assignment of the causes to each diagnosis (calcium deficiency, nutrient excess, temperature injury and others), since the labels and the bullets were extracted apart | a list of the labels under a heading that reads "category", then the bullets in their original order, which avoids a wrong assignment |
| p33 | the bullets of the column "temperature management" of a table are absent from the extraction | only the label remains |

## Limits

- **Tier**: the source is the lecture material of one advisor and has the tier T3.
- **Title, author and date**: the stored text holds no title page. The title of this unit describes the content and is not the
  title of the document; the author, the publisher and the date of the document are undetermined.
- **Columns**: a statement taken from p33, p47, p49 or p61 to p65 is compared with the page of the PDF before it is cited, since
  the column or the diagnosis it belongs to is uncertain in the text.
- **Product names**: the source lists product names of pesticides as they stood in the original; a product name is a regulated
  fact and is checked against the pesticide register of the country before use.
- **Scope**: the source speaks for cultivation in Korea.
