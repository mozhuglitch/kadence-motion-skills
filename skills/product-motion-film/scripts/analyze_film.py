#!/usr/bin/env python3
"""analyze_film.py - measurable QA for product motion films.

Requires: ffmpeg + ffprobe on PATH, and numpy.

Usage:
    python analyze_film.py final.mp4
    python analyze_film.py final.mp4 --json
    python analyze_film.py *.mp4 --motion          # compare a set
    python analyze_film.py final.mp4 --frame0 --audio

Reports, per file:
  * container + stream specs
  * frame-0 engagement (blank-ground detector)
  * motion energy curve at 10 fps, dead holds, beat spikes, cut count
  * integrated loudness / true peak / LRA, silence regions
and returns a non-zero exit code if any [gate] check fails.
"""

import argparse
import json
import re
import subprocess
import sys

import numpy as np

# --- thresholds (see references/qa-checklist.md) ---------------------------
SAMPLE_W, SAMPLE_H = 128, 72
FPS = 10
DEAD_DELTA = 1.2          # mean abs luma delta below this = "still"
DEAD_SAMPLES = 15         # 15 samples @10fps = 1.5 s
SPIKE_DELTA = 28.0        # likely cut / impact
BLANK_INK = 0.008         # < 0.8% of pixels deviate from the ground = nothing on screen
THIN_INK = 0.025          # 0.8-2.5% = verify by eye against the frame-0 rule
LUFS_MIN, LUFS_MAX = -15.0, -13.0
TRUE_PEAK_MAX = -1.0


def _run(args, binary=False):
    return subprocess.run(args, capture_output=True, text=not binary, errors=None if binary else "ignore")


def _ffprobe(path, entries, stream=None):
    cmd = ["ffprobe", "-v", "error"]
    if stream:
        cmd += ["-select_streams", stream]
    cmd += ["-show_entries", entries, "-of", "default=nw=1", path]
    out = _run(cmd).stdout or ""
    return dict(
        line.split("=", 1) for line in out.splitlines() if "=" in line
    )


def probe(path):
    fmt = _ffprobe(path, "format=duration,size,bit_rate")
    v = _ffprobe(path, "stream=codec_name,width,height,r_frame_rate,nb_frames", "v:0")
    a = _ffprobe(path, "stream=codec_name,channels,sample_rate", "a:0")
    fps = 0.0
    if "/" in v.get("r_frame_rate", ""):
        n, d = v["r_frame_rate"].split("/")
        fps = round(float(n) / float(d), 3) if float(d) else 0.0
    return {
        "duration": round(float(fmt.get("duration", 0) or 0), 3),
        "size_mb": round(float(fmt.get("size", 0) or 0) / 1e6, 2),
        "bitrate_kbps": round(float(fmt.get("bit_rate", 0) or 0) / 1000),
        "video": {
            "codec": v.get("codec_name"),
            "width": int(float(v.get("width", 0) or 0)),
            "height": int(float(v.get("height", 0) or 0)),
            "fps": fps,
            "frames": int(float(v.get("nb_frames", 0) or 0)),
        },
        "audio": (
            {
                "codec": a.get("codec_name"),
                "channels": int(float(a.get("channels", 0) or 0)),
                "sample_rate": int(float(a.get("sample_rate", 0) or 0)),
            }
            if a.get("codec_name")
            else None
        ),
    }


def _gray_frames(path, w=SAMPLE_W, h=SAMPLE_H, fps=FPS):
    """Decode to raw grayscale frames at fps; returns (n, h, w) uint8."""
    r = _run(
        [
            "ffmpeg", "-v", "error", "-i", path, "-an",
            "-vf", "fps=%d,scale=%d:%d,format=gray" % (fps, w, h),
            "-f", "rawvideo", "-",
        ],
        binary=True,
    )
    buf = r.stdout or b""
    size = w * h
    n = len(buf) // size
    if n == 0:
        return np.empty((0, h, w), dtype=np.uint8)
    return np.frombuffer(buf[: n * size], dtype=np.uint8).reshape(n, h, w)


def frame0(path):
    fr = _gray_frames(path, fps=1)
    if len(fr) == 0:
        return {"available": False}
    a = fr[0].astype(np.float32)
    std = float(a.std())
    med = float(np.median(a))
    ink = float(np.mean(np.abs(a - med) > 24))
    if ink < BLANK_INK:
        verdict = "BLANK - fails the frame-0 hook"
    elif ink < THIN_INK:
        verdict = "thin - verify by eye against the frame-0 rule"
    else:
        verdict = "ok"
    return {
        "available": True,
        "mean": round(float(a.mean()), 1),
        "std": round(std, 1),
        "ink_fraction": round(ink, 4),
        "verdict": verdict,
    }


def motion(path):
    fr = _gray_frames(path)
    if len(fr) < 3:
        return {"available": False}
    f = fr.astype(np.float32)
    d = np.abs(f[1:] - f[:-1]).mean(axis=(1, 2))
    d = np.concatenate([[0.0], d])
    t = np.arange(len(d)) / float(FPS)

    dead, run = [], 0
    for i, v in enumerate(d):
        if v < DEAD_DELTA:
            run += 1
            continue
        if run >= DEAD_SAMPLES:
            dead.append([round(float(t[i - run]), 2), round(float(t[i - 1]), 2)])
        run = 0
    if run >= DEAD_SAMPLES:
        dead.append([round(float(t[len(d) - run]), 2), round(float(t[-1]), 2)])

    spikes = [round(float(t[i]), 2) for i, v in enumerate(d) if v > SPIKE_DELTA]
    merged = []
    for s in spikes:
        if not merged or s - merged[-1] > 0.25:
            merged.append(s)

    per_sec = [
        round(float(v.mean()), 1) for v in np.array_split(d, max(1, int(len(d) / FPS)))
    ]
    dead_seconds = round(sum(b - a for a, b in dead), 2)
    runtime = max(1e-6, len(d) / float(FPS))
    share = dead_seconds / runtime
    # A hold is only a defect when nothing lands during it - that is editorial.
    # The mechanical gate is the aggregate: a film that is frozen for most of its
    # runtime is a slide deck, whatever each individual hold is doing.
    if share > 0.40:
        verdict = "FAIL - static deck (%.0f%% of runtime frozen)" % (share * 100)
    elif share > 0.15:
        verdict = "REVIEW - %.0f%% of runtime frozen, adjudicate each hold" % (share * 100)
    else:
        verdict = "ok"
    return {
        "available": True,
        "mean": round(float(d.mean()), 1),
        "p90": round(float(np.percentile(d, 90)), 1),
        "max": round(float(d.max()), 1),
        "dead_holds": dead,
        "dead_seconds": dead_seconds,
        "dead_share": round(share, 3),
        "beat_spikes": merged[:24],
        "n_events": len(merged),
        "per_sec": per_sec,
        "verdict": verdict,
    }


def audio(path):
    r = _run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn",
         "-af", "ebur128=peak=true", "-f", "null", "-"]
    )
    tail = (r.stderr or "")[-4000:]
    def last(pat):
        m = re.findall(pat, tail)
        return float(m[-1]) if m else None
    lufs = last(r"I:\s*(-?[0-9.]+)\s*LUFS")
    lra = last(r"LRA:\s*(-?[0-9.]+)\s*LU")
    tp = last(r"Peak:\s*(-?[0-9.]+)\s*dBFS")
    if lufs is None:
        return {"available": False}
    problems = []
    if not (LUFS_MIN <= lufs <= LUFS_MAX):
        problems.append("integrated %.1f LUFS outside -14 +/-1" % lufs)
    if tp is not None and tp > TRUE_PEAK_MAX:
        problems.append("true peak %.1f dBTP above -1.0" % tp)
    return {
        "available": True,
        "integrated_lufs": lufs,
        "lra_lu": lra,
        "true_peak_dbtp": tp,
        "verdict": "; ".join(problems) if problems else "ok",
    }


def analyze(path, want):
    out = {"file": path}
    out["probe"] = probe(path)
    if "frame0" in want:
        out["frame0"] = frame0(path)
    if "motion" in want:
        out["motion"] = motion(path)
    if "audio" in want:
        out["audio"] = audio(path) if out["probe"]["audio"] else {"available": False, "verdict": "no audio stream"}
    gates = []
    if out.get("frame0", {}).get("verdict", "ok").startswith("BLANK"):
        gates.append("frame0")
    if out.get("motion", {}).get("verdict", "ok").startswith("FAIL"):
        gates.append("dead holds")
    if out.get("audio", {}).get("verdict", "ok") not in ("ok", "no audio stream"):
        gates.append("audio")
    out["gate_failures"] = gates
    return out


def pretty(r):
    p = r["probe"]
    v = p["video"]
    print("\n" + "=" * 72)
    print(r["file"])
    print("  %dx%d  %.2f fps  %.2fs  %.1f MB  %d kbps" % (
        v["width"], v["height"], v["fps"], p["duration"], p["size_mb"], p["bitrate_kbps"]))
    print("  audio: %s" % ("none" if not p["audio"] else "%s %dch %dHz" % (
        p["audio"]["codec"], p["audio"]["channels"], p["audio"]["sample_rate"])))
    f0 = r.get("frame0")
    if f0 and f0.get("available"):
        print("  frame 0: mean %.1f std %.1f ink %.2f%%  -> %s" % (
            f0["mean"], f0["std"], f0["ink_fraction"] * 100, f0["verdict"]))
    m = r.get("motion")
    if m and m.get("available"):
        print("  motion:  mean %.1f  p90 %.1f  max %.1f  cut-like %d  -> %s" % (
            m["mean"], m["p90"], m["max"], m["n_events"], m["verdict"]))
        print("  per-sec: %s" % m["per_sec"])
        if m["dead_holds"]:
            print("  dead:    %s" % m["dead_holds"])
        if m["beat_spikes"]:
            print("  beats:   %s" % m["beat_spikes"])
    a = r.get("audio")
    if a:
        if a.get("available"):
            print("  audio:   %.1f LUFS  LRA %s LU  TP %s dBTP  -> %s" % (
                a["integrated_lufs"], a["lra_lu"], a["true_peak_dbtp"], a["verdict"]))
        else:
            print("  audio:   no audio stream")
    if r["gate_failures"]:
        print("  GATE FAILURES: %s" % ", ".join(r["gate_failures"]))
    else:
        print("  gates: ok")


def main():
    ap = argparse.ArgumentParser(description="Measurable QA for product motion films.")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--frame0", action="store_true")
    ap.add_argument("--motion", action="store_true")
    ap.add_argument("--audio", action="store_true")
    ap.add_argument("--json", action="store_true")
    ns = ap.parse_args()

    want = [k for k in ("frame0", "motion", "audio") if getattr(ns, k)] or ["frame0", "motion", "audio"]
    results = []
    for f in ns.files:
        try:
            results.append(analyze(f, want))
        except Exception as exc:  # keep going across a batch
            results.append({"file": f, "error": str(exc)})

    if ns.json:
        print(json.dumps(results, indent=1))
    else:
        for r in results:
            if "error" in r:
                print("\n%s\n  ERROR: %s" % (r["file"], r["error"]))
            else:
                pretty(r)
        bad = [r["file"] for r in results if r.get("gate_failures")]
        print("\n%d file(s) checked, %d with gate failures" % (len(results), len(bad)))
        if bad:
            print("  " + "\n  ".join(bad))

    return 1 if any(r.get("gate_failures") for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
