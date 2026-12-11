# Blind protocol, fixed before any reading (2026-12-10)

Written before opening Kangali's tables in the Kosmos appendices for this exercise. Exposure caveat: in earlier work I had already seen a few of their values (human figure "Aal", fish "Meen", jar read as "is"/measuring pot), so this is "blind to the full key", not blind to everything.

Data: open corpus copy (indus-website SQL, 2,543 records, 591 sign types in its numbering); DravLex 100-concept lists for 20 Dravidian languages (Kolipakam et al. 2018 data, lexibank) with expert cognate classes; Gondi scripts from Unicode fonts (Noto Masaram Gondi, Noto Gunjala Gondi); Brahmi and Latin as control scripts.

Icon naming (my own, from the drawn shape, restricted to DravLex concepts so every language is scored on the same concepts):
- fish: 220, 240, 233, 235, 231 (fish-shaped signs; marks ignored)
- man: 90 ; person: 100
- one: 31 ; two: 32 (stroke counts)
- moon: 900, 923 (crescent; low confidence)
- sun: 820 (circle with spokes; low confidence)
- leaf: 803, 806, 388, 384 (leaf shapes)
- tree: 405, 407, 413 (branch shapes)
- mountain: 503 (hatched cone; low confidence)
Everything else: unread.

Reading rules: R1 an iconic sign stands for the word for what it depicts (logogram); R2 n strokes = number n; R3 order: the jar sign (740) is known to be most often text-final (Mahadevan 1977), so the end where 740 clusters is taken as the end of the text (an inference, flagged).

Tests, decided now:
- B1 Script resemblance: do Masaram or Gunjala Gondi letters look more like Indus signs than control scripts (Brahmi, Latin) and random line shapes? Metric: best-match image overlap after normalisation; compare distributions.
- B2 Gondi-specificity of the words a picture-reading needs: for each named concept, does the Gondi word share its cognate class with Tamil, Telugu and others? If most do, a Gondi picture-reading cannot be told apart from a Tamil or Telugu one.
- B3 Freedom count: for two famous texts (the Pashupati seal text and the Dholavira board), count how many readings the rules allow.
- B4 Structure: positional behaviour of the named signs (where fish, man and strokes sit), against within-text shuffles.
