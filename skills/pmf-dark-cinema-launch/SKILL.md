---
name: pmf-dark-cinema-launch
description: Use when creating dark-mode product launch films, developer tool promos, AI platform milestone reels, or hardware-to-cloud trailers in HyperFrames, Remotion, or EffectCraft.
---

# Dark Cinema Launch (`/pmf-dark-cinema-launch`)

Direct dark-cinema hardware, developer, and AI launch films combining **matte `#0A0A0D` surfaces**, **editorial serif italic contrast words**, **3D perspective UI walls**, and **telemetry/hardware match cuts**.

*Grounded in re-analyzed benchmarks: Hoplite (`video.774f655d.mp4`), RedShip (`play_720p (4).mp4`), and Motionsites 1M (`video.3ebc4180.mp4` / `play_720p (1).mp4`).*

## Visual Tokens

```css
:root {
  --ground: #0A0A0D;           /* Solid matte cinema dark + 2% grain; never linear full-screen gradient */
  --surface-card: #141418;
  --surface-well: #1B1B20;
  --hairline: rgba(250, 250, 250, 0.12);
  --ink: #FAFAFA;
  --ink-muted: #A1A1AA;
  --accent: #E84A27;           /* Or #A855F7 violet / #EF4444 coral */
  --success: #22C55E;
}
```

- **Typography Pairing:** Tight grotesque sans (`Inter`/`Geist`, `-0.03em`) + **editorial serif italic** (`Instrument Serif` / `Newsreader` italic) on 1–2 focal contrast words (*"Mid-task."*, *"lid."*, *"with them."*, *"developer."*). Tracked uppercase mono (`11–13px`, `+0.14em`) for timestamps/tags (`MON · 11:47 PM`, `WHEN YOUR MAC SLEEPS`, `MONTHLY VISITORS · LIVE`).
- **Aspect & FPS:** `1920×1080` at `60fps` (hardware/pointer fluidity) or `30fps`.

## Signature Choreography & Primitives

1. **Perspective Wall → Rack-Focus Drop:** Tilt a multi-column UI/bento wall (`rotateX(18deg) rotateY(-12deg) rotateZ(-8deg) scale(1.18)`), drift columns at staggered Y speeds, then rack `filter: blur(2px→9px)` + `brightness(0.88→0.45)` as foreground headline and 3 problem cards snap dead still (`expo.out`).
2. **Hardware-Lid / Device Match Cut:** Frame MacBook workspace → close lid (`rotateX` silhouette collapse) while task pills detach upward with accent sparks → match cut to iPhone lock screen notification (`"7:02"`) → open lid (`"It's already done"` + green `Squash and merge`).
3. **Radar Cone / Cloud Handoff:** Anchor brand mascot/icon at center-bottom horizon wave; sweep conic `clip-path: polygon(...)` beam (`0.48s`, `expo.out`) to reveal 3–4 fanned cards, or animate `On This Mac ──●── Cloud` dotted packet transfer + 4-step checkpoint list.
4. **Live Odometer + Glow Spline Pullback:** Drive a huge `tabular-nums` counter (`0,020,429 → 1,000,000`, `Easing.out(Easing.exp)`) atop a glowing rising SVG spline, then zoom camera smoothly back (`scale 2.2 → 1.0`) to reveal the full bento gallery + persona callouts (`"To every developer / designer / founder"`) + particle finale.

## Style Guardrails

- Never use fuzzy radial neon blobs behind dark cards; separate layers with `1px` `12%` hairlines, luminous card artwork, and `2%` grain.
- Keep faint atmospheric watermarks (clock numerals `12:29 → 6:43`, skyline silhouettes) below `12%` contrast so foreground serif/sans titles pop cleanly.
- Follow shared QA and render checks in [../product-motion-film/references/qa-checklist.md](../product-motion-film/references/qa-checklist.md).
