# Anti-Slop, Impeccable Craft & UI/Animation Fidelity (v4)

Consolidated from `antislop-ui`, `impeccable` (`craft-floor.md`), `improve-ui`, and `improve-animations` for product launch films and interactive UI reels.

## 1. Anti-Slop Visual Bans

Never ship these AI-template defaults in a film, opening, or end card:
- **No generic blue-purple gradients or blurred radial orbs** behind centered text on a flat void.
- **No decorative background grids / dot matrices** unless the subject is an engineering/blueprint/measurement tool.
- **No eyebrow pill badges above H1** (especially pill + border + glow + decorative dot) that duplicate what the headline already says.
- **No bento-grid mosaics** stuffed onto an End Card or feature beat just to fill space.
- **No glassmorphism everywhere** — reserve frosted blur for at most 1–2 focal surfaces (e.g. a floating dock or player bar) matching the real product.
- **No generic font substitution** — never introduce an unrelated display serif (`Georgia`, `Times`) or system font if the product's design system is 100% geometric/grotesque (`Plus Jakarta Sans`, `Inter`, etc.). Match the product's font weights and tracking verbatim.
- **No emoji as UI icons** — use the product's real SVG icon set or authored VectorCraft geometry with consistent stroke weight.

## 2. Impeccable Craft Floor for Motion Frames

- **Atmospheric Ground over Flat `#000` Void:** Dark scenes use the product's own depth tokens (e.g. `#09090B` obsidian + subtle directional brand/ambient wash + soft blurred media veil at 10–15% opacity + 2% deterministic film grain), never raw flat `#000000`.
- **Single Elevation Declaration:** Declare depth once per card — either a `1px` hairline border (`10–14%` ink) OR a soft offset shadow, never a `1px` border trapped under a heavy blurred halo.
- **Readable Scale & Measure:** Reading copy at 1080p stays `>= 28 px` (`>= 2.6%` of frame height); micro-labels/timestamps/chips stay `18–24 px` and carry `data-layout-ignore` when purely chrome/ornament.
- **Clean End Cards:** Centered or architectural split lockup with the **exact official app mark / SVG geometry** (verify stroke vs fill against the source SVG/PNG), 1 crisp claim, interactive cursor CTA tap, and platform/URL footer. Zero fake "Trusted By" bars or invented metrics.

## 3. Live App UI Fidelity (`improve-ui` Audit)

Before animating any product screen in HTML/CSS:
1. **Inspect the real product source read-only** (`lib/` / `src/` / `app/` / `tokens` / `assets/`). Never invent UI layouts from memory.
2. **Trace exact components & hierarchy:** Copy real brand colors, radii, navigation bars (e.g. floating pill dock, AppBar actions, segmented tabs), player transport controls, bottom sheets, and real labels verbatim.
3. **Verify asset truth:** Copy real icons, mascots, avatars, and media artwork into the film's `assets/` folder; never claim unshipped or forbidden features (e.g. offline download when caching is disabled).
4. **Proportional Scaling:** Mascots or character stickers inside wide showcase cards should scale cleanly (`~64–76 px`) for legibility, while in-chat message stickers stay compact at native chat scale.

## 4. Animation Physics & Smoothness (`improve-animations` Audit)

Grounded in Emil Kowalski's motion craft:
- **Never animate `left` / `top` / `width` / `height` on sheen or slide elements** if `transform` (`x`, `y`, `scaleX`, `scaleY`, `rotation`) can do it — sub-pixel transforms prevent integer-pixel stutter under seek-by-frame capture.
- **Never mix CSS `transform:` with GSAP transforms** on the same element (`gsap.set(el, ...)` outside the timeline or `tl.fromTo(...)` owns the full transform state).
- **Exponential ease-out for entrances (`expo.out`),** crisp `power3.in` for exits (40–50% faster than entrance), and `back.out(1.4–1.8)` only for small UI pills/cursors/mascots — never `bounce` or `elastic` on large layout containers.
- **No continuous scale-creep or breathing loops** on foreground UI or titles; ambient motion belongs to background media/walls (`sine.inOut` / `linear`).
- **Tactile click feedback:** Cursor travel (`power3.out`, `0.36–0.48 s`) → click compress (`scale: 0.955` over `80–100 ms`) → ripple + state change → rebound (`back.out(1.8)`).
