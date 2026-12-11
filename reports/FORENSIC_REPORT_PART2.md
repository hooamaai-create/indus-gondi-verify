# Gondi–Indus forensic test, part 2: the four open items

Date: 10 December 2026. This continues `FORENSIC_REPORT.md`. All files are in `forensic/stage2/` and `forensic/reviewer_pack/`.

## Summary

| Open item | What was done | Result |
|---|---|---|
| 1. Linking Mahadevan's numbers to the corpus | Built two concordances (texts and signs) from free sources | 1,197 texts matched at high or medium confidence. The sign map covers 91% of sign occurrences |
| 2. Classifying every key entry | Transcribed all 189 entries (325 sign-value pairs plus 3 unclear rows = 328 units). Two independent automated coder runs classified them separately, using a codebook fixed in advance | The runs agree strongly (kappa 0.88). Of 328 meanings, 33 clearly show what the sign depicts, about 64 plausibly do, and 189 do not. 136 are names, titles, clans or places. A human expert check is still needed |
| 3. Grammar check | Searched free Gondi and Koya grammars, the Dravidian Etymological Dictionary and (after review) Gond ethnography | "Aand" = "is" is real Northern Gondi, and *saga* = phratry is real Gond usage. The numerals, star, horn, foot, sun and genitive endings are real. Several compound titles were not found in the five sources read |
| 4. Native reviewers | Reviewer pack ready: letters, protocol with control arms, word sheet, frozen key, 10 test seals, fingerprints | Needs you to send it |

A separate check also tested whether the paper reads the same sign the same way every time. It mostly does: the jar follows a stated positional rule. The clear exceptions are in the short strokes and a few signs.

**Correction note.** An independent review (same day) found several places where my first version leaned against the Gondi school more than the evidence allows. They are corrected in place and marked "corrected after review".

---

## 1. Concordance

**Sources (all free):**
- The full Mahadevan 1977 book is scanned on archive.org; one copy is marked CC0.
- A machine-readable Mahadevan corpus: GitHub paragorth/Indus-, MIT licence. Its author exported it from indusscript.in while signed in, so we use it for checking only and do not republish it.
- A hand-made sign table: GitHub mayig/indus-valley-script-corpus, MIT licence.

**Method.** Each Mahadevan text was aligned with corpus texts from the same site. The sign map was learnt from the matched pairs, and matches were assigned one to one.

**Text concordance** (`concordance_text.csv`, 1,800 of 2,906 Mahadevan texts):
- 746 high-confidence matches
- 451 medium
- 603 low, candidates only

Spot checks agree with CISI's own data, for example 2264 → M-67.

**Sign concordance** (`concordance_sign.csv`):
- High and medium matches cover 91% of sign occurrences. Examples: Mahadevan 342 → corpus 740 (jar), 59 → 220 (fish), 1 → 90 (man).
- Where Wells' numbering splits one Mahadevan sign into several, the alternatives are listed.

**Remaining gaps:**
- About 1,100 Mahadevan texts are unmatched.
- The book's excavation-number appendix (pp. 816–829) could firm up the medium matches, but its scanned text came out scrambled.

## 2. The whole key, classified

**Transcription** (`key_entries.csv`, `key_sign_pairs.csv`):
- Appendix C has 77 rows: 226 sign drawings carrying 205 distinct Mahadevan numbers.
- Appendix D has 112 lines; some values are repeated.
- In 3 rows the pairing of value to sign is unclear.

**Classification.** Two independent coders used the codebook (`CODEBOOK.md`), which was written before any entry was coded. They worked separately and never saw each other's file.

| Measure | Coder A | Coder B | Agreement |
|---|---|---|---|
| Type of meaning | — | — | 90.5% (kappa 0.88) |
| Does the meaning show what the sign depicts? | 43 yes | 34 yes | 89.6% (kappa 0.81) |

**Who coded.** The two coders were two independent automated runs, not human experts. They agreed strongly with each other, but that is not the same as expert agreement. A human, Gondi-literate coder should re-code a sample before these counts are quoted publicly.

Of the 328 sign-value pairs, the drawing-to-meaning link falls into three groups:

| Group | Count |
|---|---|
| Clear: the meaning is what the drawing shows (both coders) | **33** (44 if either coder's yes counts). Examples: bow, pot, ladder, arrow, two legs, fish, tree, bird, dog, and stroke groups read as their count |
| Plausible but unclear: a concrete object, but the drawing is too schematic or blurred to say (house, heap, plough, shield, sun) | about **64** (both coders gave "picture" + "unclear") |
| No visible link (both coders) | **189** |

Other counts:
- **136** pairs are a title, clan, personal name or place, according to both coders.
- **25** are numerals: 14 match the stroke count, 9 do not, and 2 are illegible.
- One of the non-matching numerals, four strokes read as "good", is probably a **rebus**: Naal = "four" and also a sound-alike word. Rebus is the standard method of every Indus decipherment attempt, Parpola's included. The codebook had no rebus category, so such entries were coded as abstract. That undercounts the key's systematic side.

**What this means.**
- About one entry in ten is a picture-word an outsider can confirm by looking, and about two in ten more are plausible.
- About four in ten are names, titles, clans or places. That is expected on seals; the open question is only the link from sign to name.
- This repeats, across the whole key, what the four-seal test found.

## 3. Grammar check (`GRAMMAR_CHECK.md`)

**Sources read:**
- Subrahmanyam, *Descriptive Grammar of Gondi* (1968), including its Koya chapter
- Williamson, *Gondi Grammar and Vocabulary* (1889)
- Hislop (1866)
- Ramarao, on Koya (1963)
- the Dravidian Etymological Dictionary (DEDR)

**Could not access:** Trench (seen only through DEDR's citations of it), Tyler's Koya grammar (lending-only scan), Mitchell (1942) and the 2018 standard Gondi dictionary.

| Verdict | Words |
|---|---|
| **Found as the paper claims** | **Aand / Aandur = "is"**. Northern Gondi has *ānd*, used at the end of a sentence: Williamson p.14 has "id bachltā pohtā ānd" ("this load is heavy"), and DEDR 333 cites Trench. The genitive Ta/Na/Tor/Nor is real, though it is an ending rather than a separate word (Williamson p.3). Also found: the numerals Undi to Yer; Kaal (foot), Kor (horn), Sukkom (star), Potu (sun), Aaya (mother), Koitoor, and Poy ("village headman" in Koya) |
| **Found with a different meaning** | **Aal**: exists only as the male ending -āl, as in rāj-āl, not as the word "person". **Aana**: a verb ending ("must"), not a possessive. **Pari**: a clitic meaning "entirely". **Nel**: means "field" in Gondi |
| **Attested in ethnography, not in the grammars** (added after review) | **Saga = phratry.** The Raj Gond phratries are called *saga* (also *pari*) by Fürer-Haimendorf, with the four-, five-, six- and seven-god groups (*Nalwen, Siwen, Sarwen, Yerwen saga*). This matches the paper's Naal/Sai/Saar/Yer Saga. Found through search summaries only; the exact page is still to be checked before citing. **Pahandi** appears as a tree name in Hislop's 1866 Lingo song, which the paper itself invokes |
| **Not found in the five sources read** | Aala (pot), Aandi, Murandi, Muthawapoy, Serapoy, Talapoy, Murapoy (the root *poy* "headman" is found), Gondola, Kot ("village" is *nār*) |

**What this means.**
- This finding goes in the Gondi school's favour. The sentence-final "is", which is the key's most frequent reading (the jar sign), is real Northern Gondi, and it matches the jar's real position at the end of texts (Part 1, B4).
- One caveat: *ānd* is a Northern Gondi form, while the paper calls its values "Koya". In Koya, "be" is *man-*.
- A text-final "is" fits the whole Dravidian family; Tamil and Telugu sentences end in their verbs too.
- The phratry vocabulary (*saga*, *pari*, the number-god groups) is real Gond social terminology. That supports the key's clan-and-title framing, though it does not show the sign-to-word links.
- The compound titles (Muthawapoy, Aandi, Gondola) were not found in the five sources read. Burrow & Bhattacharya (1960), Trench, Tyler and the Gondi dictionaries were not read, so this "not found" is limited.

## 4. Does the paper read the same sign the same way? (`stage2/appB/`)

Every Appendix B text (56 texts, 357 sign positions) and 12 of the showcase seals were aligned sign by sign. There are crops of every sign and montages grouped by word and by sign.

**Consistent every time:**
- diamond with an inner loop = Urkot (10/10)
- jar with one inner mark = Aandi (10/10)
- U with an inner stroke = Nuru (10/10)
- wheel = Gondola
- hook = Kalta
- fish with a roof = Talapoy
- plain fish = Muthawapoy, kept distinct from the fish with an inner mark = Serapoy
- groups of strokes = the number word for their count

**Consistent by a stated rule (corrected after review):**
- **The plain jar.** It is read "Aand" ("is") where it is the last sign read in 28 of 30 cases. In the middle of a text it is "Aana" ("of") in 16 of 18 cases. That is the paper's own positional rule, applied 44 of 47 times where the jar is read Aand or Aana; 8 more jars are read inside compound words or as marked variants. I first listed this as inconsistent, which was wrong.

**Inconsistent:**
- **Trident on a stem:** read "Omaan" or "Omal" in some texts and "Nel" in others. In text 9091 it is "Omaan" at position 1 and "Nel" at position 4.
- **Single short stroke:** read Undi ×5, Ta ×4, Tor ×1, Dandal ×1.
- **Two short strokes:** read Tor ×21, Ta ×3, Nor ×1. Inside the same context, text 1552 has "Undi Ta" and text 9071 has "Undi Tor".
- **Smaller cases:** one fish-family sign read "Murapen" once instead of "Murapoy"; the bow-tie sign read "Sagapari" once instead of "Koya"; two long strokes read "Hatum" once instead of "Iru".

**Reading direction.**
- *Appendix B drawings:* the jar is the leftmost sign in 29 of 61 strips and sits inside the text in 12. It is the rightmost sign in only 2. Where it is leftmost, the glossed reading ends with it as "is", i.e. right to left, the conventional direction.
- *Showcase seals:* the words follow the photos left to right. Text 1554 and seal M-296 show the same signs mirrored and are read in mirrored order. The likely explanation is that the showcase photos show seals while the drawings show impressions, so reading left to right on a seal equals reading right to left on its impression. I have not checked each photo to confirm this.

**What this means.** The author applied a stable key for most signs, and the jar follows a stated positional rule. The real freedom is in the short strokes (one stroke = "one" or "of"; two strokes = "two" or "of") and in a few signs that get two different words.

---

## Updated conclusion on the existing logic

**For the key:**
- It is used consistently for most signs, and the jar follows its stated positional rule.
- Its most frequent grammatical reading, the jar as sentence-final "is", is genuine (Northern) Gondi and fits the texts' real structure.
- Its numerals and several picture-words (foot, horn, star, sun, hen) are genuine Gondi or Koya.
- Its phratry framing (*saga*, the four- to seven-god groups) is real Gond social terminology.
- The male suffix *-āl* fits its "Aal" titles.

**Open or against:**
- Only about 1 entry in 10 has a meaning clearly confirmed by the drawing (about 3 in 10 if plausible cases count).
- About 4 in 10 are names, titles, clans or places. That is expected on seals, but the sign-to-name links have no outside check.
- Several compound titles (Muthawapoy, Aandi, Gondola) and "Aala" (pot) were not found in the five sources read.
- "Aana" as a possessive is not attested; there it is a verb ending.
- The short strokes switch between number and genitive values.
- Most of the coding and alignment was done by automated software and needs a human expert check.

**Verdict:** untested, not refuted. The grammar evidence came out more favourable than Part 1 suggested. The reviewer test (section 5), with its control arms, is a fair next experiment. No single test will settle a decipherment.

## 5. Reviewer pack (`reviewer_pack/`)

| File | Contents |
|---|---|
| `00_LETTER_HI.md` | Request letters in Hindi: one to independent Gondi/Koya speakers, one to the key holder (Salame or another scholar of the Kangali school) |
| `01_PROTOCOL.md` | Who may review; Part A (word sheet), Part B (blind reading test), Part C (Tamil/Telugu substitution); pass rules fixed in advance |
| `02_WORD_SHEET.md` | 30 key words, without any verdicts, for reviewers to fill in from their own speech |
| `03_FROZEN_KEY.pdf` | 6 pages: 114 signs, each with its drawing, Mahadevan number, values and meanings (from Appendix C and the text of p.8). Only Appendix C signs could be numbered, because Appendix D has no Mahadevan numbers |
| `04_TEST_SEALS.pdf` / `.png` | 10 texts chosen at random from the texts the key fully covers. Seed and seal list [withheld until the blind test is finished; see HASHES.txt] |

**Protocol change, on record.** My first pass rule ("agreement at least twice the random baseline") was written before I computed the baseline. The baseline came out at 65.6%, because most signs in the key have only one value, so the rule could never be met. I replaced it the same day, before anyone was contacted. The new rule:
- word agreement of at least 90%, AND
- meaning agreement on at least 7 of 10 texts, judged by a third person who does not know which reader wrote which, AND
- if Part C is run, the Gondi readings judged clearer than the substitution readings on at least 6 of 10 texts.

The note is in the protocol file.

**How to use the pack (revised after review):**
1. **Before contacting anyone:** record the SHA-256 fingerprints in `reviewer_pack/HASHES.txt` somewhere public and dated, for example as a pinned comment or a public GitHub gist. That makes "fixed in advance" checkable.
2. Send the key-holder letter and `03_FROZEN_KEY.pdf` to Salame and ask him to confirm the key is a fair copy, and to add any Appendix D values he considers essential.
3. Find two independent native speakers. Possible routes: the Gondi department at the tribal university in Amarkantak (IGNTU), the Central Tribal University of Andhra Pradesh, or the CGNet Swara network.
4. **Part A first:** send each reviewer only the letter and the word sheet. Send the key and the test seals **only after** the word sheet has come back, so the key cannot shape their answers.
5. Run the control arms: a Telugu or Tamil speaker with the substitution key (Part C, now required), and two non-speakers given the same key (Part D).

## What is still not verified

- The concordance's medium and low matches have not been checked against the excavation-number appendix.
- The frozen key does not include Appendix D (no Mahadevan numbers).
- The 10 test seals were limited to texts that the Appendix C key covers fully, and these lean toward short, stroke-heavy texts.
- "Not found" in the grammar check is limited to five free sources. Trench and Tyler could not be read directly.
- The appendix B alignment was done by automated software from the printed images. I spot-checked its direction claim (the jar is at the left end in all strips that have one), not every row.
- No native speaker has seen any of this yet.

## Data and licences (added after review)

- **The paragorth Mahadevan corpus** (`stage2/concordance_dl/`) was exported from indusscript.in by its author while signed in. It was used here only for matching. Do **not** publish this folder, `concordance_text.csv` or `concordance_sign.csv`; cite the method instead.
- **The open corpus** (`data/pop.sql`, `work/corpus.json`) is derived from ICIT. Use it for analysis only; do not redistribute it. The Indus font's licence has not been checked, so check it before using its drawings in a video.
- **The archive.org scan of Mahadevan 1977** carries a "CC0" mark set by the uploader. The book itself is © Archaeological Survey of India (1977).
- **Automated work.** The transcription, the alignment, both classifications and the grammar search were done by automated software. The two "coders" are two independent automated runs, not human experts.
- **Still open from the review:**
  - check the Fürer-Haimendorf page for *saga*;
  - check horn (*kōr*) in DEDR;
  - have a human expert re-code a sample of the key;
  - check whether the outer man sign on M-304 is part of the text.

## Part C substitution key (built 10 Dec 2026)

`reviewer_pack/05_SUBST_KEY_TELUGU.pdf` and `05_SUBST_KEY_TAMIL.pdf` were built from `stage2/subst_key.csv`. The rules are in `stage2/SUBSTITUTION_KEY_NOTES.md`, and the builder is `stage2/work/build_subst_key.py`.

**How each value was handled** (157 distinct values):

| How | Values |
|---|---|
| Replaced by the DEDR cognate (whole word) | 16 |
| Compound, parts replaced separately | 37 |
| Copula *avu* (Telugu) / *āku* (Tamil), from the same root as *ānd* | 2 |
| Functional equivalent with no cognate (genitive Telugu *yokka*, Tamil *-in*) | 14 |
| Numerals | 11 |
| Kept as Gondi (no Gondi or Koya form in DEDR) | 77 |

**Counting each compound part:** 44% of slots change in Telugu and 41% in Tamil. The kept words are identical in both keys, so the comparison rests on the slots that differ. They are mostly titles and names: *poy*, Muthawa, Aandi, Gondola.

**One asymmetry:** the Gondi key has seven spellings for "of", and the control key has one. That gives the control reader *less* freedom, so the control's word agreement may come out higher. This is why the pass rule compares the clarity of the readings rather than word agreement.

**Do not publish the downloaded dictionary.** The full DEDR was downloaded from DSAL to `stage2/subst_dl/` to search it, and the dictionary is copyrighted.
