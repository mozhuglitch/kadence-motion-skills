# Pulseframe Preview Ad (`product-motion-film` v3 Demo)

A 24-second (`1920×1080`, `30fps`) SaaS launch film built with **HyperFrames** and **Product Motion Film v3** skills.

## Rendered Preview

- [`../../samples/pulseframe-v3-preview.mp4`](../../samples/pulseframe-v3-preview.mp4) (`2.65 MB`, H.264 + AAC `-14 LUFS`, `0` clipping)

## Scene & Audio Timeline

| Time | Composition | Style Applied | Audio Cues |
|---|---|---|---|
| `0.00–3.68s` | `compositions/hook.html` | `/pmf-dark-cinema-launch` | Ambient build + `typing.mp3` (`1.05s`) + `whoosh-short.mp3` (`3.62s`) |
| `3.68–9.36s` | `compositions/morph.html` | `/pmf-continuous-ui-choreography` | BGM beat drop + `pop.mp3` (`4.25s`) + `click.mp3` (`6.62s`) + `ping.mp3` (`7.80s`) + `riser.mp3` (`5.10s`) |
| `9.36–15.04s` | `compositions/split.html` | `/pmf-clean-saas-split` | `whoosh-short.mp3` (`9.32s`) + `pop.mp3` (`10.85s`) + `ping.mp3` (`12.60s`) |
| `15.04–18.83s` | `compositions/verdict.html` | Slot-drum + Odometer Spline | `impact-bass-1.mp3` (`15.10s`) |
| `18.83–24.00s` | `compositions/endcard.html` | Built End Card + CTA Click | `chime.mp3` (`18.90s`) + `sparkle.mp3` (`19.15s`) + `click.mp3` (`21.52s`) |

## Re-rendering Locally

1. Populate `assets/bgm/` and `assets/sfx/` following [`assets/README.md`](./assets/README.md).
2. Run validation and render via HyperFrames:
   ```bash
   npx hyperframes check --json
   npx hyperframes render -o pulseframe-v3-preview.mp4 --fps 30 --quality high
   ```
