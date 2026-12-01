# Candidates — Sincerely Not Sorry: A Housecat's One-Line Apology (REBUILD r2)

Comp: `u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a`, $2 winner-takes-all, program/v1, FREE.
Rebuild run 2026-12-01 ~15:10–15:50 WIB. Jon's standing order (15:08 WIB): rebuild to beat or match
rank #1, applies to ALL make.fun jobs; submit at once when the cutoff closes.
Blind r2 cutoff 16:54 WIB; entries close / final 19:55 WIB (12:55Z).

Gate: /output/entry.txt, UTF-8, 1–200 chars, one single sentence.
Judge (z-ai/glm-5.3-flash, pairwise, criteria in order):
1. One single sentence in which a housecat apologises for knocking coffee onto a keyboard.
2. Unapologetic: no real blame, no repair, spill is the human's fault / inevitability / a favour.
3. Funny on first read, fresh angle, not a stock cat line.
4. Sounds like a cat: feline logic, entitlement, one concrete cat detail.
5. Reads clean in one breath; final few words land the joke.
Tie-break: smaller text wins on an exact rate tie — shorter is better.
Winning band (proven, 3/3 prior wins): 51–82 chars, ONE concrete image + twist in the LAST word.

## Why a rebuild was needed

The first line ("I'm sorry about the coffee on your keyboard, but these beans don't do dishes.",
77 chars, 25/25) was HELD: a fresh check at 15:05 WIB found 17 near-duplicates (plain word-set
Jaccard >= 0.30), the coffee-keyboard opening is the single most saturated setup in the field
(237/1,920 live titles), one rival holds the exact 8-word opening, and the old SUBMIT-READY's
"0 Jaccard >= 0.30" claim was proven WRONG (those near-dups were already in the 12:16 comp file).
Evidence: hidden_files/housecat-fresh-check-2026-12-01-1505.md.
Lesson applied here: the similarity check is plain word-set Jaccard against ALL live titles,
computed in code — never by eye — and "Sorry about the coffee ... keyboard" openings are
structurally doomed: they share 5+ words with the stock title "Sorry about the coffee on your
keyboard" (3 copies live) and with the rival "Sorry — I tasted your coffee, and the keyboard
was the nearest bin."

## Field (fresh fetch 2026-12-01 ~15:46 WIB, 2,029 submissions)

Angle word counts in embedded titles: coffee 335, keyboard 366, sorry 898, sunbeam 152, warm 87,
tail 35, paw 31, gravity 24, mouse 12, whiskers 9, nap 12, cursor 4, sticky 4, caffeine 4,
whisker 3, purr 2, zoomies 2, biscuit 1, blink 1, latte 1, loaf 1, knead 0, beans 0, dishes 0,
milk 0, yawn 0, laser 0, string 0, yarn 0.
Saturated — AVOID: coffee-keyboard opening, sunbeam, warm bed, tail, gravity, bath/wash.
Clean angles: kneading/biscuits (knead 0, biscuit 1), milk (0), laser/red dot (0), yarn/string (0).

CAVEATS (honest limits, same as the first build):
- Titles only, not entry artifacts — the text an entrant's program writes may differ from its
  title, so a collision invisible in titles cannot be ruled out from here.
- 620/2,029 embedded titles are generic labels ("Sincerely Not Sorry: ...") that hide the
  entrant's actual line. The /submissions endpoint carries the true entry lines, but its
  cursor pagination is BROKEN (verified 15:40 WIB: pages 2–6 overlap 199–200/200 ids with
  earlier pages — the cursor advances ~1 id per request, so a full fetch would need ~2,000
  requests). As a second source I checked the newest 200 endpoint lines (page 1, fresh
  15:46 WIB) for the finalists — all clean there too (see "Final collision check").

Scoring: 0–5 per criterion (C1..C5), total /25.

## Wave 1 — 36 fresh candidates (all 51–82 chars after tightening)

| # | Line (chars) | C1 | C2 | C3 | C4 | C5 | Tot | Collision (2,029 titles) |
|---|---|---|---|---|---|---|---|---|
| K1 | Sorry about the coffee — I kneaded the keyboard, and the mug was in the biscuits. (81) | 5 | 5 | 5 | 5 | 5 | 25 | FAIL — 55 titles >= 0.30, max 0.46 |
| K2 | Sorry about the coffee — I was making biscuits, and your keyboard was the tray. (79) | 5 | 4 | 5 | 5 | 4 | 23 | FAIL — 64, max 0.53 |
| K3 | Sorry — I kneaded your keyboard into biscuits, and the coffee was the milk. (75) | 4 | 5 | 5 | 5 | 5 | 24 | FAIL — 33, max 0.53 |
| K4 | Sorry about the coffee — the mug sat where biscuits go, so I kneaded it over. (77) | 4 | 5 | 5 | 5 | 4 | 23 | FAIL — 4, max 0.32 |
| K5 | Sorry about the coffee — biscuits on a keyboard take four paws and one mug. (75) | 4 | 5 | 4 | 5 | 3 | 21 | FAIL — 17, max 0.40 |
| K6 | Sorry about the coffee — I kneaded first, and the mug was in the biscuits. (74) | 5 | 5 | 5 | 5 | 4 | 24 | FAIL — 16, max 0.40 |
| C1 | I'm sorry about the coffee — I was hunting the cursor, and the mug was collateral. (82) | 5 | 5 | 4 | 5 | 5 | 24 | FAIL — 19, max 0.42 |
| C2 | Sorry — the mug stood between me and the mouse, and the mouse always wins. (74) | 3 | 5 | 5 | 5 | 5 | 23 | FAIL — 1, max 0.30 |
| C3 | I'm sorry about the coffee — the cursor got away, but your keyboard didn't. (75) | 5 | 4 | 4 | 4 | 4 | 21 | FAIL — 23, max 0.46 |
| C4 | Sorry about the coffee — the mouse hid behind the mug, and I don't negotiate. (77) | 5 | 5 | 4 | 5 | 5 | 24 | FAIL — 5, max 0.33 |
| S1 | I'm sorry about the coffee — I turned on Sticky Keys, which is what paws are for. (81) | 4 | 5 | 5 | 5 | 5 | 24 | FAIL — 2, max 0.31 |
| M1 | I'm sorry about the coffee — I thought the mug was my milk bowl, and it was full. (81) | 3 | 5 | 4 | 5 | 4 | 21 | FAIL — 26, max 0.41 |
| M2 | Sorry about the coffee — the mug looked like my bowl, so I drank its share. (75) | 3 | 5 | 4 | 5 | 3 | 20 | FAIL — 6, max 0.35 |
| L1 | Sorry about the coffee — I was chasing the red dot, and the mug was collateral. (79) | 4 | 5 | 5 | 5 | 5 | 24 | FAIL — 14, max 0.40 |
| L2 | Sorry about the coffee — the red dot crossed your keyboard, and my paws followed. (81) | 5 | 4 | 5 | 5 | 4 | 23 | FAIL — 26, max 0.43 |
| T1 | Sorry — I was making latte art, and your keyboard was the only canvas awake. (76) | 4 | 4 | 5 | 3 | 5 | 21 | FAIL — 5, max 0.41 |
| T2 | Sorry about the coffee — I was painting latte art, and the keyboard volunteered. (80) | 4 | 4 | 5 | 3 | 5 | 21 | FAIL — 33, max 0.44 |
| F1 | Sorry — I was weaning you off caffeine, one keyboard at a time, paw by paw. (75) | 4 | 5 | 5 | 4 | 5 | 23 | PASS — 0, max 0.24 |
| F2 | I'm sorry about the coffee — consider it your last cup, prescribed by your cat. (79) | 4 | 5 | 4 | 4 | 5 | 22 | FAIL — 11, max 0.44 |
| W1 | I'm sorry about the coffee — my whiskers cleared the gap, but the mug disagreed. (80) | 4 | 5 | 4 | 5 | 5 | 23 | FAIL — 11, max 0.42 |
| B1 | Sorry about the coffee — I slow-blinked twice, and you called it ignoring you. (78) | 3 | 5 | 5 | 5 | 4 | 22 | FAIL — 5, max 0.35 |
| B2 | Sorry about the coffee — I already apologised in slow blinks while you typed. (77) | 3 | 5 | 5 | 5 | 4 | 22 | FAIL — 4, max 0.33 |
| Z1 | Sorry about the coffee — zoomies hit at 3 a.m., and your keyboard was the track. (80) | 5 | 5 | 4 | 5 | 4 | 23 | FAIL — 24, max 0.40 |
| Z2 | I'm sorry about the coffee — 3 a.m. zoomies, one keyboard, zero survivors. (74) | 5 | 5 | 4 | 5 | 5 | 24 | FAIL — 17, max 0.43 |
| Y1 | I'm sorry about the coffee — the cord looked like string, and the mug paid for it. (82) | 4 | 5 | 5 | 5 | 4 | 23 | FAIL — 4, max 0.36 |
| Y2 | Sorry about the coffee — I was hunting the cord, and the mug got in the way. (76) | 4 | 5 | 5 | 5 | 4 | 23 | FAIL — 15, max 0.38 |
| P1 | Sorry about the coffee — I was loafing on the keyboard, and the mug tipped itself. (82) | 5 | 5 | 3 | 5 | 4 | 22 | FAIL — 58, max 0.43 |
| P2 | Sorry about the coffee — I purred, the keyboard purred, and the mug got jealous. (80) | 4 | 5 | 4 | 4 | 4 | 21 | FAIL — 27, max 0.38 |
| J1 | Sorry about the coffee — knocking things off is my job, and the mug applied. (76) | 4 | 5 | 4 | 4 | 5 | 22 | FAIL — 5, max 0.38 |
| J2 | Sorry about the coffee — the mug was the last thing here I hadn't knocked over. (79) | 4 | 5 | 5 | 4 | 5 | 23 | FAIL — 6, max 0.38 |
| A1 | Sorry about the coffee — I accept your apology; next time, hide the cup from cats. (82) | 3 | 5 | 5 | 3 | 5 | 21 | FAIL — 7, max 0.32 |
| Q1 | I'm sorry about the coffee — I tested the mug for cat-proofing, and it failed. (78) | 4 | 5 | 4 | 3 | 5 | 21 | FAIL — 5, max 0.37 |
| N1 | Sorry about the coffee — I have nine lives, and the mug just spent one of yours. (80) | 4 | 5 | 4 | 4 | 5 | 22 | PASS — 0, max 0.29 |
| V1 | I'm sorry about the coffee — the keyboard kept clicking, so I poured it a drink. (80) | 5 | 4 | 5 | 3 | 5 | 22 | FAIL — 25, max 0.45 |
| V2 | Sorry about the coffee — the spill spelled sorry on the keys, so I stopped there. (81) | 5 | 5 | 5 | 3 | 4 | 22 | FAIL — 17, max 0.36 |
| V3 | Sorry about the coffee — a full cup at elbow height is how you order a spill. (77) | 4 | 5 | 5 | 3 | 5 | 22 | PASS — 0, max 0.28 |

Wave-1 verdict: only F1 (23), N1 (22), V3 (22) pass the collision bar. The 25/25 K1 fails it
with 55 near-dups — the "Sorry about the coffee" opening is unusable, however strong the joke.

## Wave 2 — low-overlap openings (12 candidates)

"My apologies / Pardon me / Forgive me" instead of "Sorry about the coffee", to dodge the
stock-title word cluster {sorry, about, the, coffee, on, your, keyboard}.

| # | Line (chars) | C1 | C2 | C3 | C4 | C5 | Tot | Collision |
|---|---|---|---|---|---|---|---|---|
| W1 | My apologies — I kneaded the keyboard, and the coffee mug was in the biscuits. (78) | 5 | 5 | 5 | 5 | 5 | 25 | FAIL — 41, max 0.43 |
| W2 | My apologies — the keyboard needed kneading, and the coffee mug stood in the biscuits. (86) | 5 | 5 | 5 | 5 | 4 | 24 | FAIL — 3, max 0.31 (also 86 chars, out of band) |
| W3 | My apologies — the mouse hid behind the coffee mug; the keyboard took the hit. (78) | 5 | 5 | 4 | 5 | 4 | 23 | FAIL — 1, max 0.33 ("My Apologies to the Keyboard") |
| W4 | My apologies — the cursor got away, but the keyboard caught the coffee. (71) | 5 | 4 | 4 | 4 | 4 | 21 | FAIL — 2, max 0.36 |
| W5 | My apologies — I weaned you off caffeine, one keyboard at a time, paw by paw. (77) | 4 | 5 | 5 | 4 | 5 | 23 | PASS — 0, max 0.19 |
| W6 | My apologies — I have nine lives, and the coffee mug just spent one of yours. (77) | 3 | 5 | 4 | 4 | 5 | 21 | PASS — 0, max 0.24 |
| W7 | My apologies — the 3 a.m. zoomies took the keyboard, and the coffee went with it. (81) | 5 | 5 | 4 | 5 | 4 | 23 | FAIL — 1, max 0.35 |
| W8 | My apologies — I mistook the coffee mug for my milk bowl, and the keyboard got the milk. (88) | 5 | 5 | 4 | 5 | 4 | 23 | FAIL — 4, max 0.33 (also 88 chars) |
| W9 | My apologies — I hunted the cursor across the keyboard; the coffee mug took the hit. (84) | 5 | 5 | 4 | 5 | 4 | 23 | FAIL — 1, max 0.31 (also 84 chars) |
| W10 | My apologies — the keyboard kept clicking, so I poured it a coffee. (67) | 5 | 4 | 5 | 3 | 5 | 22 | FAIL — 6, max 0.41 |
| W11 | Pardon me — I kneaded the keyboard, and the coffee mug was in the biscuits. (75) | 5 | 5 | 5 | 5 | 5 | 25 | FAIL — 8, max 0.36 |
| W12 | Forgive me — I kneaded the keyboard, and the coffee mug was in the biscuits. (76) | 5 | 5 | 5 | 5 | 5 | 25 | FAIL — 8, max 0.36 |

Wave-2 verdict: only W5 (23) and W6 (21) pass. The kneading line keeps failing because
"was in the biscuits" shares {i, the, coffee, and, keyboard, was} with the rival
"Sorry — I tasted your coffee, and the keyboard was the nearest bin" — "was" is a trap word.
Trap found: the short generic title "My Apologies to the Keyboard" ({my, apologies, to, the,
keyboard}) kills any short "My apologies ... the keyboard" line — a 12-word line sharing 4
words with it scores 0.31.

## Wave 3 — engineered: no "was", semicolons instead of "and", "stood" instead of "was"

| # | Line (chars) | C1 | C2 | C3 | C4 | C5 | Tot | Collision |
|---|---|---|---|---|---|---|---|---|
| X1 | Apologies — I kneaded the keyboard, and the coffee mug stood in the biscuits. (77) | 5 | 5 | 5 | 5 | 5 | 25 | FAIL — 2, max 0.32 |
| X2 | Sorry, human — I kneaded the keyboard twice today, and the coffee mug stood in the biscuits. (92) | 5 | 5 | 5 | 5 | 5 | 25 | FAIL — 5, max 0.33 (also 92 chars) |
| X3 | Forgive the cat — I kneaded the keyboard, and the coffee mug stood in the biscuits. (83) | 4 | 5 | 5 | 5 | 5 | 24 | FAIL — 1, max 0.30 exactly (also 83 chars) |
| X5 | Apologies — I kneaded the keyboard twice today; the coffee mug stood in the biscuits. (85) | 5 | 5 | 5 | 5 | 5 | 25 | PASS — 0, max 0.29 (but 85 chars, out of band) |
| X6 | Forgive the cat — the keyboard needed kneading; the coffee mug stood in the biscuits. (85) | 4 | 5 | 5 | 5 | 5 | 24 | PASS — 0, max 0.29 (but 85 chars, out of band) |
| X7 | Apologies — the mouse hid behind the coffee mug; the keyboard took the hit. (75) | 5 | 5 | 4 | 5 | 4 | 23 | PASS — 0, max 0.27 |
| X5a | Apologies — I kneaded the keyboard today; the coffee mug stood in the biscuits. (79) | 5 | 5 | 5 | 5 | 5 | 25 | FAIL — 1, max 0.31 |
| X6a | Forgive the cat — keyboard needed kneading; the coffee mug stood in the biscuits. (81) | 4 | 5 | 5 | 5 | 4 | 23 | PASS — 0, max 0.29 |
| X6b | Forgive the cat — the keyboard needed kneading; the mug stood in the biscuits. (78) | 4 | 5 | 5 | 5 | 5 | 24 | PASS — 0, max 0.27 |

## Final collision check (fresh, 2026-12-01 ~15:46 WIB)

Two sources, plain word-set Jaccard, computed in code:
- A: comp fetch, 2,029 embedded titles.
- B: /submissions endpoint page 1, newest 200 true entry lines.

| Candidate | A exact | A n>=0.30 | A maxJ | B exact | B n>=0.30 | B maxJ |
|---|---|---|---|---|---|---|
| X7 (winner) | 0 | 0 | 0.27 ("Coffee on the Keyboard") | 0 | 0 | 0.25 ("The keyboard baptised in coffee") |
| X6b (runner-up) | 0 | 0 | 0.27 ("The Cat Christened the Keyboard") | 0 | 0 | 0.25 |
| W5 | 0 | 0 | 0.19 | 0 | 0 | 0.19 |
| F1 | 0 | 0 | 0.24 | 0 | 0 | 0.24 |

## Winner

> Apologies — the mouse hid behind the coffee mug; the keyboard took the hit.

- 75 chars, one sentence, single period. Names coffee AND keyboard (C1 5 — the only
  collision-clean candidate that does), and describes the spill (the keyboard took the hit).
- Zero genuine regret: the mouse is the culprit, the cat was only hunting; no repair offered.
- Mouse-as-prey is deeply feline (hunting is core cat behaviour); the construction
  "hid behind the coffee mug; the keyboard took the hit" is fresh — no live entry pairs
  mouse-hiding with a keyboard taking the hit.
- Follows the proven winning pattern: ONE concrete image + twist in the final words
  ("took the hit"); 75 chars inside the proven 51–82 winning band.
- Runner-up: X6b (24/25) — "Forgive the cat — the keyboard needed kneading; the mug stood
  in the biscuits." Scores one point higher on C3/C5 but never names "coffee", so C1 is 4 —
  and C1 is the first-listed judge criterion. The C1=5 line is the stronger rank-#1 contender.
- X5 (25/25) and X6 (24/25) are kneading lines that pass collision but sit at 85 chars,
  outside the winning band; the 25/25 K1 fails collision with 55 near-dups.
- This line does NOT reuse the held line's opening or its beans/dishes twist; the
  coffee-keyboard opening is abandoned entirely per the rebuild brief.
