---
name: pmf-3d-showcase-flyover
description: Use when showcasing landing pages, website builders, design systems, template marketplaces, or multi-screen UI portfolios with 3D perspective camera flyovers and depth-of-field tilt in HyperFrames, Remotion, or EffectCraft.
---

# 3D Showcase Flyover (`/pmf-3d-showcase-flyover`)

Present finished web apps, design systems, and template galleries with **cinematic 3D planar tilt-flyovers**, **simulated center-band Depth of Field**, **Z-fanned floating cards**, and **high-speed full-scroll pullbacks**.

*Grounded in re-analyzed benchmarks: Opus 5.5 (`video.c1c2a37f.mp4`, 5:4 @ 60fps), plus 3D showcase sequences from Motionsites (`video.3ebc4180.mp4`) and Motion Studio (`Rn7KNI7ssEB1iBz8VdOR.mp4`).*

## Visual Tokens

```css
:root {
  --ground-sky: #F4F7FB;
  --surface-glass: rgba(255, 255, 255, 0.86);
  --ink: #0F172A;
  --ink-muted: #64748B;
  --shadow-float: 0 24px 60px rgba(15, 23, 42, 0.14);
}
```

- **Typography Pairing:** Editorial serif italic accents paired with crisp geometric sans (`"Design with Opus 5.5 & more"`, `"1 Prompt. One site closer."`, `"You'll need Opus 5.5, for this level of quality"`).
- **Aspect & FPS:** `1440×1152` (5:4), `1920×1080` (16:9), or `1080×1080` at **`60fps`** (mandatory for silky 3D camera glides and scroll velocity).

## Signature Choreography & Primitives

1. **Tilted 3D Webpage Flyover + Center-Band DoF:** Place a full-height high-res webpage inside `perspective: 1400px` rotated `rotateX(32–38deg) rotateZ(-6 to -10deg)`. Glide `translateY` smoothly along the page while layering a DoF blur overlay (`backdrop-filter: blur(7px)` with `-webkit-mask-image: linear-gradient(to bottom, #000 0%, transparent 28%, transparent 72%, #000 100%)`) so only the active focal row stays razor-sharp.
2. **Z-Space Badge & Photo Card Fan:** Pop floating app icons, star badges, or square media cards outward (`translateZ(40–90px)` + counter-tilt) directly above the scrolling surface (`"Real Prompts / Real Results"`).
3. **Hyper-Fast Full-Scroll Pullback → Hero Lock:** Pull the camera straight up (`scale 1.15 → 0.35` while scrolling `0 → fullHeight` over `0.8–1.0 s`, `power3.inOut`) to reveal the entire architecture of the page in one breath, then snap cleanly back into framed hero position (`"You'll need Opus 5.5, for this level of quality"`) with orbiting corner badges.
4. **Angled Multi-Reel / Bento Wall Variant:** Arrange 8–12 vertical 9:16 reels or site cards in staggered columns tilted in 3D, gliding smoothly past the lens before zooming onto 1 hero card (`GridToFullBleed`).

## Style Guardrails

- Always render at `60fps` (or enable `data-motion-blur="on"` in HyperFrames) so high-speed 3D flyovers never strobe.
- Use `2×` resolution screenshots/DOM textures inside the tilted plane so angled text never pixelates during macro flyovers.
- Follow shared QA and render checks in [../product-motion-film/references/qa-checklist.md](../product-motion-film/references/qa-checklist.md).
