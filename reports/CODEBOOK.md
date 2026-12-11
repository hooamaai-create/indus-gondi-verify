# Codebook for classifying Kangali key entries (fixed 2026-12-10, before any entry was coded)

Each key entry (one sign or sign group -> value(s) -> meaning(s)) gets ONE primary type and, if needed, a secondary type.
Code each VALUE-MEANING pair if an entry has several unrelated ones; otherwise code the entry.

| Code | Type | Rule | Example |
|---|---|---|---|
| PIC | Picture-word | the meaning names the thing the sign visibly depicts (as described in the paper or obvious from the drawing) | foot sign -> Kaal "foot" |
| NUM | Numeral | a count of strokes read as a number word | four strokes -> Naal "four" |
| GRAM | Grammatical | case ending, verb "is", plural, degree ("first/great/highest"), connector | jar -> Aand "is"; Ta "of" |
| TITLE | Title or role | rank, office, profession, kin role (chief, preceptor, mother, farmer, miller) | fish -> Muthawapoy "chief preceptor" |
| CLAN | Clan / totem / phratry / dynasty | a clan, gotra, phratry, dynasty or totem name | Potukoya, Saga |
| PLACE | Place / settlement | a village, fort, region, direction-as-place | Kot, Urkot |
| NAME | Proper name of a person or deity | personal names | Jango, Iramund |
| ABST | Abstract or other | qualities, events, actions not covered above | "supreme pleasure", "dance" |

Also record, per entry:
- `pic_link`: Y if the stated meaning is what the sign depicts, N if not, U if the drawing is unclear.
- `n_values`: number of distinct sound values listed.
- `n_meanings`: number of distinct meanings listed.

Disagreements between coders are reported, not resolved by the second coder seeing the first.
