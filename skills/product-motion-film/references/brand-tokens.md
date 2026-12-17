# Brand Token Derivation

The original skill hardcoded `--accent-crimson: #E11D48` as a core token. Across the seven reference films **no designed film uses crimson**: the accents are purple→pink gradient, blue + green, sage, coral, pure black, and blue. An accent is read from the brand and committed to the film; it is never assumed.

## 1. Read the real system first

| Source | Take |
| --- | --- |
| Design system export (`figcraft`, `vectorcraft`) | colour styles, type styles, radii, shadows |
| Live app CSS | `--color-*` / `--accent-*` custom properties, `@font-face` families |
| App icon / wordmark SVG | the exact hex and the mark's true geometry |
| Marketing site | which colour actually carries CTAs (not which appears most) |

If two sources disagree, the **product UI wins** — the film must not show a button colour the app does not have.

## 2. Classify the accent

| Class | Hue range | Works on | Ratio on screen |
| --- | --- | --- | --- |
| Warm | crimson, coral, orange, amber | Cinema Dark, Paper | ≤ 6% of pixels |
| Cool | blue, indigo, violet | Soft Light, Cinema Dark | ≤ 8% (cool recedes, tolerates more area) |
| Organic | sage, forest, teal | Paper, Soft Light | ≤ 6% |
| Mono | black on light / white on dark | any | up to 12% |

The accent budget is a **pixel budget**, not a word count. Measure it: one full-width CTA pill at 88 px plus one accent word at display scale is roughly 3–4% of a 16:9 frame. Two more accent words and you are at the ceiling.

## 3. Derive the four colour roles

```css
:root {
  /* 1. ground  — never pure #fff or #000 at full bleed */
  --ground:            <brand surface, tinted 2–4% toward the brand hue>;
  /* 2. elevated surface — one step away from ground, same hue family */
  --surface:           <ground ± 4–6% lightness>;
  /* 3. ink — two tiers only; a third tier is what makes films look grey */
  --ink:               <contrast ≥ 12:1 against ground>;
  --ink-muted:         <contrast 4.5–6:1 against ground>;
  /* 4. accent — from the brand, rationed */
  --accent:            <brand primary>;
  --accent-deep:       <primary − 8–12% lightness, for gradients only>;
  --hairline:          <ink at 10–14% alpha on dark, 6–8% on light>;
}
```

Two ink tiers, not four. The reference films run a full-ink primary clause and a 35–45% ink secondary clause and nothing in between.

## 4. Register presets (from the measured set)

| Register | ground | surface | ink | ink-muted | accent |
| --- | --- | --- | --- | --- | --- |
| **Cinema Dark** | `#0A0A0D` | `#141418` | `#FAFAFA` | `#A1A1AA` | brand (coral `#FF4D3D` / violet `#7C5CFF` / crimson) |
| **Paper Editorial** | `#F5F1E8` | `#FBF7EE` | `#141414` | `#6B6B5E` | sage `#4C7A63` |
| **Soft Light** | `#F7F5FB` | `#FFFFFF` | `#09090B` | `#6B7280` | blue `#2563EB` / green `#16A34A` |
| **Photographic** | image | `rgba(255,255,255,0.9)` | `#FFFFFF` | `rgba(255,255,255,0.7)` | brand, held back |

These are ranges, not a palette to copy. They exist so you can recognise the register and then substitute the real brand values.

## 5. Type pairing

| Register | Display | UI / body | Notes |
| --- | --- | --- | --- |
| Cinema Dark | bold grotesque, tracking `-0.03em` | same family | One family, two weights. Weight contrast `800 / 500` |
| Paper Editorial | **serif display**, tracking `-0.01em` | sans | The only register that earns a serif; sans stays for product chrome |
| Soft Light | bold grotesque, tracking `-0.035em` | same family | Round terminals, high x-height |
| Photographic | heavy geometric display | sans | Type must survive on top of an image: add a scrim or drop to `rgba(255,255,255,0.96)` |

Pairing rule: **two families maximum**, and only if one is serif and the other is sans. A third family (mono) is permitted for code/terminal beats only, at micro scale.

## 6. Verify

- Body text ≥ 4.5:1, display text ≥ 3:1 against its actual ground (HyperFrames `check` reports contrast 7/7 when this holds).
- Accent text on accent ground fails at every size — use the accent as the ground with white ink, or as ink with no ground.
- Gradient fills: verify the *lightest* end of the gradient against the ground, not the midpoint.
- Print the palette at 100% and 12% scale — an accent that disappears at 12% is too weak for a wordmark.
