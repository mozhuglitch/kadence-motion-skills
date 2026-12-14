# Kadence Motion Skills (`product-motion-film` v3)

Paket skill modular untuk mengarahkan, menyusun storyboard, dan merender video promo produk, *explainer* SaaS, *UI choreography*, serta *reels* vertikal 9:16 langsung dalam kode (**HyperFrames**, **Remotion**, atau **EffectCraft**).

* **Grafik gerak & UI interaktif berbasis kode** — HTML/CSS/SVG + GSAP (`HyperFrames`) atau React TSX (`Remotion`), lengkap dengan *3D perspective wall*, *rack-focus*, *zero-cut UI morph*, *circular iris portal*, dan *slot-drum odometer*.
* **8 style siap pakai lewat slash command (`/pmf-*`)** — diracik dari analisis *frame-by-frame* 17 film referensi modern (SaaS launch, paper essay, continuous UI, Swiss grid, 3D flyover, viral 9:16, dan monochrome match-cut).
* **Desain suara terukur & beat-locked** — SFX multi-lane yang sinkron tepat pada aksi visual dan campuran backsound di tingkat kenyaringan standar platform (`-14 LUFS`, `0` clipping).
* **Multi-rasio siap produksi** — mendukung `16:9`, `9:16`, dan `5:4` dengan *QA checklist* pra-render (`Frame 0 hook`, batas keterbacaan tipografi `≥ 28 px`, dan audit *cut-boundary*).

---

## Contoh

Semua video di bawah ini dirender menggunakan skill di repositori ini. Klik gambar atau tautan di bawahnya untuk menonton sample MP4.

| Pulseframe — SaaS Launch (`24s · Audio`) | Discord — V3 Showcase (`15s · Audio`) |
| :---: | :---: |
| [![Pulseframe Preview](./samples/thumbs/pulseframe.jpg)](./samples/pulseframe-v3-preview.mp4) | [![Discord V3 Showcase](./samples/thumbs/discord.jpg)](./samples/discord-pmf-v3-showcase.mp4) |
| [Tonton Video (`2.65 MB`)](./samples/pulseframe-v3-preview.mp4) · [Source](./examples/pulseframe-preview-ad/) | [Tonton Video (`4.94 MB`)](./samples/discord-pmf-v3-showcase.mp4) |

| KANIMEKU — Platform Streaming (`30s · Audio`) | Jadwalin — Bot Mabar Discord (`15s`) |
| :---: | :---: |
| [![KANIMEKU Showcase](./samples/thumbs/kanimeku.jpg)](./samples/kanimeku-showcase.mp4) | [![Jadwalin Bot Ad](./samples/thumbs/bot_ad.jpg)](./samples/bot_ad.mp4) |
| [Tonton Video (`23.31 MB`)](./samples/kanimeku-showcase.mp4) | [Tonton Video (`1.54 MB`)](./samples/bot_ad.mp4) |

---

## Daftar Skill & Slash Command (`/`)

Salin folder di dalam [`skills/`](./skills/) ke direktori skill runtime kamu (`~/.gemini/config/skills/` atau `.agents/skills/`). Setiap folder otomatis aktif sebagai slash command `/<nama-skill>`.

| Slash Command | Fokus Style | Cocok Untuk | Rasio & FPS |
|---|---|---|---|
| `/product-motion-film` | Master V3 Director & Router | Routing brief, 7-beat narrative spine, kurva timing, QA checklist | `16:9` / `9:16` / `5:4` |
| `/pmf-dark-cinema-launch` | Dark Cinema Hardware × Serif | DevTools, platform AI, peluncuran produk hardware-to-cloud | `16:9` · `30/60fps` |
| `/pmf-editorial-paper-essay` | Warm Alabaster Paper & Data | Rilis model AI, benchmark essay, narasi founder | `16:9` · `30/60fps` |
| `/pmf-clean-saas-split` | 40/60 Live UI & Diagrams | Promo SaaS B2B, marketplace, ad-tech & iklan properti | `16:9` · `30/60fps` |
| `/pmf-continuous-ui-choreography` | Zero-Cut Morph & MCP Flow | Workflow SaaS, demo prompt-to-output AI agent, UI *frosted glass* | `16:9` · `30/60fps` |
| `/pmf-swiss-grid-kinetic` | Graph Grid & Brand Slams | Infrastruktur FinTech, API verifikasi, manifesto 9:16 kontras tinggi | `9:16` / `16:9` · `25/30fps` |
| `/pmf-3d-showcase-flyover` | 3D Planar DoF Flyover | Website builder, design system, galeri template | `5:4` / `16:9` · `60fps` |
| `/pmf-viral-social-reel` | 9:16 Kinetic Social Essay | Hook & montase cepat TikTok / Reels / Shorts | `9:16` · `30fps` |
| `/pmf-monochrome-matchcut-film` | 24fps Monochrome Match-Cut | Manifesto brand minimalis & animasi puitis hitam-putih | `16:9` · `24fps` |

---

## Cara Instalasi

### Antigravity / Gemini CLI / Cross-Runtime (`.agents/skills`)

```bash
git clone https://github.com/mozhuglitch/kadence-motion-skills.git

# Instalasi per-project
mkdir -p .agents/skills
cp -r kadence-motion-skills/skills/* .agents/skills/

# Atau instalasi global di Antigravity (~/.gemini/config/skills)
mkdir -p ~/.gemini/config/skills
cp -r kadence-motion-skills/skills/* ~/.gemini/config/skills/
```

Windows PowerShell:

```powershell
Copy-Item ".\kadence-motion-skills\skills\*" "$env:USERPROFILE\.gemini\config\skills\" -Recurse -Force
```

---

## Menjalankan Source Demo Pulseframe

Lihat [`examples/pulseframe-preview-ad/README.md`](./examples/pulseframe-preview-ad/README.md) untuk langkah menambahkan BGM CC0 + SFX HyperFrames dan merender ulang secara lokal.

---

## Struktur Repositori

```text
kadence-motion-skills/
├── README.md
├── LICENSE
├── .gitignore
├── samples/
│   ├── thumbs/
│   │   ├── pulseframe.jpg
│   │   ├── discord.jpg
│   │   ├── kanimeku.jpg
│   │   └── bot_ad.jpg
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
│   └── pmf-*/SKILL.md (8 style skills)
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

## Lisensi

Kode, definisi skill, serta komposisi/render demo orisinal dirilis di bawah [Lisensi MIT](./LICENSE).
