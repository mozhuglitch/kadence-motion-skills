# Kadence Motion Skills (`product-motion-film` v3)

A modular AI agent skill pack for directing, storyboarding, and rendering modern product launch films, SaaS explainers, UI choreography walkthroughs, and 9:16 vertical motion reels in **HyperFrames**, **Remotion**, or **EffectCraft**.

Includes the **Product Motion Film v3** master director skill, **8 standalone slash-command styles (`/pmf-*`)**, **4 rendered 1080p sample videos** in [`samples/`](./samples/), and a full source demo project in [`examples/pulseframe-preview-ad/`](./examples/pulseframe-preview-ad/).

---

## Sample Showcase (`samples/`)

Watch the rendered outputs generated using these skills:

| Sample Video | Product / Concept | Specs | Styles & Techniques Demonstrated |
|---|---|---|---|
| [`samples/pulseframe-v3-preview.mp4`](./samples/pulseframe-v3-preview.mp4) | **Pulseframe** *(full source in [`examples/pulseframe-preview-ad/`](./examples/pulseframe-preview-ad/))* | `1920×1080` · `30fps` · `24.0s` · `2.65 MB` · Audio | 3D tilted log wall + rack-focus, zero-cut auto-triage morph, circular iris portal, daylight 40/60 split, slot-drum + `1,240,000` glow spline, CC0 BGM + 13 SFX lanes |
| [`samples/discord-pmf-v3-showcase.mp4`](./samples/discord-pmf-v3-showcase.mp4) | **Discord** *(Talk. Stream. Hang out.)* | `1920×1080` · `30fps` · `15.0s` · `4.94 MB` · Audio | Editorial serif-italic prompt hook, 60fps stream + soundboard UI capture, circular green iris portal, warm paper contrast flip + lavender highlighter sweep, desktop-to-mobile handoff |
| [`samples/kanimeku-showcase.mp4`](./samples/kanimeku-showcase.mp4) | **KANIMEKU** *(Anime Streaming)* | `1920×1080` · `30fps` · `30.0s` · `23.31 MB` · Audio | Angled dark poster wall, 40/60 live search, `01:31` skip-intro macro, auto-failover server node routing, daylight WIB schedule polarity flip, cross-device watch-party sync |
| [`samples/bot_ad.mp4`](./samples/bot_ad.mp4) | **Jadwalin** *(Discord Mabar Bot)* | `1920×1080` · `30fps` · `15.0s` · `1.54 MB` | Warm paper grid + floating chat bubbles, dark 40/60 `/jadwal` bot command live RSVP UI, `92%` attendance bar chart, cursor-clicked Discord CTA |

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

## Running the Pulseframe Preview Source Locally

See [`examples/pulseframe-preview-ad/README.md`](./examples/pulseframe-preview-ad/README.md) for instructions on attaching the CC0 BGM + HyperFrames SFX assets and previewing or re-rendering with `hyperframes`.

---

## Repository Structure

```text
kadence-motion-skills/
├── README.md
├── LICENSE
├── .gitignore
├── samples/
│   ├── pulseframe-v3-preview.mp4
│   ├── discord-pmf-v3-showcase.mp4
│   ├── kanimeku-showcase.mp4
│   └── bot_ad.mp4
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
        └── assets/README.md
```

---

## License

Code, skill definitions, and the original demo compositions/renders are released under the [MIT License](./LICENSE). Reference notes in `video-breakdown-archive.md` document publicly observable motion design patterns for educational skill authoring.
