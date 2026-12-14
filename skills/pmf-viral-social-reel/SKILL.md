---
name: pmf-viral-social-reel
description: Use when building 9:16 TikTok, Instagram Reels, or YouTube Shorts narrative essays, viral marketing breakdowns, or social-proof story reels in HyperFrames, Remotion, or EffectCraft.
---

# Viral Social Reel (`/pmf-viral-social-reel`)

Build high-retention **`1080×1920` (9:16)** vertical story essays driven by **rapid polarity flips**, **dual-voice serif/grotesque typography**, **0.4 s locked-keyword montages**, and **tilted X/LinkedIn social proof cards**.

*Grounded in re-analyzed benchmark: MotionVid.ai Viral Essay (`v23iy7mT1yi6pV8TLYHV.mp4`, 45 cuts @ 30fps).*

## Visual Tokens

```css
:root {
  --ground-paper: #F2F2F0;     /* Radial vignette edges for paper depth */
  --ground-dark: #09090B;      /* Cinema black contrast slam */
  --card-light: #FFFFFF;
  --card-dark: #141417;
  --accent-cobalt: #2563EB;    /* Locked keyword pill highlight */
  --accent-purple: #7C3AED;    /* Gradient/hook accent */
  --accent-green: #22C55E;     /* Growth arrow / metric lift */
}
```

- **Typography Pairing:**
  - **Setup / Narration Voice:** Editorial serif italic (*"why every time ChatGPT launches something,"*, *"is suddenly a"*, *"matched to that person's tone"*).
  - **Punch / Verdict Voice:** Heavy grotesque uppercase (`"IT'S NOT AN ACCIDENT"`, `"GOES LIVE"`, `"POSTS"`, `"IT'S NOT MAGIC"`, `"4,000 views"`).
- **Aspect & FPS:** `1080×1920` (`9:16`) at `30fps`. Keep all active text and cards inside safe zone `x: 72–1008px`, `y: 160–1660px`.

## Signature Choreography & Primitives

1. **0.4 s Locked-Keyword Rapid Montage:** Cycle 5–8 different social post authors (`Lena Fischer`, `Priya Desai`, `Grace Liu`) every `10–12 frames` (`0.35–0.40 s`) while locking one highlighted keyword pill (`ChatGPT` in solid `#2563EB`) dead-center in the frame.
2. **Tilted Social Proof Stack + Shallow DoF:** Render realistic dark & light X/LinkedIn post cards (avatar, `@handle`, post copy, reply/repost/like counters) tilted `±3–6 deg` in foreground over 2–3 blurred (`blur(6px)`) background cards.
3. **Zoom-Through Emblem Portal:** Scale a focal logo/emblem from `1.0 → 9.0` (`power3.in`) straight past the camera as a full-screen portal cut into the next polarity beat.
4. **Giant Watermark Numerals & Bracketed Stats:** Place huge low-opacity numerals (`1`, `5` at `12%` opacity) behind `"Step 1"` / `"And 5."`, pair falling `$` / bill graphics with `"a lot of budget on"`, and punch metrics inside crisp corner brackets (`┌ 4,000 views ┘`) with an upward `#22C55E` vector arrow.

## Style Guardrails

- Average shot length `1.8–2.8 s`; never hold a static vertical frame `> 3.0 s` without a card flip, keyword highlight, or polarity slam.
- Alternate light paper and dark black beats deliberately so viewers get constant visual reset across 30–120 s essays.
- Follow shared QA and render checks in [../product-motion-film/references/qa-checklist.md](../product-motion-film/references/qa-checklist.md).
