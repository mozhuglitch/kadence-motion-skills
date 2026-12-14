---
name: pmf-monochrome-matchcut-film
description: Use when crafting minimalist monochrome brand films, studio idents, poetic short animations, or 24fps shape-morph match-cut sequences in HyperFrames, Remotion, or EffectCraft.
---

# Monochrome Match-Cut Film (`/pmf-monochrome-matchcut-film`)

Direct poetic, design-forward **black-and-white (`#EAEAE7` / `#050505`)** short films built on **24 fps filmic cadence**, **massive negative space**, and **pixel-aligned shape-to-object match cuts**.

*Grounded in re-analyzed benchmark: `,comma` by Play Nice (`https://youtu.be/Q_ROGVLc4TA`, 1920×1080 @ 24fps, 25.42s).*

## Visual Tokens

```css
:root {
  --bone-white: #EAEAE7;       /* Warm gallery paper; subtle 1.5-2% film grain */
  --warm-stone: #DCDDD8;       /* Soft tonal shift for object depth */
  --ink-black: #050505;        /* Absolute contrast silhouette */
  --ink-mid: #404040;          /* Isometric extrusion shading only */
}
```

- **Color Discipline:** **Zero hue accents.** Strictly bone-white, warm neutral grey, and ink-black. All emphasis comes from scale, silhouette, and rhythm.
- **Typography:** Ultra-clean whisper-small grotesque (`14–20px` at 1080p) centered in vast negative space (`"Sometimes, I need a days off."`, `"Let's get back to work!"`), plus one heroic graphic glyph (`,`, `.`, `/`, or brand mark).
- **Aspect & FPS:** `1920×1080` at **`24fps`** for authentic tactile animation timing.

## Signature Choreography & Primitives

1. **Hero Glyph Seed → Object Morph:** Open on typed wordmark (`,comma`) collapsing into its core graphic shape (`,`). Hold `1.0 s` in clean space so the silhouette registers.
2. **Coordinate-Locked Shape Match Cuts:** On every cut, match the outgoing object's center coordinate, arc radius, or bounding rectangle to the incoming object:
   - `,` curve → turntable tonearm & stacked record plinth → overhead spinning vinyl disc
   - Spinning vinyl circle → tilted white coffee cup rim + falling black drop
   - Falling drop → crescent moon → square rain-streaked window → 3D pyramidal corridor
3. **24fps Rhythmic Beat Compression:** Start with unhurried `2.5–3.5 s` object morphs, then accelerate into `0.50–0.80 s` geometric cuts across repeating isometric grids (piano keys / architectural blocks shifting in luminance from dark to bright).
4. **Silence / Black Pause → Crisp Return:** Drop to near-total black with tiny centered copy (`"Let's get back to work!"`, `0.6–0.8 s`), snap back to the lone hero glyph on bone-white (`1.3 s`), and resolve cleanly on the studio mark.

## Style Guardrails

- Zero UI chrome, zero drop-shadow glow cards, zero color gradients.
- Verify every match cut at `cut - 1f`, `cut`, and `cut + 1f` to guarantee geometric continuity (shared center, radius, or silhouette tangent).
- Follow shared QA and render checks in [../product-motion-film/references/qa-checklist.md](../product-motion-film/references/qa-checklist.md).
