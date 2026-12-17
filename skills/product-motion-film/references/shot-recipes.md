# Shot & Transition Recipes

Copy-adaptable patterns for **HyperFrames (HTML + GSAP)** and **Remotion (React + TSX)**.

Two GSAP traps that cost the most time:

- `fromTo` defaults to `immediateRender: true`, so from-values paint at author time. When you tween the same element twice, pass `immediateRender: false` on the later call.
- Never put `transform` in CSS on an element GSAP also animates (`translateY(%)`, `scaleX(0)`). Use CSS for layout only and drive transforms from the timeline.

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

Mask-rise variant (the reference-set default for display type):

```css
.line { display: block; overflow: hidden; padding: 0.05em 0.03em 0.19em; margin: -0.05em -0.03em -0.15em; }
.line > span { display: block; }
```
```js
tl.fromTo("#h1 .line > span", { yPercent: 142 }, { yPercent: 0, duration: 0.46, stagger: 0.072, ease: "expo.out" }, 0.14);
```

## 2. Cursor-Click Match Cut (Cause & Effect)

```js
tl.fromTo("#cursor", { x: 1480, y: 980, scale: 1, opacity: 1 },
                  { x: 960, y: 540, duration: 0.36, ease: "power3.out" }, 0.4)
  .to("#cursor", { scale: 0.86, duration: 0.07, ease: "power2.in" }, 0.78)
  .to("#cursor", { scale: 1, duration: 0.08, ease: "back.out(1.6)" }, 0.85)
  // incoming screen pops in on the exact rebound frame
  .fromTo("#next-panel", { opacity: 0, scale: 1.04 }, { opacity: 1, scale: 1, duration: 0.32, ease: "expo.out" }, 0.85);
```

## 3. Directional Motion-Blurred Whip

```html
<div id="root" data-composition-id="main" data-motion-blur="on" data-motion-blur-shutter="180">
```
```js
tl.to("#card-a", { x: -1600, opacity: 0, duration: 0.22, ease: "power3.in" }, 2.4)
  .fromTo("#card-b", { x: 1600, opacity: 1 }, { x: 0, duration: 0.34, ease: "power4.out" }, 2.52);
```

## 4. SplitLiveUI (40/60 Layout Rules)

- **Left column (`40%`, `padding: 0 48px 0 96px`):**
  - Eyebrow capsule (18–22 px uppercase mono, `1px` border, status dot)
  - Headline (70–76 px at 1080p, max 6 words across 2 lines, 1–2 accent words)
  - 1-line quiet subcaption (26–28 px, `#A1A1AA` on dark / `#52525B` on light)
- **Right column (`60%`):** real UI window with `1px` 10–14% hairline, `border-radius 16px`, contact shadow `0 28px 60px rgba(0,0,0,0.65)`. It must never freeze: animate real typing, chip selection, progress fill, or row highlight inside.

## 5. Surface Tokens

See [brand-tokens.md](brand-tokens.md). The accent is derived from the brand, never hardcoded; the ground is never pure white or pure black at full bleed.

## 6. `PerspectiveWallReveal` (frame-0 workhorse)

Used at frame 0 by 2 of 7 reference films.

```css
.wall-stage { perspective: 1200px; }
.wall-plane { transform: rotateX(18deg) rotateY(-12deg) rotateZ(-8deg) scale(1.18); filter: blur(2px) brightness(0.88); }
```
```js
// columns drift on opposing Y speeds for the whole beat
tl.fromTo(".col-a", { yPercent: 0 },  { yPercent: -14, duration: 6, ease: "none" }, 0)
  .fromTo(".col-b", { yPercent: 0 },  { yPercent:  12, duration: 6, ease: "none" }, 0)
  // rack-focus the wall when foreground copy lands
  .to(".wall-plane", { filter: "blur(9px) brightness(0.45)", duration: 0.5, ease: "power2.inOut" }, 2.4);
```

## 7. Proof Devices

### `OdometerDestination`
Paint the destination first as a ghost layer at 12–18% ink, then roll the live numeral over it. The eye reads "arriving" instead of "counting".

```html
<div class="odometer">
  <span class="ghost">1,000,000</span>
  <span id="stat">0</span>
</div>
```
```css
.odometer { position: relative; font-variant-numeric: tabular-nums; }
.ghost { color: rgba(250,250,250,0.14); }
#stat { position: absolute; inset: 0; }
```
```js
const nf = new Intl.NumberFormat("en-US");
const target = 1000000;
tl.to({ v: 0 }, {
  v: target, duration: 1.25, ease: "expo.out",
  onUpdate() {
    document.getElementById("stat").textContent = nf.format(Math.round(this.targets()[0].v));
  },
}, 0.2);
```

### `VerifiedReceiptCard`
```js
// density grid = 16 cols x 7 rows, fills left-to-right as verification completes
tl.fromTo("#grid i",
  { opacity: 0, scale: 0.6 },
  { opacity: 1, scale: 1, duration: 0.22, ease: "power2.out",
    stagger: { each: 0.008, from: "start" } }, 0.55)
  .fromTo("#verified-pill", { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.6)" }, 0.9);
```

### `RankRaceList`
```js
// re-sort: each row's final rank decides its y; animate there, then light the winner
const ROW_H = 44;
rows.sort((a, b) => b.value - a.value).forEach((row, i) => {
  tl.to(document.getElementById("row-" + row.id), { y: i * ROW_H, duration: 0.7, ease: "power3.inOut" }, 1.2 + i * 0.04);
});
tl.to(document.getElementById("row-" + rows[0].id),
     { backgroundColor: "rgba(229,9,20,0.13)", duration: 0.3, ease: "expo.out" }, 1.9);
```

### `SparklineDraw`
```css
#spark path { stroke-linecap: round; }
```
```js
const p = document.querySelector("#spark path");
const len = p.getTotalLength();
gsap.set(p, { strokeDasharray: len, strokeDashoffset: len });
tl.to(p, { strokeDashoffset: 0, duration: 1.1, ease: "power2.inOut" }, 1.0);
```

### `DecisionGraph`
```js
tl.fromTo("#node-chosen", { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.34, ease: "back.out(1.7)" }, 0.3)
  .fromTo(".node-candidate", { scale: 0.7, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.26, stagger: 0.06, ease: "expo.out" }, 0.5)
  .fromTo(".edge", { opacity: 0 }, { opacity: 1, duration: 0.3, stagger: 0.05, ease: "power2.out" }, 0.6)
  .to("#node-promoted", { backgroundColor: "#4C7A63", color: "#ffffff", duration: 0.3, ease: "expo.out" }, 1.5);
```

### `ConnectedTimeline`
```js
document.querySelectorAll(".connector path").forEach((p, i) => {
  const len = p.getTotalLength();
  gsap.set(p, { strokeDasharray: len, strokeDashoffset: len });
  tl.to(p, { strokeDashoffset: 0, duration: 0.55, ease: "power2.inOut" }, 0.8 + i * 0.12);
});
// then a token travels the first path
tl.to("#token", {
  motionPath: { path: ".connector path", align: ".connector path", alignOrigin: [0.5, 0.5] },
  duration: 1.0, ease: "power1.inOut",
}, 1.4);
```

## 8. Super-Display Gradient Numeral

One per film, maximum.

```css
#money {
  font-size: 198px; font-weight: 700; letter-spacing: -0.045em; line-height: 0.9;
  background: linear-gradient(96deg, #FFD2BE 0%, #FF9AD5 42%, #A78BFA 100%);
  -webkit-background-clip: text; background-clip: text; color: transparent;
  filter: drop-shadow(0 0 42px rgba(167,139,250,0.38));
}
```
```js
tl.fromTo("#money", { opacity: 0, scale: 0.92, filter: "blur(10px)" },
                   { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.5, ease: "expo.out" }, 0.1);
```
Verify the **lightest** end of the gradient against the ground — a gradient that reads on black can vanish on paper.

## 9. Paper Editorial Two-Tone Headline

```css
.h1 { font-family: "Newsreader", Georgia, serif; font-size: 96px; line-height: 1.02; letter-spacing: -0.015em; color: #141414; }
.h1 em { font-style: normal; color: #4C7A63; }   /* accent line, not accent word */
```
```js
tl.fromTo(".h1 .line > span", { yPercent: 118 }, { yPercent: 0, duration: 0.52, stagger: 0.08, ease: "expo.out" }, 0.1);
```
The accent lives on a **whole line**, not a word — that is what separates the print register from the SaaS register.

## 10. Caption Lane

```css
#caption {
  position: absolute; left: 50%; bottom: 6.5%; transform: translateX(-50%);
  max-width: 78%; padding: 10px 22px; border-radius: 10px;
  background: rgba(8, 8, 12, 0.82); color: #ffffff;
  font-size: 19px; font-weight: 600; line-height: 1.3; white-space: nowrap;
}
```
```js
const cues = [
  [0.0, "Bedah film dengan AI, tanpa ribet."],
  [3.4, "Unggah, pilih referensi, selesai."],
];
cues.forEach(([t, text]) => {
  tl.set("#caption", { textContent: text }, t);
  tl.fromTo("#caption", { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.18, ease: "power2.out" }, t);
});
```
Use `textContent`, never `innerHTML`.

## 11. `PhysicalPayoff` — the live-action cut-in

```js
// UI beat resolves, then hard-cut to the physical object it produced
tl.to("#ui-stage", { scale: 1.06, duration: 0.5, ease: "power2.inOut" }, 1.8)
  .set("#photo-plate", { opacity: 1 }, 2.3)
  .fromTo("#photo-plate", { scale: 1.08 }, { scale: 1.0, duration: 0.9, ease: "power2.out" }, 2.3);
```
Rules: no wipe or morph into the photo — the cut *is* the transition. The physical object must be the one the UI just configured (same frame colour, same size, same artwork).

## 12. `BeforeAfterSplit`

```css
.split { display: grid; grid-template-columns: 1fr 1fr; height: 100%; }
.panel { position: relative; overflow: hidden; }
.panel .label {
  position: absolute; top: 16px; left: 16px; padding: 5px 10px; border-radius: 5px;
  background: rgba(8, 8, 12, 0.8); color: #ffffff; font-size: 13px; font-weight: 700; letter-spacing: 0.06em;
}
```
Both panels must be locked to the same camera position and crop, or the comparison is meaningless.
