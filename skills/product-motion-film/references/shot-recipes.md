# V3 Shot & Transition Recipes

Copy-adaptable patterns for **HyperFrames (HTML + GSAP)** and **Remotion (React + TSX)** covering V1, V2, and V3 production techniques.

---

## 1. Blur-Resolve Staggered Title (Lands Dead Still)

```js
// HyperFrames / GSAP: words blur into crispness, hold motionless, exit cleanly
tl.fromTo(
  ".hero-title .word",
  { opacity: 0, filter: "blur(8px)" },
  { opacity: 1, filter: "blur(0px)", duration: 0.18, stagger: 0.065, ease: "power3.out" },
  0.15,
);
```

## 2. Cursor-Click Match Cut (Cause & Effect)

```js
tl.fromTo("#cursor", { x: 1480, y: 980, scale: 1, opacity: 1 }, { x: 960, y: 540, duration: 0.36, ease: "power3.out" }, 0.4)
  .to("#cursor", { scale: 0.86, duration: 0.07, ease: "power2.in" }, 0.78)
  .to("#cursor", { scale: 1, duration: 0.08, ease: "back.out(1.6)" }, 0.85)
  .fromTo("#next-panel", { opacity: 0, scale: 1.04 }, { opacity: 1, scale: 1, duration: 0.32, ease: "expo.out" }, 0.85);
```

## 3. Directional Motion-Blurred Whip (HyperFrames)

```html
<div id="root" data-composition-id="main" data-motion-blur="on" data-motion-blur-shutter="180">
```
```js
tl.to("#card-a", { x: -1600, opacity: 0, duration: 0.22, ease: "power3.in" }, 2.4)
  .fromTo("#card-b", { x: 1600, opacity: 1 }, { x: 0, duration: 0.34, ease: "power4.out" }, 2.52);
```

## 4. SplitLiveUI (40/60 Layout) & H.264-Safe Dark Cinema Surfaces

```css
:root {
  --ground-dark: #0A0A0D;
  --surface-card: #141418;
  --surface-well: #1B1B20;
  --hairline: rgba(250, 250, 250, 0.12);
  --ink-light: #FAFAFA;
  --ink-muted: #A1A1AA;
  --accent-primary: #E84A27;
  --ground-paper: #F5F2EB;
  --ink-paper: #141413;
}
```
- Left `40%` (`padding: 0 48px 0 96px`): mono eyebrow pill + 2-line tight headline (max 6 words, 1–2 accent or serif-italic words) + 1-line quiet sub.
- Right `60%`: real interactive UI card (`border-radius: 16px`, `1px solid var(--hairline)`, deep contact shadow `0 28px 60px rgba(0,0,0,0.65)`).

---

## 5. V2 Agency Grammar (PerspectiveWall, RadarBeam, SlotDrum, TelemetryArc, ParticleMark)

- **`PerspectiveWallReveal`:** `perspective: 1200px` with `rotateX(18deg) rotateY(-12deg) rotateZ(-8deg) scale(1.18)`. Rack `filter: blur(2px) -> blur(9px)` + `brightness(0.88 -> 0.45)` at beat handoff while foreground cards land dead still.
- **`RadarBeamFan`:** Anchor SVG emitter at bottom horizon; animate conic `clip-path: polygon(50% 100%, 50% 100%, 50% 100%, 50% 100%)` → `polygon(50% 100%, 6% 0%, 94% 0%, 50% 100%)` over `0.48s` `expo.out` to reveal fanned cards.
- **`SlotDrumVerdict` + `PillZoomMatchCut`:** Scroll 3 pills inside `overflow: hidden` drum with `blur(3px→0)`, land on winning pill, then zoom `scale: 1 → 4.6` (`power3.in`) directly into the incoming mobile stage pulling back (`3.0 → 1.0`, `expo.out`).
- **`TelemetryArcSync`:** Fly SVG/CSS dots along curved paths (`x: power2.out`, `y: back.out(1.2)`) into `tabular-nums` counters; join sequential cards with SVG bezier `strokeDashoffset` (`0.55s`, `power2.inOut`).
- **`ParticleMarkReform`:** Scatter ~180 deterministic particles from center (`expo.out`), converge into brand mark + thesis (`n = 1`), snap crisp SVG logo + CTA sheen.

---

## 6. V3 Production Recipes

### A. Zero-Cut Single-Canvas UI Morph (Ledgerly Pattern)
Transform one object across states without cutting away:
```js
// 1. Type sentence inside pill -> 2. Split into 3 pills -> 3. Expand into table -> 4. Slide drawer open
tl.to("#hero-sentence", { opacity: 0, y: -12, duration: 0.22, ease: "power2.in" }, 4.2)
  .fromTo(".overdue-chip", { scale: 0.7, opacity: 0 }, { scale: 1, opacity: 1, stagger: 0.08, duration: 0.35, ease: "back.out(1.4)" }, 4.35)
  .to("#invoice-card", { height: 340, borderRadius: 16, duration: 0.45, ease: "power3.inOut" }, 5.8)
  .fromTo("#reminder-drawer", { x: 40, opacity: 0 }, { x: 0, opacity: 1, duration: 0.4, ease: "expo.out" }, 7.6);
```

### B. Typewriter Caret + Lavender Highlighter Sweep + Circular Iris Portal (Hormozi Pattern)
```css
.highlight-mark {
  display: inline-block;
  padding: 2px 10px;
  border-radius: 6px;
  background: linear-gradient(90deg, #E9D5FF 0%, #E9D5FF 100%) no-repeat left center / 0% 100%;
}
```
```js
// Sweep highlight left-to-right, then expand dark dot into full white scene via clip-path
tl.to(".highlight-mark", { backgroundSize: "100% 100%", duration: 0.32, ease: "power2.out" }, 6.4)
  .fromTo("#iris-scene", { clipPath: "circle(1.2% at 34% 72%)" }, { clipPath: "circle(150% at 34% 72%)", duration: 0.65, ease: "expo.inOut" }, 18.0);
```

### C. 3D Webpage Flyover with Center-Band DoF (Opus 5.5 Pattern)
```css
.flyover-stage { perspective: 1400px; overflow: hidden; }
.flyover-plane {
  transform: rotateX(34deg) rotateZ(-8deg) scale(1.15);
  transform-style: preserve-3d;
}
/* Crisp middle horizontal band; top & bottom soft DoF overlay */
.dof-blur-mask {
  backdrop-filter: blur(7px);
  -webkit-mask-image: linear-gradient(to bottom, #000 0%, transparent 28%, transparent 72%, #000 100%);
}
```

### D. Swiss Graph-Paper Persistent Chrome + Polarity Flip (Lightspark Pattern)
```css
.swiss-grid-light {
  background-color: #FAFAFA;
  background-image: linear-gradient(rgba(0,0,0,0.04) 1px, transparent 1px),
                    linear-gradient(90deg, rgba(0,0,0,0.04) 1px, transparent 1px);
  background-size: 48px 48px;
}
.swiss-grid-dark {
  background-color: #111111;
  background-image: linear-gradient(rgba(255,255,255,0.05) 1px, transparent 1px),
                    linear-gradient(90deg, rgba(255,255,255,0.05) 1px, transparent 1px);
  background-size: 48px 48px;
}
```
Keep `.running-header` (`Brand | Descriptor`) and `1px` top divider pinned at identical screen coordinates across both themes.

### E. Odometer Counter + Glow Spline (Motionsites Pattern)
```tsx
// Remotion deterministic tabular-nums odometer
const count = Math.round(interpolate(frame, [0, 90], [20429, 1000000], {
  easing: Easing.out(Easing.exp),
  extrapolateLeft: "clamp",
  extrapolateRight: "clamp",
}));
<span style={{ fontVariantNumeric: "tabular-nums" }}>{count.toLocaleString("en-US")}</span>
```

### F. Closed-Loop Bezier Feedback Arc (Ad Auction Pattern)
```html
<svg viewBox="0 0 800 320">
  <path id="loop-top" d="M 180 120 Q 400 20 620 120" fill="none" stroke="#0B66FF" stroke-width="2" />
  <path id="loop-bot" d="M 620 200 Q 400 300 180 200" fill="none" stroke="#0B66FF" stroke-width="2" />
</svg>
```
Animate traveling status pills (`Click`, `Purchase`) along `#loop-top` using GSAP `MotionPathPlugin` or deterministic quadratic bezier interpolation in Remotion (`(1-t)^2 P0 + 2(1-t)t P1 + t^2 P2`).
