# Seven-Film Teardown

Measured with `scripts/analyze_film.py` (ffprobe + 10 fps raw-frame differencing + `ebur128`). Frame-delta values are mean absolute luma difference on a 128×72 grayscale sample, so they are comparable between files but not to pixel-domain metrics.

## Spec table

| # | File | Product | Dur | Res | fps | Audio | LUFS (TP) | Motion mean / p90 | Hard cuts | Dead holds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | play_720p (1) | motionsites.ai | 54.30 s | 1280×720 | 30 | **none** | — | 5.7 / 14.3 | 0 | 2 (3.1 s, 2.6 s) |
| 2 | play_720p (2) | founder.page | 20.00 s | 1280×720 | 60 | **none** | — | 1.9 / 5.0 | 0 | 0 |
| 3 | play_720p (3) | Ren (ren.so) | 29.78 s | 1280×720 | 60 | aac | −14.1 (−1.1) | 7.7 / 19.7 | 5 | 1 (1.6 s) |
| 4 | play_720p (4) | RedShip | 30.12 s | 1280×720 | 30 | aac | −17.4 (−3.1) | 3.6 / 10.1 | 1 | 3 (3.4 / 2.6 / 3.2 s) |
| 5 | play_720p (5) | the print | 29.10 s | **720×720** | 60 | aac | −14.1 (−0.3) | 11.6 / 29.0 | 1 | 0 |
| 6 | WhatsApp Video | Lunar Project | 23.18 s | 1280×720 | 60 | aac | **−23.8 (−7.5)** | 2.4 / 2.5 | 0¹ | 7 (all 1.6–3.3 s) |
| 7 | play_720p | stock before/after | 12.10 s | 1280×720 | 59.94 | aac | −14.2 (−2.2) | 7.2 / 14.2 | 3 | 1 (1.6 s) |

¹ The scene detector finds no cuts because every transition in this file is a hard page swap on a near-identical pale ground; energy spikes at 17.1–17.3 and 19.8–19.9 mark the only two visible cuts. Treat as ~6 beats.

**Headline findings**

- **Half the set has no black frame at all**, and none of the six designed films uses the crimson accent the skill had hardcoded. The accent in the set runs purple-gradient (motionsites), blue + green (founder.page), sage (Ren), coral (RedShip), pure black (the print), blue (Lunar).
- **Frame 0 fails the hook test in 3 of 7**: Lunar opens on an empty pale gradient carrying only a browser strip and a caption pill, founder.page opens on an empty tinted white, and the stock reel opens on two blank panels. The four that pass open on a tilted UI wall, a moving particle field, or a display-scale word. (Editorial call — `analyze_film.py` only flags truly empty frames, because chrome bars and panel edges count as structure. Lunar measures 4.8% ink and founder.page 1.2%, so the script catches founder.page as *thin* and passes Lunar.)
- **Two of seven ship with no audio track**, and two of the five that have audio miss the −14 LUFS social target by 3.4 and 9.8 LU. Only 3/5 are delivery-ready.
- **Cut count is not a quality signal.** The most premium film (founder.page) has zero cuts in 20 s and never goes still; the weakest (Lunar) has seven static pages. What separates them is intra-beat motion, not cut frequency.
- **Live-data proof is the dominant persuasion device**: present in 4 of 7 films, absent from the original skill entirely.

## Film notes

### 1. motionsites.ai — 54.3 s, silent, Cinema Dark

`PerspectiveWallReveal` at frame 0 (tilted grid of template cards, opposing column drift) → "One command. No API key." beside a real terminal (`cli cloud mcp add motionsites --scope …`) → a lone "Today," in ultra-light display → **the money beat**: `● MONTHLY VISITORS · LIVE` pill, a ghosted `0,830,182` rolling to `1,000,000` in a peach→pink→purple gradient with bloom, "visitors in one month." in two-tone grey, a real traffic curve drawing under it → 4×4 template grid → "One million people exploring a new way to build for the web." → "To every designer." → "Building with us — thank y" blurring out → wordmark + particle field + `1M and counting` + `motionsites.ai` pill.

Teaches: a 54 s film survives on **exactly two long holds** (3.1 s on the terminal line, 2.6 s on the thank-you), both placed where new information is arriving. Zero hard cuts. Super-display type at **18.3% of frame height** — 2.7× the top of the skill's old headline band.

### 2. founder.page — 20 s, silent, Soft Light

Logo → "Your handle. / Your page." with a real typed input and Claim button → profile card pop → "Every project. One link." → **`VerifiedReceiptCard`**: `$3,154 /mo` rolling to `$3,281`, `✓ Verified with Stripe` pill, a teal density grid filling in, seven real provider chips (Stripe, Paddle, Polar, Lemon Squeezy, Creem, Dodo, Whop) → "Real visitors. Counted by clicks.page" with `11,512 visitors/mo`, `▲ 24%` and a drawn sparkline → **`RankRaceList`** "The race is on" re-sorting → "Get found by the internet." with a dotted world map and country pins → "Show it off anywhere." with an OG card → end card.

Teaches: **zero hard cuts, zero dead stretches, mean motion 1.9** — the smoothest file in the set is a continuous camera carrying seven proof verbs. Every beat has a measurable number in it. Headline band 6.7%, end claim 2.8%, micro-labels ~2.1% (below the old 26–28 px floor, and correct for a label).

### 3. Ren — 29.78 s, Paper Editorial

Black + falling pills, "Everyone swears it works." → cream paper, **serif display** "Does it work / for you?" → mark `∩` + "Ren runs a trial of one." → graph-paper ground, "The rules are set up front." with three spec pills (Omega-3 2 g daily / Resting heart rate / Target −1.7 bpm) → "One tap" + cursor + `Taken` → **black dip 13.65–16.0 s** → "an answer" at full-bleed serif with a phone emerging and a `WORKED` pill and "99% likely th…" → "Resting heart rate **down 3.1 bpm**" with an ECG trace and a real phone results card → "It learns, then picks your next test." with a **`DecisionGraph`** (Omega-3 ✓ → Magnesium glycinate promoted from four candidates) → "n = 1" on black → end card mark + Ren + ren.so.

Teaches: the **paper register is a complete grammar**, not a variant — warm ground, serif display, sage accent, hairline rules, 35%+ negative space, two-tone two-line headlines. Two-line serif block reaches **33% of frame height**. A black dip is used as a scene transition rather than a wipe.

### 4. RedShip — 30.12 s, Cinema Dark

`PerspectiveWallReveal` of blurred Reddit cards behind "Reddit **is a goldmine** for customer acquisition" → "But Reddit **marketing is hard**" with three problem cards flying in and a `REMOVED BY MODERATORS` stamp → cut at 10.0 → giant "RedShip" + illustrated mark on a horizon wave → three reply cards → "and helps you **reply in seconds**" over a thread mock → "One reply keeps **paying**" Day 1 → "One reply keeps **paying off**" with a **`ConnectedTimeline`**: Day 1 / Week 2+ / Month 3+, wavy coral connectors, each column a real post card + bold sub-claim + muted caption → wordmark + particles → end card.

Teaches: how long a brand hold can be. Three holds of 2.6–3.4 s, including a 3.2 s end card, and it still reads as premium because the horizon wave and particle field drift at 0.1–0.4 frame-delta — alive, not frozen. Coral (not crimson) on navy, one cut in 30 s.

### 5. the print — 29.10 s, **1:1 square**, Photographic

`develop.` in heavy geometric display on cream with a visible cursor, "from screen to wall." → a dark video card → real photography (a stone arch on a grassy hill) → frosted-glass search overlay → iridescent orb → iPhone lock screen over a blue motion-blur streak → a real Safari window of the product page with the print, frame swatches, a 30×40 / 50×70 / 70×100 segmented control, `$129`, and an `Order print` button → `Printing 92%` → **the physical payoff**: the framed print on a wall, then in two hands.

Teaches: the **`PhysicalPayoff`** beat — a live-action plate that is literally the object the UI just configured, cut against the UI with no transition ornament. Also the only square deliverable in the set, and the highest motion energy (mean 11.6, p90 29.0) with **zero dead stretches in 29 s**.

### 6. Lunar Project — 23.18 s, Soft Light + caption lane

"Butuh AI chat tanpa login?" → "Free AI chat for coding & research." → "Tiga model AI **siap pakai**" with chat and model-selector cards → "Fokus coding dan riset teknis" → "10 Bahasa. Riwayat lokal." → a single dark beat, "Bukan sekadar chat. **Tanpa akun.**" → "Mulai sekarang" end card. Every beat carries a **burned-in Indonesian caption pill** at bottom-centre. Browser chrome strip with "Coming Soon · Developer: …" is present throughout.

Teaches, mostly by counter-example: **seven static pages** (motion mean 2.4, p90 2.5, seven dead stretches of 1.6–3.3 s) read as a deck, not a film — there is no camera drift, no cursor, no count, and the only two energy spikes in 23 s are its two hard cuts. And at **−23.8 LUFS / −7.5 dBTP** it plays ~10 LU under every social platform's target, so it will be inaudible on a phone.

Teaches by example: the **caption lane**. A dark rounded pill, ~18–20 px, bottom-centred at roughly 6% from the frame bottom, ≤ 8 words, swapped per beat. The original skill never mentioned captions at all.

### 7. Stock before/after reel — 12.10 s

A `BeforeAfterSplit`: two locked panels, matched framing, a metadata bar reading `Frame by Frame remake`, a cursor moving between panels, content swapping in both simultaneously.

Teaches: the split-screen comparison as a first-class primitive (remakes, restorations, diffs), and that a 12 s cut needs only 4 beats.

## What the skill was missing

| Gap | Evidence | Now in |
| --- | --- | --- |
| Light, paper, and photographic registers | 6/6 designed films are non-crimson; 2 are essentially white, 1 warm paper, 1 photographic | **Ground Registers** (4), rule 6 rewritten |
| Super-display type band | motionsites 18.3%, Ren 33%; skill topped out at 56–72 px (5.2–6.7%) | **Type Scale** table, 6 bands |
| Serif display typography | Ren's entire register | Ground Registers, Type Scale |
| Live-data proof devices | 4/7 films; skill only said "never invent mock stats" | **Proof Devices** (6 recipes) |
| Perceptual split between camera-driven and cut-driven films | founder.page 0 cuts / 20 s vs Lunar 7 static pages | Cadence by duration, Hold Policy |
| Hold policy | Premium films hold 2.6–3.4 s legitimately; Lunar's identical holds are defects | **Hold Policy** with a measurable threshold |
| Audio and loudness | 2/7 silent; 2/5 under −14 LUFS; skill had no audio section at all | **Audio & Loudness** in `audio-and-delivery.md` |
| Aspect ratio and safe areas | one 1:1 deliverable; all others 16:9 | **Delivery Matrix** |
| Caption lane | Lunar's burned-in pill | **Caption Lane** spec |
| Brand-derived accent | zero films use the hardcoded crimson | rule 4, `brand-tokens.md` |
| Perspective wall as a primitive | frame 0 of 2/7 films | `PerspectiveWallReveal` |
| Physical payoff / live-action cut-in | the print's entire second half | `PhysicalPayoff` |
| Before/after split | the stock reel | `BeforeAfterSplit` |
| Executable QA | checklist was prose only | `scripts/analyze_film.py` |
