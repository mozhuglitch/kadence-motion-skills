# Product Motion Film v3 QA Checklist

Run before approving preview frames or exporting final MP4:

1. **Frame 0 Hook Check:** Frame 0 shows immediate kinetic intent (active UI, headline seed, tilted wall, or hero glyph)—never solid black or a lone static logo.
2. **Type Legibility Floor:** Every readable line at 1080p is `>= 26-28 px` (`>= 2.6%` of frame height); verify micro-labels remain crisp on a 360 px mobile preview (exception: poetic monochrome `/pmf-monochrome-matchcut-film` gallery captions).
3. **Hero Stage Fill:** Main UI window, isolated macro control, or focal object occupies `>= 40-60%` of frame width/height without dead floating-void margins (except deliberate negative-space gallery beats).
4. **Stillness After Landing:** Once a headline or UI card lands, it stays dead still until its exit or triggered interaction. Zero idle floating/breathing loops.
5. **Real UI & Brand Fidelity:** Logos, icons, labels, and state transitions match the real product or official design system (`vectorcraft` / `figcraft` / live app capture). Zero fabricated metrics or grey placeholder rectangles.
6. **Scale, Polarity & Rhythm Variety:** Adjacent beats change stage scale (`Split -> Macro -> Flip -> Pullback`) or polarity (`#0A0A0D` <-> `#FAFAFA`). No dead stretch `> 3.0 s` without observable UI or camera motion.
7. **Frame-Rate & Compression Safety:**
   - Match FPS to style (`60fps` for 3D flyover/pointer UI, `30fps` for SaaS/9:16 reels, `24fps` for monochrome match-cut).
   - Use solid cinema grounds (`#0A0A0D`–`#121216`) + `2%` deterministic grain + `1px` `10-14%` hairlines; verify zero H.264 gradient banding on dark surfaces.
8. **Safe-Zone Discipline (`9:16` vs `16:9`):** In `9:16` vertical builds, keep all headers, cards, and subtitles inside `x: 72-1008px`, `y: 140-1680px` so TikTok/Reels/Shorts UI chrome never clips text.
9. **Cut Boundary Audit:** Inspect frames `cut - 1f`, `cut`, and `cut + 1f` on every transition for blink frames, half-loaded media, broken match-cut alignment, or abrupt easing jumps.
