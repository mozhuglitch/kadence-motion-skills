# Empirical Self-Audit: 7-Film Measured Benchmark (v4)

Measured with `scripts/analyze_film.py` across 7 real rendered promos (`kanimeku-promo` v1/v2/v5, `discord-pmf-v3`, `kanimeku-app-1002` v1/v3, `kanimeku-launch-commercial-v2`).

## 1. Measured Progression

| Film | Dur | Frame 0 Ink | Mean Motion | Frozen % | Cut-like | Audio (LUFS / LRA / TP) | Gate Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `kanimeku-promo-final` (v1) | 30s | 4.24% (ok) | 4.4 | **48%** | 6 | -18.3 LUFS / 9.0 LU / -2.2 dBTP | **FAIL** (dead holds, audio) |
| `kanimeku-promo-v2-final` | 30s | 19.73% (ok) | 2.4 | **60%** | 2 | -18.5 LUFS / 8.1 LU / -3.3 dBTP | **FAIL** (dead holds, audio) |
| `kanimeku-promo-5` | 30s | 20.82% (ok) | 4.0 | 24% | 3 | -14.0 LUFS / 2.1 LU / -1.6 dBTP | **PASS** (`REVIEW` holds) |
| `discord-pmf-v3-showcase` | 15s | **2.28% (thin)** | 10.7 | 33% | 7 | -14.7 LUFS / 3.1 LU / -1.2 dBTP | **PASS** (`REVIEW` holds) |
| `kanimeku-app-1002` (v1) | 18s | 75.48% (ok) | 6.2 | 38% | 6 | -14.6 LUFS / 3.2 LU / -1.1 dBTP | **PASS** (`REVIEW` holds) |
| `kanimeku-app-1002` (v3) | 18s | 5.23% (ok) | **12.0** (`p90 30.4`) | **19%** | 9 | -14.1 LUFS / 1.6 LU / -1.1 dBTP | **PASS** (best motion!) |
| `kanimeku-launch-commercial-v2` | 18s | 7.60% (ok) | 6.0 | 35% | 6 | -14.0 LUFS / 2.1 LU / -1.4 dBTP | **PASS** (`REVIEW` holds) |

## 2. Four Measured Gaps & Mandatory v4 Fixes

1. **Eliminate Late-Beat Dead Holds (`Beat 4`, `Beat 6`, `Beat 7`):**
   - *Evidence:* Every 18s build flagged `dead` stretches at `[8.4–9.8s]` (after bottom-sheet chat settled), `[12.6–14.9s]` (after landscape eco-cards settled), and `[15.2–17.9s]` (after CTA click). Tiny 4px bars or 1px seekbars fall below the `1.2` luma-delta threshold at `128×72`.
   - *v4 Fix (Target `< 15%` frozen):* Keep a visible **macro motion driver** active throughout Beat 4 & Beat 6 (e.g., continuous video-backdrop pan inside the player, smooth 3D camera drift on the phone frame, or active list scroll) right up to the cut, and give Beat 7 End Card a subtle **slow background veil/ribbon drift** behind the **dead-still** wordmark & CTA.
2. **Guarantee Frame-0 Motion Energy (`per-sec[0] >= 2.5` & `ink >= 5%`):**
   - *Evidence:* `discord-pmf-v3` scored `2.28% (thin)` and `per-sec[0] = 0.0` because elements faded in from nothing.
   - *v4 Fix:* Already-visible subject/triptych/counter at `t = 0.0s` AND active motion at `t = 0.0–1.0s`.
3. **Prevent Over-Compressed Audio LRA (`1.6 LU` floor warning):**
   - *Evidence:* `v3` hit `LRA 1.6 LU` due to dense 16th-note sub-bass + `loudnorm LRA=5`.
   - *v4 Fix:* Carve `-5 dB` dynamic contrast in the intro & Paper Flip breakdown and pass `LRA=6` in 2-pass `loudnorm` so 15–18s spots stay in **2.5–4.5 LU**.
4. **Prevent Static-Deck Regressions (`> 40%` frozen):**
   - *Evidence:* Early v1/v2 promos failed with `48–60%` frozen because titles and UI cards sat still for 2–4s per beat.
   - *v4 Fix:* Never render without running `analyze_film.py`; reject any cut with `> 25%` frozen runtime on 15–30s spots unless explicitly justified by long-form editorial holds.
