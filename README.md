# Can the Indus script be read through Gondi? Open data for anyone to check

**This repository makes no claim to have deciphered the Indus script.** It shares what we checked, how we checked it and what we found, so that anyone can verify, repeat or correct the work: scholars, Gondi speakers, students.

The starting point is the published key of the late **Motiravan (M. C.) Kangali**, as restated in the 2026 *Kosmos* paper *Learning Indus Script via Proto-Dravidian Gondi, Clan-Totem Correlation, and Socio-Cultural Context*. His successor, **Prakash Namdeorao Salame**, has publicly asked scholars to verify that work. This is one attempt to do that openly.

## What we found, in plain words

1. **Direction.** Indus texts read right to left. Every school agrees with this, Kangali's included, and our counts confirm it.
2. **Grammar shape.** Kangali reads the very common "jar" sign as a grammatical ending ("is" at the end of a text, "of" in the middle). That position rule holds in 44 of 47 cases in his own readings. Three other schools also gave the jar a case or ending value: Mahadevan (a masculine ending), the Soviet team (genitive *-attu*) and Parpola 1994 (possessive). On structure, the Gondi reading is not an outlier.
3. **The fish signs.** Every school treats the fish signs as one family with added marks.
   - Kangali: titles of chiefs (*poy*).
   - Mahadevan after 2011: a priestess title graded by marks.
   - Parpola and the Soviet team: star names (*mīn*).
4. **One question the seals themselves can answer.** Which numbers stand right before a fish sign?
   - Six occurs far more often than chance (11 against 1.9 expected).
   - Five never occurs (4.2 expected).
   - One natural explanation is a fixed name such as "six stars = the Pleiades". We would welcome explanations from the Gondi reading (the seven phratries) and from Mahadevan's 2011 reading (ordinal groups); both schools may know of reasons we have missed.
5. **Words.** Many of the key's words are real Gondi/Koya (*poy* "headman", *Aand* "is", numerals). Others were not found in the dictionaries we checked (*Aala*, *Aandi*, *Muthawapoy*). They may live only in speech, which only native speakers can confirm.
6. **Nobody has proven any reading yet.** That includes Gondi, Tamil, Sanskrit and every other proposal. A reading counts as proven when it works on seals its reader has never seen.

Full details: `reports/`. Start with `GONDI_VS_TAMIL.md` (the comparison of schools), then `FORENSIC_REPORT.md` (part 1) and `FORENSIC_REPORT_PART2.md` (part 2).

## A blind test is ready

We prepared a test in which Gondi speakers read 10 seals they have never seen, using only the frozen key, and an independent judge compares the results. It includes control groups: a Telugu/Tamil substitution reader and non-speakers.

- The test material is **not** in this repository; publishing it would spoil the test.
- `HASHES.txt` holds SHA-256 fingerprints of every test file, made before anyone was contacted. When the test is done the files will be published, and anyone can confirm that they were fixed in advance.
- If you are a Gondi speaker or a scholar willing to take part or to act as judge, please open an issue.

## How to check our numbers

1. Get the open Indus corpus from the yajnadevam/indus-website project on GitHub (`population-script.sql`). We do not redistribute it. Save it as `data/pop.sql`.
2. Run `python code/blind/corpus.py` to build the corpus file, then the other scripts in `code/blind/` (part 1) and `code/stage2/` (part 2). `code/stage2/num_fish.py` reproduces the six-fish count.
3. For the Dravidian word lists, download DravLex (lexibank/dravlex, CC BY 4.0). For single words, see the *Dravidian Etymological Dictionary* online at dsal.uchicago.edu.
4. `data/key_entries.csv` is our transcription of Kangali's key tables (Appendix C/D of the paper), with Mahadevan sign numbers. Please check it against the paper and report any error.

Python 3 with Pillow and NumPy. Scripts may still contain paths from our machine; adjust them as needed.

## What is not here, and why

- Dictionary pages (DEDR), scans of books and papers, and the paper's own pages: these are copyrighted. Cite or download them from their sources.
- The Mahadevan 1977 concordance tables we built: they use a corpus export that is not ours to share. The method is described in `reports/CONCORDANCE_SOURCES.md`.
- Sign drawings: the Indus font's licence is unchecked, so we share numbers, not pictures.

## Honest limits

- The transcription, alignment, classifications and dictionary searches were done by automated software passes, not by human experts. The "two coders" are two independent automated runs. Please re-check anything against the original sources.
- None of this is peer reviewed. Corrections are welcome: open an issue or a pull request.
- The six-fish pattern was first described by Parpola from the same seals, so it is not an independent prediction.

## Licence

- Our code: MIT.
- Our text and our own data tables: CC BY 4.0.
- Quoted works remain under their own copyright.
