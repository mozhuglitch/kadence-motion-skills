# Audio & Delivery

The original skill had no audio or delivery section at all. Measured across the reference set: **2 of 7 films ship with no audio track**, and **2 of the 5 that do miss the social loudness target** (one by 3.4 LU, one by 9.8 LU). Both failures are silent until someone plays the file on a phone.

## Loudness targets

| Destination | Integrated | True peak | LRA | Notes |
| --- | --- | --- | --- | --- |
| Reels / TikTok / Shorts / feed | **−14 LUFS** | ≤ −1.0 dBTP | 3–6 LU | Every major platform normalises to ≈−14; deliver louder and it gets turned down, deliver quieter and it stays quiet |
| YouTube (long-form) | −14 LUFS | ≤ −1.0 dBTP | 4–8 LU | Same normalisation, more headroom is fine |
| Web player / landing page | −16 LUFS | ≤ −1.0 dBTP | 4–8 LU | Autoplay usually starts muted — see Captions |
| Broadcast / TV | −24 LKFS | ≤ −2.0 dBTP | measured | ATSC A/85 |
| Festival / cinema | −23 LUFS | ≤ −1.0 dBTP | measured | EBU R128 |

Reference set actually measured: −14.1, −14.1, −14.2 (on spec) / −17.4 (3.4 LU under) / **−23.8** (9.8 LU under). LRA across the set: 1.0, 2.0, 3.7, 4.3, 4.6 LU — all heavily limited. An LRA under ~1.5 LU reads as a wall of sound and fatigues on a 30 s+ film; open it to 3–6 LU on anything longer than 20 s.

### Two-pass normalisation

```bash
# 1. measure
ffmpeg -hide_banner -i in.mp4 -vn -af loudnorm=I=-14:TP=-1.0:LRA=6:print_format=json -f null -
# 2. apply, copying video untouched
ffmpeg -i in.mp4 -c:v copy -af "loudnorm=I=-14:TP=-1.0:LRA=6:measured_I=<I>:measured_TP=<TP>:measured_LRA=<LRA>:measured_thresh=<thresh>:offset=<offset>:linear=true" \
       -c:a aac -b:a 256k -ar 48000 out.mp4
```

A one-pass `loudnorm` is acceptable for a quick cut; use two-pass for delivery, and `linear=true` so the limiter does not reshape the dynamics.

## Audio architecture

Three layers, each with its own job. Never let one do two jobs.

1. **Music bed** — carries tempo. Pick a fixed BPM before storyboarding; every beat boundary lands on a bar line. At 128 BPM: beat 0.469 s, bar 1.875 s, 4-bar phrase 7.5 s. A 30 s film is exactly 16 bars.
2. **Transition SFX** — whoosh / impact / bloom on each beat change and polarity flip. One per transition, never two.
3. **UI SFX** — click, pop, typing, ping, chime on each visible verb (tab select, button press, counter land, notification). 60–120 ms, −18 to −24 dBFS under the bed.

Rules:

- **One sound per visible event, and one visible event per sound.** If the cursor clicks and nothing changes, cut the click.
- **Impact lands on the frame the value lands**, not 2 frames later. Human tolerance is roughly ±2 frames at 30 fps.
- **Head and tail fades are mandatory** (0.3–0.5 s in, 1.0–1.5 s out) or the file starts and ends with a click.
- **Duck the bed 3–5 dB under any impact** rather than raising the impact.
- If the film is silent by choice, say so on delivery and budget double the caption work — silence plus no captions is unwatchable on a feed.

## Delivery matrix

One edit, many surfaces. Design the safe area before the layout, not after.

| Surface | Frame | Ratio | Notes |
| --- | --- | --- | --- |
| Master / YouTube / site hero | 1920×1080 or 3840×2160 | 16:9 | Render 4K from the same composition at 2× device scale — it re-rasterises type and vectors, it is not an upscale |
| Feed square | 1080×1080 | 1:1 | Used by 1 of the 7 reference films; crop to the focal third, do not letterbox |
| Feed portrait | 1080×1350 | 4:5 | Highest feed real estate |
| Reels / TikTok / Shorts | 1080×1920 | 9:16 | Keep all type inside the centre 80% vertically |

### Safe areas

| Surface | Keep type inside | Reserved |
| --- | --- | --- |
| 16:9 | 90% width, 88% height | — |
| 1:1 | 88% both | bottom 12% for a caption lane |
| 4:5 | 88% width, 84% height | bottom 12% |
| 9:16 | centre 80% both axes | **bottom 15%** (platform CTA, progress bar) and **top 10%** (handle, status) |

### Caption lane

Burned-in captions are a design element, not an accessibility afterthought — 1 of the 7 reference films carries them on every beat and it is the only one ready for muted autoplay.

- Dark rounded pill (`radius 8–12 px`, `rgba(8,8,12,0.82)`), 14–20 px type, white, medium weight.
- Bottom-centre, baseline roughly **6–8% of frame height** from the bottom edge.
- **≤ 8 words / ≤ 42 characters per line**, one line wherever possible, swap per beat rather than per word.
- Position must not collide with the product UI's own bottom bar. If it does, lift the whole composition or shorten the caption.
- Burned-in captions are baked to the pixels: produce a **clean master without them** and a captioned variant, or you cannot re-version the film.

### Encode ladder

| Master | Codec | Bitrate | Audio |
| --- | --- | --- | --- |
| 4K | H.264 High, yuv420p | 28–40 Mbps | AAC 48 kHz stereo 256 kbps |
| 1080p | H.264 High, yuv420p | 10–16 Mbps | AAC 48 kHz stereo 256 kbps |
| Social | H.264 High, yuv420p | 6–10 Mbps | AAC 48 kHz stereo 192–256 kbps |

Constant frame rate at the composition's native fps (30 or 60). Never ship VFR to a platform — the seek behaviour is unreliable and the first frame can be dropped.
