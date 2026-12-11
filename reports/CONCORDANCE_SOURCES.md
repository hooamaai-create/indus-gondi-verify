# M77 (Mahadevan 1977) <-> CISI / corpus concordance: sources and build

Built 2026-12-10. Free sources only, no logins used by us. Downloads are in `stage2/concordance_dl/<source>/`, scripts in `stage2/concordance_tools/` (run with `python -I`).

## 1. What numbering the open corpus uses
- yajnadevam/indus-website (GitHub, GPL-3.0 code) ships only `population-script.sql` (= our `pop.sql`), a Vue front end and `src/data/usefulMaps.js` (object-type and field-symbol code names such as `SEAL:S`, `Bull1:J`). **No Mahadevan mapping, no excavation numbers.**
- Its glyph ids are the **Wells / Fuls ICIT numbers** (740 jar, 220 fish, 2 double stroke, 90 man; ids 1-999). The object codes and the arXiv 2604.17828 paper ("ICIT database as extracted from the Yajnadevam digital corpus") confirm it is an ICIT export. CISI numbers are filled for 2,126 of 2,543 objects.

## 2. Sources found
| Source | What it has | Free? | Licence | Used |
|---|---|---|---|---|
| **paragorth/Indus- `data/im77/`** (GitHub) | Full machine-readable Mahadevan 1977 / IDF-80 corpus: 2,906 text numbers, 3,916 lines, site, object type, side, line, direction, field symbol, level/locus, **sign sequence in M77 sign numbers (1-417)**. Also `data/derived/bridge_extended.json`, an *unvalidated* ICIT->M77 bridge for 145 signs. | yes, public repo | repo LICENSE: MIT for code/derived tables; the data is credited to Mahadevan / RMRL (indusscript.in). **Caveat:** its README says the export was pulled from indusscript.in "while signed in" (their login, not ours). Fine for research; don't redistribute it as our own. | **yes, main input** |
| **mayig/indus-valley-script-corpus** (GitHub) | `features/P*.json`: every Parpola sign group with its Wells graphemes (W-numbers) and Mahadevan graphemes (M-numbers), hand-matched by the author. A CISI-numbered corpus (WIP). | yes | MIT | yes, seed sign map |
| **archive.org `TheIndusScript.TextConcordanceAndTablesIravathanMahadevan`** | Full scan of M77 (PDF 36 MB, OCR text, JP2 zip), **plus CISI vol. 1 (India) and vol. 2 (Pakistan)** scans with OCR | yes, full view and download | uploaded to the "opensource/community" collection, no licence stated (book © ASI 1977) | OCR used for the sanity check below |
| **archive.org `masi77indusscripttextsconcordancestablesiravathammahadevan_410_D`** | Digital Library of India scan of M77 (PDF 16 MB) | yes | marked CC0 by the uploader | not used (same book) |
| **indusscript.in** (RMRL) | Online M77/IDF-80 interface. **Sign drawings are open:** `https://indusscript.in/assets/images/<n>.png`, n = 0-417 (checked: 342.png returns HTTP 200 PNG). Database browsing/export needs sign-in, not tried. | images yes | not stated | not downloaded |
| rmrl.in pdf_books | Mahadevan & Rangarao 1986 "Data Base for the Indus Script", Mahadevan & Visvanathan 1973 (method papers) | yes | not stated | not needed |
| Wells 2015 *Archaeology and Epigraphy of Indus Writing* (Archaeopress) | Sign list with M77 and Parpola concordance | **no**, paid (£16+); BL copy on-site only | - | no |
| Wells & Fuls "Catalog of Indus Signs" (academia.edu 103538728) | "Concordance with Mahadevan's sign list" and "with Parpola's" | academia.edu: 403 + Cloudflare challenge, stopped | - | no |
| ICIT (Fuls, indus.epigraphica.de) | Has the authoritative W<->M concordance | login required | - | no |
| AXIOVEX/glossa-lab, lessthanzero/cipher-lab | AI-generated crosswalks. glossa-lab's Wells column is admitted to be "inferred" and is wrong (e.g. M086 -> W086). cipher-lab's `sign_concordance.json` is just the mayig data repackaged. | - | glossa-lab no licence | rejected |
| javdhu/indus-script-decipherment | Ashraf & Sinha 2018 PLOS ONE S2 data (CC BY 4.0): Indus keylist + sequences | yes | CC BY 4.0 | not used (no M77 text numbers) |
| CISI "basic data" tables (OCR from archive.org) | CISI number -> **FC** (Finnish concordance, Koskenniemi & Parpola 1979/82) number -> excavation number | yes | - | check only: **FC numbers are not M77 numbers** (Lothal FC 6xxx vs M77 7xxx, Kalibangan FC 7xxx vs M77 8xxx). They agree only partly for Mohenjo-daro (e.g. M-67 = FC 2264 = M77 2264). |

Not searched to the end because time ran out: Yadav et al. 2010 and Rao et al. 2009 supplements (their corpus was M77/EBUDS, but as far as I know it was not published as text-number tables), and CISI vol. 3 (not on archive.org).

## 3. What was built
Script: `concordance_tools/build_concordance.py`, then `concordance_tools/flag_dups.py`.

How it works: corpus texts are turned around into reading order (the corpus stores them jar-first). The seed sign map is mayig (W x M within each Parpola group) plus the paragorth bridge. Every M77 text is aligned to every corpus text from the same site using a longest-common-subsequence score. Agreeing field-symbol classes add a +0.05 bonus. The sign map is then re-learned from the aligned pairs of equal length, twice. Finally pairs are assigned greedily, one to one. Site groups: Mohenjodaro→SI1, Harappa→SI2, Lothal→SI29, Kalibangan→SI25, Chanhudaro→SI16; "Other sites" and "West Asian finds" can match any other site.

### concordance_text.csv (m77_text, cisi, corpus_sealid, site, score, confidence, notes, dup_corpus, dup_m77)
- 1,800 of the 2,906 M77 texts are matched to a corpus object. The corpus has 2,536 non-empty texts.
- **high 746**: score 1.0, at least 3 signs, no tie, and the sequence is unique on both sides. This is the trustworthy core.
- **medium 451**: score 0.8 or more, or an exact match whose sequence also occurs on other objects (dup). Those were assigned by field symbol and greedy order, so they could be swapped with their twins.
- **low 603**: score 0.5-0.8. Treat these as candidates only.
- By site: Mohenjo-daro 1,034, Harappa 588, Lothal 65, Chanhudaro 43, Kalibangan 44, other sites and West Asia 26.
- 245 matched rows have no CISI number (`NULL` or empty in the corpus). Most are sites outside CISI 1-2 coverage, for example 9001 Jhukar, 9071 Desalpur and 9811 Tell Umma (all match exactly, but the corpus has no CISI for them). `corpus_sealid` is still given for those rows.
- Spot checks: 2264 → M-67 (agrees with CISI's FC 2264), 4001 → H-8, 7001 → L-101, 1028 → M-756.
- About 1,100 M77 texts are unmatched. Most likely causes: objects ICIT/CISI number differently or merged, multi-side objects, broken texts (M77 sign 0 was dropped), and Harappa tablet duplicates.

### concordance_sign.csv (m77_sign, corpus_sign_id, confidence, aligned_tokens, share, notes)
- All 417 M77 signs have a row. Each gives the best corpus (Wells/ICIT) id, how many aligned tokens support it, and the alternatives.
- **high 104** (at least 5 tokens, share 0.8 or more), **medium 93**, **low 124**, **seed-only 56** (no aligned evidence, single seed W id where there was one), **none 40**.
- High plus medium cover **12,186 of 13,372 (91%)** M77 sign tokens.
- Examples: M342→740 (648 tokens, 0.97), M59→220, M99→2, M87→32, M89→33, M176→400, M328→700, M1→90.
- One-to-many is expected, because Wells splits Mahadevan's signs. M267 → 861 (0.52) / 817 (0.46), M169 → 405/407/390, M336 → 705/706. Read `alts=` before collapsing anything.

Stats: `stage2/concordance_stats.json`.

## 4. Sign-list images for shape matching
- **indusscript.in/assets/images/0.png … 417.png**: one drawing per M77 sign, directly addressable. This is the easiest source.
- M77 book, sign list on printed pp. 32-35 (codes p. 30, texts pp. 39-161, concordance pp. 163-716, Table I sign frequencies p. 717). Free at https://archive.org/details/TheIndusScript.TextConcordanceAndTablesIravathanMahadevan (file "The Indus Script. Text, Concordance and Tables -Iravathan Mahadevan.pdf"). The PDF leaf index for p. 32 was not worked out; it sits roughly 10-20 leaves after the printed page number. A CC0 copy is at https://archive.org/details/masi77indusscripttextsconcordancestablesiravathammahadevan_410_D.
- M77 Appendix V "List of Inscribed Objects" (pp. 816-829) gives the M77 number → MIC / FEM / EH plate number scheme: 1001-1560 = MIC pl. no. 1-560, 2002-2704 = FEM 2-704, 4001-4713 = EH 1-713. Its excavation-number columns came out of OCR column-scrambled, so they were not parsed.

## 5. What failed or was not done
- No ready-made M77-text → CISI table exists in any free source I found. The table above is derived by alignment, not published.
- CISI FC numbers cannot stand in for M77 numbers. They agree for only about 110 of 171 Mohenjo-daro OCR rows, and OCR noise is part of that.
- Not tried: academia.edu (Cloudflare challenge), Wells 2015 (paywall), ICIT and indusscript.in database (login).
- A possible next step to lift the low and medium text matches: parse M77 Appendix V excavation numbers from the djvu.xml word coordinates and join them on excavation numbers from the CISI OCR.
