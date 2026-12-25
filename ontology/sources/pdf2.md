---
id: PDF2
type: source
title: "Diagnosis of the causes of physiological disorders of strawberry and methods of corrective fertilization"
status: current
tier: T1
read: 2026-07-19
language: ko
file: reference/about_strawberry2.pdf
text: reference/text/pdf2_clean.txt
publisher: "National Institute of Horticultural and Herbal Science"
published: undetermined
---
# Diagnosis of the causes of physiological disorders of strawberry and methods of corrective fertilization

## Summary

The source is a publication of the National Institute of Horticultural and Herbal Science of Korea, the file
`reference/about_strawberry2.pdf`, a scan of 93 pages. It covers, element by element (N, P, K, Ca, Mg, Fe, Mn, Zn, B, Cu, Mo, S,
Cl, Na), the diagnosis of deficiency and excess in the strawberry and the corrective fertilization. It is the supporting ground
for the nutrient disorders by element; it complements `PDF3` and is more detailed.

## Reading

- **Scan**: the PDF holds scanned images, and `pdftotext` extracts no text from it, so the text was produced by optical
  character recognition (OCR). The file `reference/text/pdf2.txt` is the raw OCR text, and the file
  `reference/text/pdf2_clean.txt` is the cleaned text for grounding and for reading.
- **Rendering**: the pages were rendered with `pdftoppm -r 300 -gray` to images of 2481 × 3509 pixels.
- **Engine**: the engines were compared by trial. easyocr gave garbled text on every page, PaddleOCR with its Korean model read
  only parts, and PORORO could not be installed. Tesseract 5.5.2 with the models `kor` and `eng` of `tessdata_best`, a rotation
  of 270° and the page segmentation mode 3 was the only setting that read the body text correctly. The rotation is decisive:
  the original is a spread of several columns, the layout analysis breaks down without a rotation, and the page reads normally
  at 270°.
- **Pages**: a marker line `===== PDF2 PAGE N =====` marks each page boundary. The pages 1 to 93 were verified to stand in
  sequence. The share of Hangul characters rose from 63.9 % in the raw text to 83.5 % in the cleaned text through the removal
  of noise.
- **Cleaning**: the text was cleaned in six chunks in parallel. Running headers, artifacts of the page border and isolated
  fragments of letters were removed, and the two columns were put in order from left to right. Only the misreadings that the
  context makes evident were corrected; element symbols, chemical formulas and numbers stand as the OCR gave them, and an
  uncertain token is kept.
- **Pages that need a comparison with the page image**: dense tables and figures gave only noise under the OCR at 270°, and the
  cleaned text holds only the page marker or a note for them. They cannot be restored from the text, and a statement from one of
  them is confirmed on the page of the PDF before it is cited.

| pages | damage |
|---|---|
| p14 to p15 | not restorable |
| p17 | not restorable |
| p35 | a part of the index of a table is not restorable |
| p37 to p38 | not restorable |
| p59 | not restorable |
| p62 to p63 | not restorable |
| p72 | not restorable |
| p76 | not restorable |
| p79 | not restorable |
| p82 | the lower part is not restorable |
| p86 | the lower part is not restorable |
| p92 | not restorable |
| p21 to p23 | some numbers of the tables 3-1 and 4-1 are uncertain |

## Limits

- **Damaged pages**: the pages of the table above are not grounds until they are compared with the page image.
- **Numbers of the tables 3-1 and 4-1**: a number taken from p21 to p23 is uncertain until it is compared with the page image.
- **Root-zone EC**: the text holds no target value of the EC of the root zone for the strawberry; the tables are damaged by the
  OCR. The item `OI-02` of [`../open-items.md`](../open-items.md) holds this gap.
- **Page images and script**: the page images and the script of the OCR run are not stored in this repository; a comparison
  reads the page of `reference/about_strawberry2.pdf`.
- **Publisher and date**: the record of the text, `reference/text/README.md`, names the institute and the title. The cleaned
  text holds the title in its running headers and holds neither the name of the institute nor a date of publication (a search
  of `reference/text/pdf2_clean.txt` for the Korean name of the institute and for the Korean words for publication and print).
