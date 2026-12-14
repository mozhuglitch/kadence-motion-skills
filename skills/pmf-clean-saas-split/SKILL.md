---
name: pmf-clean-saas-split
description: Use when building B2B SaaS promos, marketplace explainers, ad-tech/analytics diagrams, or commercial real-estate & local service listing videos in HyperFrames, Remotion, or EffectCraft.
---

# Clean SaaS Split & Diagram (`/pmf-clean-saas-split`)

Produce crisp, daylight-bright SaaS promos and commercial ads built on **40/60 live-UI splits**, **single saturated brand accents**, **interactive data diagrams**, and **closed-loop feedback arcs**.

*Grounded in re-analyzed benchmarks: Ad Auction Explainer (`WgiixDdqWd6yTZzljiyl.mp4`), founder.page (`play_720p (2).mp4`), and Harbour Lane Estates (`ads-property-listing-v2.mp4`).*

## Visual Tokens

```css
:root {
  --ground: #FAFAFA;           /* Or #F5F7FA slate-white / #FFFFFF */
  --surface-card: #FFFFFF;
  --hairline: #E2E8F0;
  --ink: #0F172A;
  --ink-muted: #64748B;
  --accent-cobalt: #0B66FF;    /* Ad-tech / SaaS primary */
  --accent-emerald: #1B6B46;   /* Verified revenue / property / success */
  --shadow-card: 0 20px 50px rgba(15, 23, 42, 0.08), 0 4px 12px rgba(15, 23, 42, 0.04);
}
```

- **Typography Pairing:** Geometric sans (`Inter` / `Plus Jakarta Sans` / `Geist`), tight `-0.03em` 2-line headlines (`56–72px`) with 1 accent-colored phrase (`"won an auction."`, `"One link."`, `"No screenshots."`).
- **Aspect & FPS:** `1920×1080` (or `1280×720`) at `30fps` or `60fps`.

## Signature Choreography & Primitives

1. **40/60 `SplitLiveUI` Sequence:** Pin left 40% to mono dot-eyebrow + 2-line accent headline + 1-line subcopy while right 60% executes live UI: handle claim typing (`founder.page/handle`), Stripe revenue heatmap grid (`$3,281/mo`), area chart draw (`11,508`), animated horizontal bar race (`Sep 2 → Sep 30`), and world map cluster bubbles (`615 → 739`).
2. **Diagram-to-Wireframe Morph & Closed-Loop Arc:** Morph a blurred accent seed into a mobile wireframe, fire a horizontal beam into a live 4-bar auction chart (`14 ms → 83 ms → < 100 ms`), fly the winning solid-blue ad block directly into the phone slot (`"Highest bid wins."`), then connect `Next ad` ↔ toggle panel (`Audience / Location / Interests`) via curved SVG bezier arcs carrying `● Click` and `● Purchase` pills (`"Smarter every time."`).
3. **Commercial Listing Cascade & Odometer Price Roll:** Open on full-bleed property hero with smooth odometer price counter (`£425,000`) → reveal 4 vertical spec cards left-to-right (`3 bed`, `2 bath`, `1,450 sq ft`, emerald-highlighted `Garden`) → fan 3 interior/exterior photos → tick 3 location checklist rows green → settle on clean agent CTA card (`Book a viewing`).

## Style Guardrails

- Keep every card crisp (`1px solid #E2E8F0` + soft multi-stop elevation shadow); never muddy white grounds with heavy gray gradients.
- Every UI panel must perform a visible action (toggle flip, bar rise, number tick, checklist check, or cursor click) within `1.5 s` of entering frame.
- Follow shared QA and render checks in [../product-motion-film/references/qa-checklist.md](../product-motion-film/references/qa-checklist.md).
