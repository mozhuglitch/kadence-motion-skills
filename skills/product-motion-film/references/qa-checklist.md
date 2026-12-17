# Product Motion Film QA Checklist

Run before delivering final frames or rendering final MP4. Items marked **[gate]** block delivery.

## 1. Frame 0 is a picture **[gate]**
Frame 0 must already carry an image: a moving field, a tilted UI wall, a display-scale word, or a real product plate. Never a blank ground, a lone small logo, or an empty gradient.

*Why it is a gate: 3 of the 7 reference films fail this, and they are the three weakest openings in the set.*

The script's `--frame0` check is mechanical: it flags genuinely empty frames only (ink < 0.8% of pixels). Chrome bars, panel edges and gradients count as structure, so it will pass a frame that is technically occupied but editorially dead. Treat `thin` as "look at it yourself", and treat a script `ok` as permission to look, not as a pass on this item.

## 2. Type scale spans at least three bands **[gate]**
Confirm the film lands in **three or more** of: micro 2.5–3%, body 3.5–4.5%, headline 6.5–7%, display 7–12%, super-display 14–20%, full-bleed 25–34% of frame height.

A film that lives entirely in the 6–7% band reads as an explainer regardless of how good the motion is.

## 3. Type legibility by tier
- Body / claim lines: ≥ 26–28 px at 1080p (≥ 2.6% frame height).
- Micro-labels, eyebrows, chips, captions: 18–24 px is legitimate and correct — do not inflate them to satisfy a flat floor; the floor applies to *readable copy*, not to labels.
- Everything still legible on a 360 px mobile preview.

## 4. Hero stage fill
Main UI window or isolated control covers ≥ 40–60% of frame width/height. No tiny UI box floating in empty space.

## 5. Stillness after landing
Once a title arrives it stays dead still until its exit. No subtle breathing or drifting loops on titles or UI. Ambient world elements (walls, waves, particle fields) may drift.

## 6. Intra-beat motion **[gate]**
No 1.5 s window where the frame is unchanged and no new information has landed.

- Defect: 15 consecutive 10 fps samples with mean frame-delta < 1.2.
- Legal hold: any length, at the closing brand hold, or while new information lands (type resolving, counter arriving, cursor travelling).
- Illegal: a beat that is one static picture for its whole duration.
- Aggregate: > 40% of runtime frozen is a static deck (hard fail). 15–40% is a review flag — check each hold against the legal rules above.

```
python scripts/analyze_film.py final.mp4 --motion
```

## 7. Real UI fidelity
All labels, icons, brand marks, and artwork match the live app or official design system (`vectorcraft` / `figcraft` / live capture). Zero invented metrics or placeholder blocks. Every number on screen is one the product can actually produce.

## 8. Proof device present
At least one of `OdometerDestination`, `VerifiedReceiptCard`, `RankRaceList`, `SparklineDraw`, `DecisionGraph`, `ConnectedTimeline`. Two for a film over 25 s.

## 9. Polarity & rhythm variety
Adjacent cuts differ in scale **or** stage archetype. No two consecutive beats share framing. Check that the film uses at least two ground registers if it runs over 30 s.

## 10. Accent budget
Accent covers ≤ 6–8% of frame pixels on average across the film, and appears on at most 1–2 words per headline. Measure by counting saturated pixels in the brand hue, not by counting words.

## 11. Compression safety
- Dark grounds: solid `#0A0A0D` + deterministic 2% grain + `1px` 10–14% hairlines. Zero banding on gradients — check a 1:1 crop of the darkest gradient at 100%.
- Light grounds: tinted (`#FAFAF7` / `#F7F5FB` / `#F5F1E8`), never `#FFFFFF` at full bleed, and never a broad soft shadow over a large white area (it renders as grey mud).
- Verify at delivery bitrate, not at preview bitrate.

## 12. Cut boundary audit
Inspect frames `cut − 1f`, `cut`, and `cut + 1f` on every transition for blink frames, half-loaded images, or abrupt easing jumps. For camera-driven films with no cuts, audit instead the two frames either side of every **opacity or blur ramp start**.

## 13. Caption lane
If captions are burned in:
- ≤ 8 words / ≤ 42 chars per line, one line.
- Bottom 6–8% of frame height, inside the surface's reserved band (bottom 12% for 1:1 and 4:5, bottom 15% for 9:16).
- Does not collide with the product's own bottom chrome.
- A clean master without captions exists.

## 14. Audio **[gate if audio is present]**
- Integrated loudness −14 LUFS ±1 for social/web, −16 for landing pages, −23/−24 for broadcast/cinema.
- True peak ≤ −1.0 dBTP.
- LRA 3–6 LU on anything over 20 s.
- Head and tail fades present.
- One sound per visible event; impact lands on the frame the value lands.

```
python scripts/analyze_film.py final.mp4 --audio
```

A silent film passes this gate only if captions carry the meaning — note it on delivery.

## 15. Delivery surfaces
- Master rendered at native fps, CFR, in the requested aspect.
- 4K (if requested) rendered from the composition at 2× device scale, not upscaled from 1080p.
- Each aspect exported separately from a designed layout, not letterboxed.
- Container verified with `ffprobe`: codec, resolution, fps, duration, audio channels all match the brief.

## 16. Reference regression
Before shipping, run `scripts/analyze_film.py` on your film **and** on one known-good reference. Your motion mean, dead-hold count, and cut count should sit inside the reference's band, not an order of magnitude outside it.

## 17. Anti-Slop & Transform Craft **[gate]**
- Zero AI-template artifacts: no glowing radial orbs on `#000`, no decorative eyebrow pills above H1, no bento-grid filler on end cards, no uninvited serif font mismatching the brand system.
- Sub-pixel transforms only (`x`, `y`, `scale`, `rotation`, `clip-path`) — zero animated `left`/`top`/`width` sheens and zero CSS/GSAP `transform` conflicts (`hyperframes check` reports 0 lint errors).
- Non-slop 48 kHz studio audio: BGM uses filtered chords + harmonic progression + room reverb; SFX tuned to BGM key with zero Studio track overlaps.
