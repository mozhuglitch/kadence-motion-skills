# Studio Audio Synthesis, Foley SFX & Mastering (v4)

When no licensed stems/Foley are supplied, synthesize **studio-grade 48 kHz 16-bit stereo WAV** stems via a deterministic script (`scripts/generate-audio.mjs`) — never ship harsh raw square/saw beeps or unfiltered white-noise hiss.

## 1. Non-Slop BGM Architecture

- **Tempo-locked grid:** Pick a fixed BPM (e.g. `128 BPM` → beat `0.46875 s`, bar `1.875 s`) before storyboarding. Every beat cut and transition lands on a beat or bar boundary.
- **Musical harmonic progression:** Use a real 4-bar chord progression in a committed key (e.g. `Dm9 → Bbmaj7 → C6 → Am9` or `F#m9 → Dmaj7 → Aadd9 → E6`), never a single static drone note.
- **Warm Biquad filtering:** Pass multi-voice detuned SuperSaw pads (`5` voices) and noise percussion through resonant **Biquad low-pass / band-pass filters** to remove digital harshness.
- **Organic melodic texture:** Use **Karplus-Strong physical pluck** synthesis with stereo panning and frequency-dependent damping for clean, modern anime/tech arpeggios.
- **True sidechain pumping & dynamic arc:** Duck sub-bass and pads (`~0.28 → 1.0` over `140 ms`) under every kick; open filter cutoff for drops/finale and strip percussion briefly during Paper Contrast flips so the film breathes.
- **Stereo room reverb:** Apply multi-tap early reflections + low-pass damped wet tail (`~22–26%` wet) so the mix sits in a cohesive acoustic space.

## 2. Organic Foley & UI SFX Kit

Every sound effect must feel physical and stay **harmonically tuned to the BGM key**:
- **Intro Counter / Boot:** Accelerating mechanical relay clicks synced to exact digit-change timestamps, locking into a harmonic fifth + chesty sub on completion.
- **4 Distinct Beat Slams:** Vary each slam's sub pitch (climbing the minor pentatonic/chord tones) and filtered air character (*punch → snap → stereo whip → optical focus*) rather than repeating one identical thud.
- **Optical / Paper / Beam Wipes:** Swept band-pass air displacement (`260 → 2200 Hz`) with subtle harmonic shimmer — zero raw white-noise static.
- **UI Taps & Toggles:** Tactile wood-glass marimba transient (`~700 Hz` body + `~2.2 kHz` glass click) for tabs/buttons; precision switch + musical fifth chime (`Root → 5th`) for server locks and odometer arrivals.
- **Chat & Mascot Pops:** Smooth pitch-bent sine/glint bubble pop (`310 → 830 Hz`), never harsh 8-bit square chirps.
- **Clapperboard Finale:** Crisp double wood clack (`540 Hz` + `1190 Hz` + `2.1 kHz` transient) layered with a warm sub-drop bloom.

## 3. Track Hygiene & Two-Pass Loudness Mastering

- **Zero Studio track overlap:** Clips on the same `data-track-index` must never overlap in time; shorten `data-duration` or split onto a separate `data-track-index` if two sounds intentionally crossfade.
- **Verify against exact timeline timestamps:** Audit every `tl.*` timestamp in `compositions/*.html` so SFX land within `±1 frame` (`±33 ms`) of the visual impact.
- **Mandatory 2-pass `ffmpeg loudnorm` on final MP4:**
  ```powershell
  # Pass 1: Measure
  ffmpeg -hide_banner -i raw.mp4 -vn -af "loudnorm=I=-14.0:TP=-1.6:LRA=5:print_format=json" -f null -
  # Pass 2: Linear normalize (video stream copied untouched)
  ffmpeg -y -hide_banner -i raw.mp4 -c:v copy -af "loudnorm=I=-14.0:TP=-1.6:LRA=5:measured_I=<I>:measured_TP=<TP>:measured_LRA=<LRA>:measured_thresh=<thresh>:offset=<offset>:linear=true" -c:a aac -b:a 256k -ar 48000 -movflags +faststart out.mp4
  ```
- **Final QA Gate:** Run `python scripts/analyze_film.py out.mp4` and confirm `audio: -14.0 to -14.8 LUFS`, `TP <= -1.0 dBTP`, and `ANALYZE_EXIT=0`.
