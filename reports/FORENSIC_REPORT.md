# Can Gondi read the Indus script? A two-step forensic test

Date: 10 December 2026. Working folder: `videos/gondi_indus/forensic/`. All scripts and data are in `work/`, `data/` and `out/`, and every number below can be re-run.

## The question, in two parts

1. **Blind.** Working only with the real Gondi scripts and real Gondi words, and with rules fixed before reading, can I read anything on the Indus seals? Does Gondi do better than other languages?
2. **Existing logic.** If I apply the published key of Motiravan Kangali, as restated in the 2026 Kosmos paper (*Learning Indus Script via Proto-Dravidian Gondi, Clan-Totem Correlation, and Socio-Cultural Context*), and the rules of Shah and Salame, do the printed readings follow from the key? What kind of evidence does the key rest on?

The two conclusions are kept separate below and compared at the end.

---

## Materials

| What | Source | Use |
|---|---|---|
| Indus corpus: 2,511 texts with two or more signs, 2,543 with direction metadata | open yajnadevam/indus-website database (Wells-style sign numbers), with its Indus font | all counts |
| Masaram Gondi font and script | Unicode 10.0 block U+11D00–11D5F. Script devised in 1918 by Munshi Mangal Singh Masaram (Unicode proposal L2/15-090) | shape test |
| Gunjala Gondi font and script | Unicode 11.0 block U+11D60–11DAF, from manuscripts found at Gunjala, Adilabad (proposal L2/15-086). Its age is not firmly dated | shape test |
| Brahmi, Latin, random strokes | Noto fonts; random strokes generated in code | controls |
| Basic vocabulary for 20 Dravidian languages, with expert cognate classes | DravLex (Kolipakam et al. 2018, lexibank/dravlex). The Gondi variety is Northern Gondi | which languages share each word |
| Burrow & Emeneau, *Dravidian Etymological Dictionary* (DEDR) | dsal.uchicago.edu | single-word checks (e.g. entry 399 āḷ) |
| Kangali key and readings | Kosmos 2026 paper, text pp. 8–15 and appendices B–D | step 2 |

**Exposure caveat.** I had already read some of Kangali's values before the blind step. To limit that, the blind rules and the sign names were written down first in `out/PREREG_BLIND.md`, and I named only signs whose picture is obvious (fish, man, strokes, jar, moon, tree, leaf, mountain). No Kangali value was used in step 1.

---

## STEP 1: the blind attempt

### B1. Does Gondi lipi look like the Indus signs?

I drew the 26 most frequent Indus signs and compared each one with every letter of each script. The method was the distance between outlines (chamfer distance) after scaling, with the same inventory size for every script (26 letters drawn at random, 30 repeats). A lower score means a closer look-alike.

| Script | Mean best-match distance (lower = closer) |
|---|---|
| Brahmi | 2.91 |
| Latin capitals (control) | 2.94 |
| **Gunjala Gondi** | **2.99** |
| Random strokes (control) | 3.14 |
| **Masaram Gondi** | **3.98** |

Figure: `out/b1_best_matches.png`

**Reading.** Gunjala Gondi looks no more like the Indus signs than Latin capitals or Brahmi do. Masaram Gondi looks less like them than random strokes. Both Gondi scripts are Brahmic abugidas: one is from 1918, and the other comes from undated manuscripts. **The Gondi script gives no key to the Indus signs.** Kangali's method does not claim one either: it uses the Gondi/Koya *language*, not the Gondi script. Any popular claim that "Gondi lipi = Harappan lipi" is not supported by shape.

### B2. Is Gondi vocabulary special enough to test?

Share of the 100 basic concepts on which Gondi has the same root (DravLex expert coding):

| Pair | Shared roots |
|---|---|
| Gondi–Koya | 0.51 |
| Gondi–Telugu | 0.44 |
| Gondi–Tamil | 0.34 |

Gondi has its own root, shared with no other language in the set, for about 25 concepts, among them **man (mankal), person (lokur), moon (dʒango)** and **stone (baɳɖa)**. DravLex also codes water (jeɾ) and eye as unique. DEDR groups some of these with other languages, so treat those two as weaker. This is the important point for any test: **a reading counts as evidence for Gondi only if it depends on words like these.** A reading that would work equally well in Tamil or Telugu says nothing about Gondi.

### B3. My own reading attempt

Pre-registered rules:
- **R1.** A picture sign is the Gondi word for the thing it shows.
- **R2.** Strokes are numerals.
- **R3.** The jar sign marks the end of the text. I leave it unread, because nothing about its picture gives a word.

| Result | Value |
|---|---|
| Share of all sign occurrences covered by the picture key | **21.1%** |
| Texts readable in full | **5 of 2,511** |
| Texts readable in full if the jar is left unread | **47 of 2,511** |

Examples, each read three ways (Gondi / Tamil / Telugu):

| Seal | Gondi | Tamil | Telugu |
|---|---|---|---|
| M-405 | a:ki mi:n mi:n dʒango [JAR] | ele mi:n mi:n nila [JAR] | a:ku tʃe:pa tʃe:pa tʃendruɖu [JAR] |
| H-440 | ondi mi:n [JAR] mankal | onnu mi:n [JAR] a:ɳ | okaʈi tʃe:pa [JAR] magava:ɖu |

**Reading.** The output is a string of nouns: "leaf fish fish moon …", "two fish moon …". It has no grammar, and nothing in it tells me it is right. The Tamil and Telugu versions are exactly as "good" as the Gondi one. **Reading signs as plain pictures does not read the Indus script in Gondi or in any other language, and it cannot tell these languages apart.**

### B4. What the data itself shows: real structure

For each named sign I counted how often it stands at each end of a text. I compared that with 200 within-text shuffles, which keep each text's signs but scramble their order. Index 0 is the end where the jar sits; in the conventional right-to-left reading, that is the end of the text.

| Sign | Occurrences | At the end (jar side) | Expected by shuffle | At the start | Expected by shuffle |
|---|---|---|---|---|---|
| Jar (740) | 1,265 | **68.6%** | 23.6% | 0.3% | 23.9% |
| Man (90) | 109 | **75.2%** | 19.4% | 6.4% | 19.3% |
| Tree (405/407/413) | 215 | **41.4%** | 20.1% | 7.9% | 20.1% |
| Fish family (220, 240, 233, 235, 231) | 925 | **2.3%** | 20.3% | 22.3% | 20.5% |
| Person (100) | 90 | 2.2% | 21.0% | 4.4% | 21.5% |
| Moon (900/923) | 116 | 0.9% | 22.8% | 15.5% | 22.3% |
| One stroke | 145 | 9.7% | 23.7% | **33.8%** | 23.9% |
| Two strokes | 259 | 5.8% | 21.7% | 25.5% | 21.7% |

**Reading.** The order of signs is far from random:
- The jar and the man close texts.
- Fish signs almost never close a text.
- Strokes lean toward the start, as numbers placed before what they count would.

This is a real system with word order, and it is consistent with a suffixing, verb-final language such as any Dravidian language. **But a position cannot name a language.** A text-final "is" and a text-final case ending would both produce the same pattern.

### Blind conclusion

> **I could not read the Indus script with Gondi.**
> - The Gondi scripts do not resemble the signs more than chance does.
> - Reading the signs as pictures gives noun lists that work equally well in Tamil or Telugu.
> - Gondi's own distinctive words never become necessary.
>
> **What I can see is real structure.** An end-marker (the jar), signs that cluster at the end (the man), fish signs that avoid the end, and numerals at the front all point to a language with grammar. Nothing in the data, by itself, points to Gondi rather than another Dravidian language. I did not test non-Dravidian languages, so I make no claim either way about them.

---

## STEP 2: applying the existing logic (Kangali / Shah / Salame)

### 2a. What the key says (Kosmos 2026, pp. 8–9)

| Rule in the paper | Values it gives |
|---|---|
| Jar sign | "Aala" (a measuring pot) |
| Jar sign with marks | **Aand / Aandur** = "is", at the end of the text; **Aana** = possessive; with 1, 2 or 3 inner marks = **Aandi / Pahandi / Murandi** ("first", "great", "highest") |
| Human-figure sign | **Aal** = "person, this, professional, worker, king according to context" |
| Word order | subject–object–verb, mostly right to left |
| Compound signs | combinations of signs, e.g. Amb + Aal = Ambaal (mother), Tala + Poy = Talapoy (top chief) |
| Plurals | four ways (repetition, vowel markers, adding to the jar sign, a long stroke "Lor") |

### 2b. Reproducibility: do the printed readings follow from the key?

I took four of the paper's showcase seals, pulled their exact sign sequences from the open corpus, and lined up Kangali's words with the signs in reading order.

Figure: `out/s2_kangali_aligned.png`

| Seal | Signs in corpus | Words in Kangali | Fit |
|---|---|---|---|
| M-304 ("Pashupati") | 7 | 6: *Aal Koya Pari Pahandi Muthawapoy Aand* | last sign (man, 90) not read |
| M-306 | 7 | 7: *Kot Aal Aandi Pollina Potukoya Aana Aaya* | one to one |
| M-308 | 5 | 5: *Hatum Payar Ta Muthawapoy Aar* | one to one |
| M-260 | 6 | 6: *Gondola Ta Naal-Saga Muthawapoy Aana Aal* | one to one |

What holds up, to the key's credit:
- **Fish 220 = Muthawapoy** ("chief preceptor") in all three seals where it occurs (M-306 has no fish 220).
- **Double-stroke sign 2 = Ta** (genitive) in both seals where it occurs.
- **The inner-mark rule works as stated.** Sign 741, the jar with one mark, is read *Aandi*. Sign 742, the jar with two marks, is read *Pahandi*.
- **Sign 14, four strokes, = Naal** ("four") is a true numeral reading: Gondi *nāl* = four.
- **The direction is the conventional right to left,** with the jar at the end read as the verb "is". That agrees with my blind B4 result (the jar closes 68.6% of texts).

The key is applied with **real internal consistency**. These readings are not random.

What needs explaining (corrected after independent review):
- **M-304 and M-260 end in the same three signs in the corpus** (fish-220 → jar-740 → man-90), but they are read *Muthawapoy Aand* (man not read) and *Muthawapoy Aana Aal*. *Correction:* I first called this "the same sequence read two ways". But the paper counts M-304 as **6 signs** (p.13, "signs-06"), while the corpus has 7. In the photo the extra man sign seems to stand apart from the line. With 6 signs the jar ends M-304, where it is read *Aand*, and is medial in M-260, where it is read *Aana*. That is the paper's own positional rule (see Part 2 §4: where the jar is read Aand or Aana, the rule holds in 44 of 47 cases). What remains open is a **sign-count question**: is the outer man sign part of the text? 18 corpus texts end fish → jar → man, and the paper should say how it treats them.
- **One sign carries up to seven sounds.** The jar family gives Aala / Aand / Aandur / Aana / Aandi / Pahandi / Murandi. The man sign has five senses ("person, this, professional, worker, king"). This freedom lets a reading fit almost any text.

### 2c. What kind of evidence carries each word?

Here are the 24 words that make up the four readings, sorted by what links the word to its sign:

| Logic type | Count | Words | Can it be checked from outside? |
|---|---|---|---|
| Grammatical (verb, case, degree) | 7 | Aand, Aana ×2, Aandi, Pahandi, Ta ×2 | Partly: the positions fit (B4), but a case-suffix reading fits too |
| Person sign | 3 | Aal ×3 | The picture is clear, but **āḷ "person" has no Gondi form in DEDR 399** (listed: Tamil, Malayalam, Kota, Toda, Kannada, Kodagu, Tulu, Kurukh, Malto). The paper says it is from Koya |
| Numeral | 1 | Naal (four strokes) | **Yes**, and it is pan-Dravidian |
| Titles, clan, place and kin names | 13 | Muthawapoy ×3, Koya, Pari, Kot, Pollina, Potukoya, Aaya, Hatum, Payar, Aar, Gondola | **No.** No picture link is stated (a fish shape is not "chief preceptor"), and no bilingual or outside text confirms them |

**About half of each reading (13 of 24 words) is names and titles.** That is not suspicious in itself: seals plausibly carried names, titles and offices, and several of these words are real Gondi/Koya words (Koya, Aaya, poy, saga; see Part 2 §3). What cannot be checked from outside is the **link between each sign and its word**: no picture link is stated, and no bilingual text exists. The fair test is therefore not "are these real words?" but "would independent readers, given the key, produce the same names?" (section 4, test 3).

### 2d. Are the key's plain picture-words specifically Gondi?

How many of the other 19 Dravidian languages share Gondi's word (DravLex expert cognate coding):

| Concept | Gondi | Tamil | Shared by |
|---|---|---|---|
| one | ondi | onnə | 18/19 |
| two | reɳɖu | reɳɖə | 17/19 |
| hand | kaj | kaj | 17/19 |
| tree | maɾa | maɾam | 14/19 |
| dog | nej | na:ji | 14/19 |
| fish | mi:n | mi:nə | 12/19 |
| foot | ka:l | aɖi | 5/19 |
| sun | poɾə | su:ɾjan | 5/19 |
| **star** | **sukku** | mīṉ | **5/19** (Telugu, Koya, Kolami, Parji, Kuwi) |
| **horn** | **koɾ** | kombə | **1/19** |
| **man** | **mankal** | a:ɳə | **0/19** |
| **moon** | **dʒango** | cantiraṉ | **0/19** |

**Reading.** The picture-words the key relies on, such as tree, dog, fish and the numerals, are common Dravidian. They would read the same in Tamil, Kannada or Malayalam.

The words that really are Gondi-specific are man, moon, horn and star. Of these:
- The key's word for the man figure is *Aal*, which is not the Gondi word (*mankal*).
- Kangali's reading of the star sign as *Sukka* is genuinely Gondi-type: Tamil has *mīn*. It would be the strongest Gondi-specific point if a reading were shown to *need* it.
- None of the four showcase seals uses it.

One more point (corrected 10 Dec): Gondi's everyday word for star is *sukkum*, so it lacks the exact Tamil pun *mīn* = fish = star. It does keep a near-pun: DEDR 4876 gives Gondi star and firefly words built on the same "shine" root, for example Maria *minˀ konj(i)* "star, firefly" and Trench's *mīnkō*. So the pun is weaker in Gondi, not absent. That is a real difference between the two schools, and it could become a test (section 3).

### Existing-logic conclusion

> **The Kangali key is internally consistent but not tested.**
> - Fish 220 is always the same title, and the stroke and mark rules work as described.
> - The jar's value follows a stated positional rule ("is" at the end, "of" inside). One open question is how many signs a text has (does the man sign beside the M-304 text count?).
> - About half the words are names and titles. That is plausible for seals, but the link from each sign to its name is not stated and has no outside confirmation.
> - The plain picture-words it uses are shared Dravidian vocabulary, not Gondi alone. Some values (Kor = hen, Sukkom = star) are Gondi/Central Dravidian rather than Tamil.
> - "Aal" exists in Gondi as the male suffix -āl (DEDR has no free word āḷ "person" for Gondi).
>
> So the key shows that Indus texts **can be voiced** as Gondi/Koya title phrases. Whether they **were** Gondi is not yet tested. It needs independent readers using a frozen key, plus a substitution control (section 4).

---

## 3. Comparing the two steps

| Question | Blind (mine) | Existing logic (Kangali) |
|---|---|---|
| Does the Gondi script help? | No. Shape is no closer than controls | Not claimed |
| Is the order of signs grammatical? | Yes: jar at the end (68.6% vs 23.6%), man at the end, fish not at the end, numbers at the front | Yes: jar = "is" at the end, SOV, numbers |
| Is the fish the word "fish"? | Unknown, but it behaves like a head noun, never at the end | No: a title ("chief preceptor") |
| Does anything need Gondi rather than Tamil or Telugu? | Nothing found | Nothing shown on the tested seals. The star = *Sukka* value is the one candidate |
| Can a reading be tested? | My 10-picture key fails by construction (5/2,511 texts). That shows only that picture-reading is too thin, not that Gondi is wrong | Not yet: no frozen key has been applied by independent readers to unseen texts. The reviewer test (Part 2 §5) is designed to do that |

**Where they meet.** Both approaches find a verb-final, suffixing structure with an end-marker. This is the solid common ground, and it fits a Dravidian language, Gondi included.

**Where they part.** The step from "Dravidian-like structure" to "Gondi words and Gondi clan titles" is not carried by any test in either approach.

## 4. What would turn the Gondi reading into evidence

These are tests the Gondi school could run, each with a pass/fail decided in advance:

1. **Publish the full key** as a table of sign number → value(s), in Mahadevan numbers, frozen with a date. Then read **new inscriptions found after that date**, such as the Sarkheda pillar finds the paper mentions, without changing the key.
2. **Substitution test.** Swap each Gondi value for its Tamil or Telugu cognate. If the readings stay equally good, Gondi is not being tested. A Gondi claim needs readings that break when the key's own Gondi-specific values are swapped out: for example Kor = "hen" (a Central Dravidian word, not Tamil or Telugu), the numerals' Gondi forms, and the titles. Sukka (star) is shared with Telugu *cukka*, so it separates Gondi from Tamil only.
3. **Two-reader test.** Give the frozen key and 20 unseen texts to two Gondi/Koya speakers who work separately. Measure word-for-word agreement.
4. **Name check.** For the 13 title and clan words, show each one in an independent source older than the decipherment, such as a colonial ethnography or a census clan list. Show also that the sign's picture matches the clan totem *before* the reading is made.
5. **Segmentation check.** State in advance when an outer sign (like the man sign beside the M-304 text) belongs to the text, and apply that rule to all 18 corpus texts that end fish → jar → man.

If the Gondi reading passes tests 2 and 3, it becomes the first Indus decipherment with a measured result. That would be worth presenting anywhere.

## 5. What I did not verify

- **Sign numbers.** Kangali uses Mahadevan sign numbers; the open corpus uses its own. I matched the four test seals through their CISI numbers and drew the glyphs, but I did not build a full concordance. The word-to-sign alignment in 2b is mine; the word counts match the sign counts exactly in three seals out of four.
- **The appendices.** I read appendices C–D (pp. 41–47) for the logic types but did not classify every entry. The 13-of-24 figure comes from the four test seals only.
- **DravLex coding.** It is conservative on a few items (water, eye), where DEDR groups the Gondi form with others. "0/19" means DravLex codes it apart, not that no relative exists anywhere.
- **"Aand" = "is".** I did not check this against a Koya grammar. "Aal" was checked only in DEDR 399.
- **No outside review.** No Gondi or Koya speaker has reviewed these findings. A native reviewer would be the right next step before presenting them.

## 6. Method notes and corrections (added after the independent review, 10 Dec 2026)

**Departures from the pre-registration** (`out/PREREG_BLIND.md`):
- **B3.** It was registered as a "freedom count" on the Pashupati seal and the Dholavira board. What the report shows instead is corpus coverage. The freedom count was not run.
- **B1.** It was registered as image overlap; it was run as chamfer distance. In the code it compares the 100 most frequent Indus signs, not 26 (26 is the size of the script subsample). There is no positive control, such as Brahmi against a known descendant script, so the test can show "no resemblance" but has not been shown able to detect a real one.

**What B3 can and cannot show.** By design, a 10-word picture key cannot tell Gondi from Tamil or Telugu: all three give noun lists. B3 shows only that plain picture-reading is too thin to read the script. It is not evidence against Gondi.

**DravLex caveats:**
- Foot (*kāl*) is shared with Tamil.
- Star (*sukku*) is shared with Telugu *cukka*.
- Horn 1/19 has not been checked in DEDR.
- *mankal* and *dʒango* are not values in Kangali's key, so they can't be part of a test of it.

**Credit to the key that Part 1 missed:**
- Kor = "hen" is a Central Dravidian word, not Tamil or Telugu.
- The paper's own reading of the star sign as Sukkom on M-1181 is a Gondi-type (non-Tamil) value in actual use.
- The Gondi male suffix *-āl* (potter, headman, king) fits Kangali's "Aal" glosses, though not as a free word "person".

**Who did what.**
- The appendix transcription, the sign-by-sign alignment, the two classifications and the grammar search were done by automated software passes. The two "coders" were two independent automated runs, not human experts.
- A human, Gondi-literate coder should re-code a sample before these counts are quoted publicly.

**Data and licences.**
- The corpus (`data/pop.sql`, `work/corpus.json`) is an export derived from ICIT. Use it for analysis only and do not redistribute it.
- The Indus font's licence has not been checked.

## Files

| Path | What it is |
|---|---|
| `out/PREREG_BLIND.md` | the blind rules, written before reading |
| `out/b1_shapes.json`, `out/b1_best_matches.png` | shape test |
| `out/b2_cognate_share.json` | vocabulary overlap |
| `out/b3_blind_coverage.json` | blind reading coverage |
| `out/b4_position.json` | positional test |
| `out/s2_key_specificity.json` | Gondi-specificity of the key words |
| `out/s2_kangali_aligned.png` | Kangali's words under each sign |
| `work/*.py` | all code; run with `python -I -X utf8 work/<name>.py` from the forensic folder |
