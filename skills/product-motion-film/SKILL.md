---
name: product-motion-film
description: Use when directing, storyboarding, building, or auditing modern SaaS, mobile-app, web-app, or media-platform product promo and launch films in HyperFrames, Remotion, EffectCraft, or VectorCraft. Version 4 unifies PMF v3's 7-beat motion grammar and quantitative video analysis (scripts/analyze_film.py) with anti-slop UI discipline (antislop-ui), impeccable craft floor, 1:1 live app UI fidelity (improve-ui), Emil Kowalski animation physics (improve-animations), and non-slop studio procedural BGM/Foley synthesis (-14 LUFS 2-pass mastering).
---

# Product Motion Film (v4)

Direct modern product launch and promo films built on **1:1 real product UI**, **brand-true typography**, **anti-slop visual craft**, **causal motion**, and **studio-grade tempo-locked audio**—never static screenshots, generic AI templates, or flat dark voids.

Calibrated against a seven-film reference set (measured evidence in [references/film-analysis.md](references/film-analysis.md)) and hardened across production mobile/web launch campaigns with HyperFrames, VectorCraft, EffectCraft, and `scripts/analyze_film.py`.

## Core Principles

1. **Frame 0 is a picture, not a blank.** Open inside 0.5–1.5 s on a bold kinetic statement, photographic triptych, live counter HUD, or tilted UI wall. Black is allowed—empty is not.
2. **Real UI verbs, never frozen screenshots.** Every UI beat executes an observable state change (typing, tab click, server switch, slider scrub, bottom-sheet reveal, odometer roll) triggered by a visible cursor or touch ripple.
3. **1:1 App UI & Brand Fidelity (`improve-ui` + `brand-tokens`).** Inspect the real app source read-only before building. Match exact design tokens, typography family (never inject an uninvited serif if the brand is 100% sans), official SVG mark geometry, and verified capabilities.
4. **Anti-Slop & Impeccable Craft (`anti-slop-craft`).** Zero blue-purple gradients, zero glowing orbs on void, zero decorative eyebrow pills above H1, zero bento-grid filler on end cards, and zero flat `#000` backgrounds—use atmospheric brand depth + blurred media veils + 2% film grain.
5. **Smooth Transform-Only Physics (`improve-animations`).** Animate GPU transforms (`x`, `y`, `scale`, `rotation`, `opacity`, `clip-path`) — never `left`/`top`/`width` on animated sheens, and never mix CSS `transform:` with GSAP transforms. Use `expo.out` entrances, crisp `power3.in` exits, and zero breathing loops on foreground titles.
6. **Titles land dead still.** Display lines enter briskly (0.13–0.22 s), hold motionless while the UI acts (`0.5 s + 0.3 s/word`), and exit in 40–50% of entrance duration.
7. **Rationed accent, brand-derived.** Apply the brand accent to at most 1–2 contrast words per headline, active pills, progress tracks, and the closing CTA (`<= 6–8%` frame pixel budget). See [references/brand-tokens.md](references/brand-tokens.md).
8. **Change stage scale on every cut.** Cycle across `KineticHook`, `SplitLiveUI`, `FocusedControlMacro`, `GridToFullBleed`, `ContrastFlipBeat`, `ProofDevice`, and `BuiltEndCard`.
9. **Continuous camera & shared-object continuity.** Hold adjacent beats with rack-focus, Z-depth zoom-through, iris portals, or directional motion-blurred whips rather than repetitive box swapping.
10. **Proof must be a device, not a claim.** Ship at least one on-screen proof mechanism (`OdometerDestination`, `VerifiedReceiptCard`, `RankRaceList`, `SparklineDraw`, `DecisionGraph`, `ConnectedTimeline`).
11. **Every beat carries intra-beat motion.** Ambient walls/backdrops drift cleanly while foreground UI acts; avoid > 1.5 s frozen stretches unless deliberately holding the closing brand card.
12. **Studio Audio & -14 LUFS Delivery.** Tempo-locked BGM (`128 BPM`) + harmonically-tuned organic Foley SFX (zero raw synth beeps/hiss), synced frame-accurately to timeline events and mastered via 2-pass `loudnorm` to `-14 LUFS` / `TP <= -1.0 dBTP`. See [references/audio-synthesis-foley.md](references/audio-synthesis-foley.md) and [references/audio-and-delivery.md](references/audio-and-delivery.md).

## Ground Registers

| Register | Ground | Ink | Type | Texture |
| --- | --- | --- | --- | --- |
| **Cinema Dark** | `#09090B` / `#0A0A0D` + ambient brand wash | `#FAFAFA` / `#A1A1AA` | Brand grotesque, tight tracking `-0.03em` | 2% grain, blurred media veil, `1px` 10–14% hairlines |
| **Paper Editorial** | `#F5F1E8` warm paper | `#141414` | Brand grotesque or editorial serif (only when earned) | `1px` 6–8% hairline rules, contact shadows |
| **Soft Light** | `#F7F5FB` / `#FAFAF7` tinted white | `#09090B` | Brand grotesque | Subtle radial wash, 0 UI noise |
| **Photographic** | Full-bleed product/media plate | `#FFFFFF` | Heavy geometric display | Scrim + depth of field |

## Type Scale (% of frame height @1080p)

Land each film in **at least three bands** so it reads as a brand commercial rather than an explainer:
- **Micro / label:** `18–24 px` (UI chrome/chips — mark `data-layout-ignore` if non-reading) or `27–32 px` (`2.5–3.0%`)
- **Body / claim:** `38–49 px` (`3.5–4.5%`, never under `28 px` for readable copy)
- **Headline:** `70–76 px` (`6.5–7.0%`)
- **Display:** `76–130 px` (`7–12%`)
- **Super-display:** `150–216 px` (`14–20%`)
- **Full-bleed statement:** `270–360 px` (`25–34%`)

## 7-Beat Narrative Spine

| Beat | Share | Purpose & Stage Archetype |
| --- | --- | --- |
| **1. Hook** | ~8–10% | Photographic triptych, live counter HUD (`0003 → 1002`), or `KineticHook` |
| **2. Reveal / Slams** | ~10–12% | Rapid polarity/feature slams or `GridToFullBleed` locked to BPM |
| **3. Proof Verb 1** | ~15% | `SplitLiveUI` showing real app navigation (dock morph, search, schedule) |
| **4. Proof Verb 2** | ~18% | `FocusedControlMacro` or dual-device spotlight (player controls + live sheet/chat) |
| **5. Contrast Flip** | ~12% | Polarity inversion `#09090B ↔ #F5F1E8` (`ContrastFlipBeat` asymmetric editorial spread) |
| **6. Payoff / Scale** | ~23% | Landscape/desktop payoff + ecosystem cards + `OdometerDestination` |
| **7. Claim & End Card** | ~12–15% | Official mark clapper/lockup + mascot + cursor-clicked CTA (`BuiltEndCard`) |

## Tech Stack & Libraries

| Layer | Tool / Library | Notes |
| --- | --- | --- |
| **Motion Engine (Primary)** | **GSAP `3.14.2`** (`gsap.min.js`) | Bundle locally (`assets/gsap.min.js`) inside HTML compositions so headless renders never depend on CDN access |
| **Composition & Render CLI** | **HyperFrames** (`npx hyperframes@0.10.41`) | `lint`, `check`, `snapshot`, `render --quality delivery` with `data-motion-blur="on"` |
| **Alt Motion Engine** | **Remotion** (React TSX) | Supported via [references/shot-recipes.md](references/shot-recipes.md) when building React-based video projects |
| **Vector & FX Assets** | **VectorCraft** & **EffectCraft** (MCP) | Export clean SVG marks/badges and depth/beam plates without rasterizing UI text |
| **Audio Synthesis** | **Node.js** (built-in ESM `fs`/`path`) | Zero-dependency 48 kHz 16-bit stereo WAV synthesis for BGM & Foley SFX |
| **Mastering & Muxing** | **FFmpeg** & **FFprobe** | 2-pass `loudnorm` (`-14 LUFS`, `TP <= -1.0 dBTP`, `linear=true`) + `+faststart` |
| **Video QA Harness** | **Python 3** + **`numpy`** | Required for `scripts/analyze_film.py` (Frame-0 ink, 10 fps motion energy, dead holds, loudness) |

## End-to-End Tooling & QA Workflow

1. **Audit source & tokens read-only:** Extract exact brand colors, fonts, SVG marks, and real UI structures from the product repo (or `vectorcraft` / `figcraft`). Never mutate the source repo; build the film in a separate workspace.
2. **Storyboard & prototype beats:** Use [references/shot-recipes.md](references/shot-recipes.md) and [references/anti-slop-craft.md](references/anti-slop-craft.md). Keep compositions modular (`< 300` lines per HTML file where possible).
3. **Preview & lint before full render:**
   - Run `npx hyperframes@0.10.41 lint` and `npx hyperframes@0.10.41 check` (`0` runtime/layout/motion/contrast/craft/audio errors).
   - Capture keyframes with `hyperframes snapshot` across every beat and cut boundary (`contact-sheet-1.jpg`, `contact-sheet-2.jpg`) and inspect visually with `read_file`.
4. **Synthesize & sync studio audio:** Generate 48 kHz stereo BGM + harmonically-tuned Foley SFX ([references/audio-synthesis-foley.md](references/audio-synthesis-foley.md)), verify zero track overlap in `index.html`, and match timestamps to GSAP tweens.
5. **Render, normalize & run `analyze_film.py`:**
   - Render with `data-motion-blur="on"` (`--quality delivery`).
   - Run 2-pass `ffmpeg loudnorm` (`I=-14.0:TP=-1.6:LRA=5`, `linear=true`).
   - Verify with `python scripts/analyze_film.py out/final.mp4` (`ANALYZE_EXIT=0`) and the full [references/qa-checklist.md](references/qa-checklist.md).

## References

- Empirical 7-film measured benchmark & v4 fixes: [references/measured-benchmarks.md](references/measured-benchmarks.md)
- Anti-slop, Impeccable craft, UI & animation fidelity: [references/anti-slop-craft.md](references/anti-slop-craft.md)
- Studio audio synthesis, Foley SFX & `-14 LUFS` mastering: [references/audio-synthesis-foley.md](references/audio-synthesis-foley.md)
- Seven-film teardown & measured evidence: [references/film-analysis.md](references/film-analysis.md)
- Brand token derivation: [references/brand-tokens.md](references/brand-tokens.md)
- Audio targets & delivery matrix: [references/audio-and-delivery.md](references/audio-and-delivery.md)
- Shot recipes (HyperFrames GSAP & Remotion TSX): [references/shot-recipes.md](references/shot-recipes.md)
- Delivery QA checklist: [references/qa-checklist.md](references/qa-checklist.md)
- Reference archive: [references/video-breakdown-archive.md](references/video-breakdown-archive.md)
