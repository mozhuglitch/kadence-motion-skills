---
name: product-motion-film
description: Use when directing, storyboarding, or building product launch films, SaaS explainers, vertical motion reels, UI walkthroughs, or brand promos in HyperFrames, Remotion, or EffectCraft (V3 master director & 8-style slash-command router).
---

# Product Motion Film (v3)

Direct modern product films, SaaS explainers, and motion essays built on **real product verbs**, **editorial typography**, **shared-object continuity**, and **causal transitions**—distilled from 17 frame-analyzed benchmark films across 8 production styles.

## 8 Production Styles (Slash-Command Router)

Pick a dedicated `/pmf-*` style skill directly via slash command or route from the brief below:

| Style Slash Command | Best For | Aspect & FPS | Ground Polarity & Accent | Core Signature Mechanic |
|---|---|---|---|---|
| `/pmf-dark-cinema-launch` | DevTools, AI platforms, hardware-to-cloud launches | `16:9` · `30/60fps` | `#0A0A0D` cinema charcoal + crimson/violet + serif italic | 3D tilted UI wall → rack-focus, Mac/iPhone lid match cut, radar cone, odometer + glow spline |
| `/pmf-editorial-paper-essay` | AI model releases, research benchmarks, founder essays | `16:9` · `30/60fps` | `#F5F2EB` warm paper ↔ `#080A12` flip + terracotta/lavender/sage | Whisper-thin rules, giant tabular serifs, woodcut + highlighter sweep, slot-drum → `4.6×` zoom |
| `/pmf-clean-saas-split` | B2B SaaS promos, marketplaces, real-estate & local ads | `16:9` · `30/60fps` | `#FAFAFA` / `#F5F7FA` crisp white + cobalt `#0B66FF` / emerald | 40/60 live UI split, auction bars → phone morph, closed-loop feedback arcs, 4-up spec cards |
| `/pmf-continuous-ui-choreography` | Workflow SaaS, AI agent MCP demos, desktop/glass apps | `16:9` · `30/60fps` | `#111112` dot-grid / `#F7F7F5` studio / `#EBF1FA` frosted glass | Zero-cut shared-object UI morphing, prompt-to-MCP pipeline, frosted app-orbit & doc split |
| `/pmf-swiss-grid-kinetic` | FinTech infra, security/verify APIs, 9:16 tech manifestos | `9:16` or `16:9` · `25/30fps` | `#FAFAFA` ↔ `#111111` graph grid or `#0B4FFF` electric blue slam | Persistent top chrome header, currency/value slot, live terminal settle, rapid channel swap |
| `/pmf-3d-showcase-flyover` | Design systems, web builders, template galleries, UI portfolios | `5:4` or `16:9` · `60fps` | `#F4F7FB` sky-light canvas + 3D perspective plane | Tilted webpage flyover with simulated DoF band, Z-fanned badges, fast full-scroll pullback |
| `/pmf-viral-social-reel` | 9:16 TikTok/Reels/Shorts social proof essays & narrative hooks | `9:16` · `30fps` | `#F2F2F0` paper ↔ `#09090B` black rapid alternation | `0.4s` locked-keyword rapid montage, tilted social cards, portal glyph zoom, watermark numerals |
| `/pmf-monochrome-matchcut-film` | Brand manifestos, studio idents, poetic minimal shorts | `16:9` · `24fps` | `#EAEAE7` bone white & `#050505` pure ink (zero color) | Frame-accurate silhouette/shape match cuts, `24fps` filmic rhythm, massive negative space |

---

## Core Principles (v3)

1. **Frame 0 is a hook, never solid black or a lone static logo.** Open inside `0.4–1.2 s` on a kinetic statement, cursor-typed pill, 3D tilted UI wall, or active hero glyph.
2. **Real UI verbs, never frozen screenshots.** Every UI beat executes an observable state change (typing, tab click, server/channel switch, invoice chase progress, slider scrub, counter roll) driven by a visible `4–7%` frame-height cursor or direct kinetic input.
3. **Titles land dead still.** Display lines enter briskly (`0.13–0.22 s` blur-resolve, mask wipe, or typewriter caret), hold motionless while UI acts (`0.5 s + 0.3 s/word`, `≥ 28 px` at 1080p), and exit in `40–50%` of entrance duration. Zero idle floating loops on titles or UI.
4. **Rationed accent & italic contrast.** Put brand accent color—or **editorial serif italic**—on at most 1–2 focal words per headline (`"Mid-task."`, `"One link."`, `"won an auction."`), plus active selection pills, progress tracks, and the closing CTA.
5. **Change stage scale or polarity on every beat.** Never cut between two consecutive shots of identical framing. Cycle across primitives or invert `#0A0A0D` ↔ `#FAFAFA` cleanly.
6. **Zero-cut shared-object continuity.** Prefer morphing or carrying a focal element (a pill splitting into 3 tags, a button expanding into a drawer, a comma curving into a vinyl record, a verdict pill zooming `4.6×` into an iPhone) over resetting the canvas with generic wipes.
7. **Continuous camera over box swapping.** Hold adjacent beats inside one camera rig via rack-focus (`blur(2→9px)` + `brightness(0.88→0.45)`), Z-depth zoom-through (`scale 1 → 4.6`), circular iris portal (`clip-path: circle()`), or overlapped camera glides (`180–260 ms` overlaps).
8. **Dark-theme compression discipline.** On dark canvases (`#0A0A0D`–`#121216`), separate surfaces with elevated fills (`#141418`–`#1B1B20`), `1px` `10–14%` hairlines, subtle dot/graph grids, and `2%` deterministic grain. Never use blurry neon blobs or full-screen linear dark gradients that band under H.264.
9. **Tight macro crops (`1.7–2.4×`) with negative space.** Zoom cleanly onto one active drawer, balance figure, or terminal settle so micro-labels read `≥ 26–28 px` at 1080p with `≥ 35%` quiet breathing margin.
10. **Ambient world vs. still foreground UI.** Background tilted perspective walls, radar light cones, falling particles, and horizon waves drift smoothly (`sine.inOut` / `linear`), while foreground UI cards and titles settle dead still (`expo.out`) until triggered.
11. **Persistent architectural chrome (when serializing).** For spec-sheet or manifesto videos, lock a `1px` top running bar (`Brand | Category`) and micro-section eyebrow across cuts so hard polarity flips feel unified rather than chaotic.
12. **Frame-rate fidelity (`24` / `30` / `60fps`).** Use `60fps` for silky UI flyovers and pointer choreography, `30fps` for crisp SaaS promos and 9:16 reels, and `24fps` for monochrome shape-morph films with filmic cadence.

---

## 7-Beat Narrative Spine (15–55 s)

| Beat | Share | Purpose & Stage Archetype |
|---|---|---|
| **1. Hook** | `~8%` | Kinetic statement, typed problem pill, tilted UI wall, or hero glyph (`KineticHook` / `PerspectiveWallReveal`) |
| **2. Reveal / Workspace** | `~12%` | Establish product identity & persistent stage (`SplitLiveUI`, `PromptPipeline`, or `GridToFullBleed`) |
| **3. Proof Verb 1** | `~15%` | Search, typing, filter, or discovery action in live UI (`SplitLiveUI` / `SingleCanvasMorph`) |
| **4. Proof Verb 2** | `~18%` | Core interaction at `1.6–2.4×` macro scale (`FocusedControlMacro` / `SlotDrumVerdict`) |
| **5. Contrast Flip** | `~12%` | Polarity inversion `#0A0A0D` ↔ `#FAFAFA` or electric brand slam (`ContrastFlipBeat` / `CircularIrisPortal`) |
| **6. Payoff / Scale** | `~23%` | Odometer metric + spline, multi-channel swap, connected bezier timeline, or full-page zoom-out |
| **7. Claim & End Card** | `~12%` | Particle/mark reform + centered wordmark + 1-line claim + cursor-clicked CTA (`BuiltEndCard`) |

---

## Shot Primitives & Transition Grammar

### 10 Shot Primitives
- `KineticHook` — Solid ground, tight-tracked display (`-0.02em` to `-0.04em`), optional serif italic or 1-word accent; morphs or collapses into Beat 2.
- `SplitLiveUI` — 40% left copy (eyebrow dot + 2-line accent headline + 1-line sub) / 60% right live interactive UI card.
- `FocusedControlMacro` — Isolated UI module scaled `1.6–2.4×` (auto-chase bar, terminal `agent.pay`, balance count-up, auction bars, checklist).
- `PerspectiveWallReveal` — 3D tilted multi-column UI/post wall (`rotateX(18deg) rotateY(-12deg) rotateZ(-8deg)`) → rack-focus drop behind foreground cards.
- `SingleCanvasMorph` — Zero-cut state progression where a pill splits into tags, expands into a list, slides open an action drawer, and pulls back to full dashboard.
- `TiltedDoFFlyover` — 3D pitched high-res webpage scrolling smoothly under a razor-sharp center focal band with top/bottom blur mask.
- `SwissGraphMonolith` — Persistent top running header + 1px hairline + subtle graph grid flipping cleanly between `#FAFAFA` and `#111111`.
- `RapidBurstMontage` — `0.35–0.50 s` locked-center keyword cuts cycling background social/proof cards before slamming into full-screen polarity text.
- `ContrastFlipBeat` — Hard cut or circular iris (`clip-path: circle()`) inverting background polarity (`1.5–2.5 s`) to reset rhythm.
- `BuiltEndCard` — Particle convergence or mark build + wordmark + 1-line claim + cursor-clicked CTA pill (`2.0–3.0 s` hold).

### 8 Transition Recipes
1. **Morph-Expand** (`8–18f @ 30fps`, `power3.inOut`): Pill or tile `border-radius` + `scale` expands into the next scene container.
2. **Directional Blur Whip** (`5–9f`, `power3.in` → `power4.out`): Slide with `12–20 px` directional motion blur peaking mid-move.
3. **Cursor-Click Match Cut** (`10–14f` travel + `4f` click): `4–7%` pointer clicks (`scale 1→0.86→1`), next state pops on rebound (`1.04→1`).
4. **Zoom-Through Portal** (`12f` track + `9f` `power3.in`): Camera accelerates past `2.5–4.6×` into a card, pill, or logo glyph into the next scene.
5. **Hardware-Lid / Frame Match Cut** (`10–14f`, `expo.inOut`): Device closes or pulls back in Z-space, matches silhouette to phone lock screen / opened device.
6. **Circular Iris Portal** (`12–16f`, `expo.out`): `clip-path: circle(0% → 150%)` expands from an existing chart dot or icon to invert ground polarity.
7. **Shape-Silhouette Match Cut** (`24fps` hard 0–1f cut): Outgoing object curve/position aligns pixel-for-pixel with incoming geometric object.
8. **Blur-Swap on Shared Ground** (`5f` out / `5f` in): Ground locks; outgoing blurs `0→8px` while incoming sharpens `8→0px`.

---

## Motion Curves & Timing Tokens (30 fps Baseline; ×2 frames for 60 fps, ×0.8 for 24 fps)

| Role | Duration (30 fps) | HyperFrames / GSAP | Remotion `Easing` / Spring |
|---|---|---|---|
| **UI / Card Entrance** | `12–18f` (`0.40–0.60 s`) | `expo.out` / `power4.out` | `Easing.bezier(0.16, 1, 0.3, 1)` |
| **Title Word Blur-In** | `4–6f`, stagger `2–3f` | `power3.out` + `blur(8px→0)` | `Easing.bezier(0.22, 1, 0.36, 1)` |
| **Container / Shared Morph** | `8–18f` (`0.25–0.60 s`) | `power3.inOut` | `Easing.bezier(0.65, 0, 0.35, 1)` |
| **Exit / Whip** | `5–9f` (`40–50%` faster than enter) | `power3.in` | `Easing.bezier(0.7, 0, 0.84, 0)` |
| **Premium UI Spring** | `~15f` settle | `back.out(1.2)` | `spring({ damping: 24, stiffness: 220, mass: 0.9 })` |
| **Pill / Badge Pop** | `~18f` settle | `back.out(1.6)` | `spring({ damping: 14, stiffness: 260, mass: 0.8 })` |
| **Odometer / Progress** | `24–45f` (`0.80–1.50 s`) | `expo.out` | `Easing.out(Easing.exp)` |

---

## Tooling Workflow

1. **Select Style & Aspect First:** Activate the matching `/pmf-*` style skill (or follow the router above) so palette, typography pairing, and rig rules are locked before coding.
2. **Extract & Verify Real Brand Assets (`vectorcraft`, `figcraft`):** Use official brand SVGs/PNGs and real design tokens rather than redrawing logos from memory.
3. **Capture or Build Real Product Interactions:** Run live routes at `2×` resolution or build faithful DOM/SVG components with real copy and deterministic state changes.
4. **Preview Contact Sheets Before Full Render:** Inspect beat keyframes and `cut - 1f / cut / cut + 1f` boundaries before final MP4 export.
5. **Post-FX / Motion Blur / Audit:** Enable `data-motion-blur="on"` in HyperFrames or `Trail`/`MotionBlur` in Remotion (or polish in EffectCraft), then verify output via `ffprobe` and [references/qa-checklist.md](references/qa-checklist.md).

## References

- Complete 17-video frame analysis archive: [references/video-breakdown-archive.md](references/video-breakdown-archive.md)
- Copy-adaptable V1–V3 code recipes (HyperFrames & Remotion): [references/shot-recipes.md](references/shot-recipes.md)
- Pre-render visual & craft QA checklist: [references/qa-checklist.md](references/qa-checklist.md)
