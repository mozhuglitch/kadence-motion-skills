# Kadence Motion Skills (`product-motion-film` v3)

A modular AI agent skill pack for directing, storyboarding, and rendering modern product launch films, SaaS explainers, UI choreography walkthroughs, and 9:16 vertical motion reels in **HyperFrames**, **Remotion**, or **EffectCraft**.

Includes the **Product Motion Film v3** master director skill plus **8 standalone slash-command styles (`/pmf-*`)** and a complete rendered **24-second 1080p demo ad** (`examples/pulseframe-preview-ad/`).

---

## Preview Demo (`examples/pulseframe-preview-ad/`)

Included in [`examples/pulseframe-preview-ad/`](./examples/pulseframe-preview-ad/) is an end-to-end 24.0 s (`1920×1080 @ 30fps`) SaaS launch spot for a fictional release-verification platform (**Pulseframe**) rendered with HyperFrames, beat-locked CC0 background music, and multi-lane UI SFX:

- **Rendered output:** [`examples/pulseframe-preview-ad/pulseframe-v3-preview.mp4`](./examples/pulseframe-preview-ad/pulseframe-v3-preview.mp4) (`2.7 MB`, H.264 + AAC `-14 LUFS`)
- **Scenes combined:**
  1. `0.00–3.68s` (`hook.html`) — 3D tilted log wall + rack-focus drop + serif-italic contrast hook (`/pmf-dark-cinema-launch`)
  2. `3.68–9.36s` (`morph.html`) — Alert chip split, auto-triage drawer, cursor click, `0/3 → 3/3` verify sweep & circular iris portal (`/pmf-continuous-ui-choreography`)
  3. `9.36–15.04s` (`split.html`) — `#FAFAFA` daylight polarity flip, 40/60 live UI split, uptime odometer, 4-bar latency chart & bezier packet arc (`/pmf-clean-saas-split`)
  4. `15.04–18.83s` (`verdict.html`) — Slot-drum verdict (`FAILING → FLAKY → VERIFIED ✓`) + `1,240,000` odometer atop rising glow spline
  5. `18.83–24.00s` (`endcard.html`) — Vector mark stroke draw + cursor-clicked CTA pill

---

## Included Skills & Slash Commands

Copy any or all folders inside [`skills/`](./skills/) into your agent runtime's skills directory (for example `~/.gemini/config/skills/` or `<your-project>/.agents/skills/`). Each skill automatically exposes `/<skill-name>` as a slash command.

| Slash Command | Focus | Ideal For | Aspect & FPS |
|---|---|---|---|
| `/product-motion-film` | Master V3 Director & Router | Routing briefs, 7-beat narrative spine, timing curves, QA checklist | `16:9` / `9:16` / `5:4` |
| `/pmf-dark-cinema-launch` | Dark Cinema Hardware × Serif | DevTools, AI platforms, hardware-to-cloud launches | `16:9` · `30/60fps` |
| `/pmf-editorial-paper-essay` | Warm Alabaster Paper & Data | AI model releases, benchmark essays, founder narratives | `16:9` · `30/60fps` |
| `/pmf-clean-saas-split` | 40/60 Live UI & Diagrams | B2B SaaS promos, marketplaces, ad-tech & property ads | `16:9` · `30/60fps` |
| `/pmf-continuous-ui-choreography` | Zero-Cut Morph & MCP Flow | Workflow SaaS, AI agent prompt-to-output demos, frosted glass UI | `16:9` · `30/60fps` |
| `/pmf-swiss-grid-kinetic` | Graph Grid & Brand Slams | FinTech infra, verification APIs, high-contrast 9:16 manifestos | `9:16` / `16:9` · `25/30fps` |
| `/pmf-3d-showcase-flyover` | 3D Planar DoF Flyover | Website builders, design systems, template galleries | `5:4` / `16:9` · `60fps` |
| `/pmf-viral-social-reel` | 9:16 Kinetic Social Essay | TikTok / Reels / Shorts story hooks & rapid montage reels | `9:16` · `30fps` |
| `/pmf-monochrome-matchcut-film` | 24fps Monochrome Match-Cut | Minimalist brand idents, poetic object-morph shorts | `16:9` · `24fps` |

---

## Installation

### Antigravity / Gemini CLI / Cross-Runtime (`.agents/skills`)

```bash
# Clone the repo
git clone https://github.com/mozhuglitch/kadence-motion-skills.git

# Option A: Project-level install (creates /pmf-* and /product-motion-film in your project)
mkdir -p .agents/skills
cp -r kadence-motion-skills/skills/* .agents/skills/

# Option B: Global install for Antigravity (~/.gemini/config/skills)
mkdir -p ~/.gemini/config/skills
cp -r kadence-motion-skills/skills/* ~/.gemini/config/skills/
```

On Windows PowerShell:

```powershell
Copy-Item ".\kadence-motion-skills\skills\*" "$env:USERPROFILE\.gemini\config\skills\" -Recurse -Force
```

---

## Running the Preview Ad Locally

See [`examples/pulseframe-preview-ad/README.md`](./examples/pulseframe-preview-ad/README.md) for instructions on attaching the CC0 BGM + HyperFrames SFX assets and previewing or re-rendering with `hyperframes`.

---

## Repository Structure

```text
kadence-motion-skills/
├── README.md
├── LICENSE
├── .gitignore
├── skills/
│   ├── product-motion-film/
│   │   ├── SKILL.md
│   │   └── references/
│   │       ├── qa-checklist.md
│   │       ├── shot-recipes.md
│   │       └── video-breakdown-archive.md
│   ├── pmf-dark-cinema-launch/SKILL.md
│   ├── pmf-editorial-paper-essay/SKILL.md
│   ├── pmf-clean-saas-split/SKILL.md
│   ├── pmf-continuous-ui-choreography/SKILL.md
│   ├── pmf-swiss-grid-kinetic/SKILL.md
│   ├── pmf-3d-showcase-flyover/SKILL.md
│   ├── pmf-viral-social-reel/SKILL.md
│   └── pmf-monochrome-matchcut-film/SKILL.md
└── examples/
    └── pulseframe-preview-ad/
        ├── README.md
        ├── index.html
        ├── hyperframes.json
        ├── package.json
        ├── compositions/
        ├── assets/README.md
        └── pulseframe-v3-preview.mp4
```

---

## License

Code, skill definitions, and the original Pulseframe demo HTML/MP4 are released under the [MIT License](./LICENSE). Reference notes in `video-breakdown-archive.md` document publicly observable motion design patterns for educational skill authoring.
