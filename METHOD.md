# Method of the citation audit

Audit of 8–9 December 2026. Sources, read-only: the UN-HRDB corpus (decisions of the ten UN treaty bodies and their general comments, with footnotes; build of 8 December 2026) and the UHRI+ export of 2 December 2026 (concluding observations, UPR and Special Procedures recommendations). Carried out with Claude (Anthropic): scripts find the references and run the checks, every candidate is then read in the document and, where there is one, in the official English PDF from the UN Official Document System.

## What is checked

For every reference to a general comment or general recommendation ("general comment No. 28 (2000), para. 13"):

- the comment exists;
- it was adopted by the date of the citing document;
- the paragraph cited exists;
- the comment had not been replaced (for a party, by the time the communication was lodged), unless the successor is named beside it or in the footnote attached to its sentence;
- the year in brackets is the comment's (within one year);
- "on article N" is the comment's article, and the subject named after the number is the comment's;
- a quotation stands in the paragraph cited.

Which body's comment a reference means is decided by the body named after it, then the body named before it in the sentence or footnote, then the citing body ("its", "the Committee"). Where that body has no such comment or the year does not fit, the subject words or the year decide.

## Scale

| Corpus | References checked | Candidates | Confirmed | Repeats | Copy of the database only | Rejected |
|---|---:|---:|---:|---:|---:|---:|
| Decisions and general comments (UN-HRDB) | 10,477 | 75 | 52 + 2 | 7 | 4 | 12 |
| Concluding observations, UPR, Special Procedures (UHRI+) | 15,234 | 55 | 41 | 2 | 5 | 7 |

"+ 2": two errors of kinds the checks do not cover (a wrong paragraph, a broken "Ibid."), found by the second reading. "Repeats" are further mentions of the same error in the same document. Errors of a database's copy only (the official text is right) are listed with their own status, so that users of the database copy can correct for them. Rejected candidates are shown, with the reasons, in the citation graph (`index.html`, tab Errors).

## Second reading

An independent reader checked the UN-HRDB part blind, without seeing the verdicts: 145 cases (65 flagged references and 83 random controls) and 18 documents read whole. The two readings agree on "error or not" in 136 of 145 cases (Cohen's kappa 0.87); the 12 disagreements were decided by hand. Two errors in 83 random controls suggest that the checks miss a few per cent of faulty references, so the list is a lower bound.

## How to read the list

- An error in a reference rarely changes the reasoning of the document. It matters for anyone who follows the reference, and for AI systems trained on these documents or retrieving them: a model that reproduces such a reference is faithful to its source, and checks of whether an answer follows the retrieved document will pass.
- "Who cites" separates the Committee's own voice from the parties (State party, author, complainant) and individual opinions. Errors in a party's submission are the party's, quoted by the Committee.
- A comment cited after it was replaced is not always a mistake: a case may have begun before the replacement. The list records the dates; whether the use was deliberate is for the reader.
- Wrong years in concluding observations often repeat from one document to the next (e.g., CESCR No. 19 (2007) as "(2009)" in four documents), which suggests copied templates.

## Files

- `data/errors.json`, `data/errors.csv`: one row per error (document, paragraph, footnote, who cites, the citation, type of error, what is wrong, what it was checked against, excerpt, links to the official PDF, UN-HRDB and OHCHR Jurisprudence).
- `tools/build_data.py`: builds the two files from the audit's error cards.
- `index.html`: the citation network of general comments (map, atlas of decisions) and, in the tab Errors, every case the audit read, with its verdict.
- `errors.html`: the browsable list of errors.
