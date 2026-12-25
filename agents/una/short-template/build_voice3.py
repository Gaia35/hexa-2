#!/usr/bin/env python3
"""Build the voice track for Short 023 "Before It's All Circles" from free neural TTS.

Voices: narrator (Andrew -6%), Figure A in clip 1 (Guy +24%, sharp),
Figure A in clip 2 (Brian -4%, calm), Figure B (Emma +4%, calm).
Outputs: out/lines/<id>.wav, out/voice.wav, scene/timeline.json, scene/ticks.json
"""
import json, subprocess, sys, wave, pathlib
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent
ENGINE = ROOT.parent.parent / "tools" / "explainer-video"
VENV_PY = ROOT.parent.parent / "tools" / "venv" / "bin" / "python"
FFMPEG = ROOT.parent.parent / "tools" / "bin" / "ffmpeg"
TTS = ENGINE / "core" / "audio" / "tts_align.py"

N = "en-US-AndrewNeural"
N_RATE = "+10%"
B_RATE = "+16%"
ASHARP = "en-US-GuyNeural"
ACALM = "en-US-BrianNeural"
BVOICE = "en-US-EmmaNeural"
# id, speaker, voice, rate, text, gap after (s)
LINES = [
    ("n01", "narrator", N, N_RATE, "There are not that many unique shapes.", 0.18),
    ("n02", "narrator", N, N_RATE, "Three sides. Four. Five. Six.", 0.18),
    ("n03", "narrator", N, N_RATE, "More sides, and more, until it looks like a circle.", 0.18),
    ("n04", "narrator", N, N_RATE, "Not many unique shapes before they are all circles.", 0.18),
    ("a01", "aSharp", ASHARP, "+28%", "Shapes are tied to numbers. One is a line. Fine. A line is a shape.", 0.18),
    ("a02", "aSharp", ASHARP, "+28%", "Two is round. Two is a circle.", 0.18),
    ("n05", "narrator", N, N_RATE, "For her, number two has no shape. So a circle fills the gap.", 0.58),
    ("n06", "narrator", N, N_RATE, "Same shapes. Same numbers. Now both know 2.", 0.18),
    ("b01", "b", BVOICE, B_RATE, "Shapes are tied to numbers. One gets an exception. A line is called a shape.", 0.18),
    ("b02", "b", BVOICE, B_RATE, "Two is tied to flatness.", 0.18),
    ("b03", "b", BVOICE, B_RATE, "Flatness is defined by the angles of the hexagon.", 0.18),
    ("n07", "narrator", N, N_RATE, "A flat plane, covered with hexagons. No gaps.", 0.18),
    ("b04", "b", BVOICE, B_RATE, "Atoms stack as hexagons. It is how they fit most harmoniously.", 0.18),
    ("b05", "b", BVOICE, B_RATE, "Do you see the hexagon? One ball, six around it.", 0.18),
    ("a03", "aCalm", ACALM, "-2%", "Yes. Six around one.", 0.18),
    ("n08", "narrator", N, N_RATE, "One line for one. One hexagon for two.", 0.18),
    ("n09", "narrator", N, N_RATE, "Same shapes. Same numbers. One shared picture.", 0.00),
]
TARGET = 45.0
END_MIN, END_MAX = 42.55, 43.45   # last line ends here; the rest is the calm end hold


def trim_silence(wav):
    tmp = wav.with_suffix(".trim.wav")
    fc = ("silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.03,"
          "areverse,silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.06,areverse")
    r = subprocess.run([str(FFMPEG), "-y", "-i", str(wav), "-af", fc, "-ar", "48000", "-ac", "2", str(tmp)],
                       capture_output=True, text=True)
    if r.returncode == 0 and tmp.stat().st_size > 1000:
        tmp.replace(wav)
    tmp.unlink(missing_ok=True)


PAUSE_KEEP = 0.09
PAUSE_MIN_RUN = 0.12


def compress_pauses(wav):
    with wave.open(str(wav), "rb") as w:
        n, ch, sr, sw = w.getnframes(), w.getnchannels(), w.getframerate(), w.getsampwidth()
        assert sw == 2
        x = np.frombuffer(w.readframes(n), dtype=np.int16).reshape(-1, ch).copy()
    mono = np.abs(x).max(axis=1).astype(np.float32) / 32768.0
    fr = int(0.01 * sr)
    nf = len(mono) // fr
    loud = mono[: nf * fr].reshape(nf, fr).max(axis=1) >= 0.012
    keep = np.ones(len(mono), dtype=bool)
    changed = 0
    i = 0
    while i < nf:
        if not loud[i]:
            j = i
            while j < nf and not loud[j]:
                j += 1
            s, e = i * 0.01, j * 0.01
            if s > 0.05 and e < len(mono) / sr - 0.05 and (e - s) >= PAUSE_MIN_RUN:
                a = int((s + PAUSE_KEEP / 2) * sr); b = int((e - PAUSE_KEEP / 2) * sr)
                keep[a:b] = False
                changed += 1
            i = j
        else:
            i += 1
    if not changed:
        return 0
    y = x[keep]
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(ch); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(y.astype(np.int16).tobytes())
    return changed


def wav_dur(p):
    with wave.open(str(p), "rb") as w:
        return w.getnframes() / w.getframerate()


def speech_segments(p):
    """Speech segments (start, end) in seconds, by loudness inside the wav."""
    with wave.open(str(p), "rb") as w:
        n, ch, sr, sw = w.getnframes(), w.getnchannels(), w.getframerate(), w.getsampwidth()
        x = np.frombuffer(w.readframes(n), dtype=np.int16).reshape(-1, ch).copy()
    mono = np.abs(x).max(axis=1).astype(np.float32) / 32768.0
    fr = int(0.01 * sr)
    nf = len(mono) // fr
    loud = mono[: nf * fr].reshape(nf, fr).max(axis=1) >= 0.012
    runs = []
    i = 0
    while i < nf:
        if loud[i]:
            j = i
            while j < nf and loud[j]:
                j += 1
            runs.append([i * 0.01, j * 0.01])
            i = j
        else:
            i += 1
    merged = []
    for r in runs:
        if merged and r[0] - merged[-1][1] < 0.055:
            merged[-1][1] = r[1]
        else:
            merged.append(r)
    return [[round(a, 3), round(b, 3)] for a, b in merged if b - a >= 0.05]


def main():
    lines_dir = ROOT / "out" / "lines"
    lines_dir.mkdir(parents=True, exist_ok=True)
    gaps = {lid: g for lid, _, _, _, _, g in LINES}
    for a in sys.argv[1:]:
        if a.startswith("GAPS="):
            for kv in a[5:].split(","):
                k, v = kv.split("=")
                gaps[k] = float(v)
    cursor = 0.25
    items = []
    for lid, speaker, voice, rate, text, _gap in LINES:
        wav = lines_dir / f"{lid}.wav"
        if not wav.exists() or "--force" in sys.argv:
            ok = False
            for attempt in range(4):
                r = subprocess.run([str(VENV_PY), str(TTS), "--text", text, "--lang", "en",
                                    "--voice", voice, f"--rate={rate}", "--out-wav", str(wav)],
                                   capture_output=True, text=True)
                out = r.stdout.strip().splitlines()
                info = json.loads(out[-1]) if out else {}
                if info.get("engine") == "edge-tts":
                    ok = True
                    break
                wav.unlink(missing_ok=True)
            if not ok:
                raise SystemExit(f"TTS fallback for {lid}: {r.stdout} {r.stderr}")
            trim_silence(wav)
        compress_pauses(wav)
        d = wav_dur(wav)
        segs = speech_segments(wav)
        items.append({"id": lid, "speaker": speaker, "voice": voice, "rate": rate, "text": text,
                      "start": round(cursor, 3), "dur": round(d, 3), "end": round(cursor + d, 3),
                      "segs": [[round(cursor + a, 3), round(cursor + b, 3)] for a, b in segs]})
        cursor += d + gaps[lid]
    print("total speech end:", round(cursor, 2))
    L = {it["id"]: it for it in items}
    for it in items:
        print(f'{it["id"]:4} {it["speaker"]:8} {it["start"]:6.2f} -> {it["end"]:6.2f}  segs={it["segs"]}  {it["text"]}')

    # ---- shape schedule: one side added per step (line 2 counts, then line 3 faster and faster to a circle)
    ticks = []      # {t, n}  n = number of sides; n = 0 means the plain circle
    n02, n03 = L["n02"], L["n03"]
    if len(n02["segs"]) == 4:
        count_t = [s[0] for s in n02["segs"]]
    else:
        count_t = [n02["start"] + (n02["dur"] * k / 4.0) for k in range(4)]
    ticks.append({"t": round(count_t[0], 3), "n": 3})          # the triangle holds on "Three sides."
    for k, n in zip([1, 2, 3], [4, 5, 6]):
        ticks.append({"t": round(count_t[k] - 0.04, 3), "n": n})   # square, pentagon, flat-top hexagon
    seq = [7, 8, 9, 10, 11, 12, 14, 17, 21, 27, 36, 0]
    t0 = n03["segs"][0][0] if n03["segs"] else n03["start"]
    t1 = n03["end"] - 0.10
    T = t1 - t0
    r = 0.72
    w = [r ** i for i in range(len(seq))]
    acc = 0.0
    for k, n in enumerate(seq):
        acc += w[k]
        t = t0 + T * (acc / sum(w))
        ticks.append({"t": round(t - 0.05, 3), "n": n})
    ticks.sort(key=lambda x: x["t"])

    inputs, filters = [], []
    for i, it in enumerate(items):
        inputs += ["-i", str(lines_dir / f"{it['id']}.wav")]
        ms = int(round(it["start"] * 1000))
        filters.append(f"[{i}:a]adelay={ms}|{ms}[a{i}]")
    mix = "".join(f"[a{i}]" for i in range(len(items)))
    fc = ";".join(filters) + f";{mix}amix=inputs={len(items)}:normalize=0:dropout_transition=0,alimiter=limit=0.95[out]"
    voice_wav = ROOT / "out" / "voice.wav"
    r2 = subprocess.run([str(FFMPEG), "-y", *inputs, "-filter_complex", fc, "-map", "[out]",
                        "-ar", "48000", "-ac", "2", str(voice_wav)], capture_output=True, text=True)
    if r2.returncode != 0:
        print(r2.stderr[-800:]); raise SystemExit("ffmpeg mix failed")

    end = items[-1]["end"]
    if not (END_MIN <= end <= END_MAX):
        raise SystemExit(f"n09 ends at {end:.2f}s; need {END_MIN}-{END_MAX}s (end hold inside {TARGET}s). Tune GAPS.")
    timeline = {"duration": TARGET, "lines": items, "speech_end": round(end, 3)}
    (ROOT / "scene" / "timeline.json").write_text(json.dumps(timeline, indent=1))
    (ROOT / "scene" / "ticks.json").write_text(json.dumps(ticks))
    print("ticks:", [(x["t"], x["n"]) for x in ticks])
    print("duration:", timeline["duration"], "end hold:", round(TARGET - end, 2))
    print("voice.wav bytes:", voice_wav.stat().st_size)


if __name__ == "__main__":
    main()
