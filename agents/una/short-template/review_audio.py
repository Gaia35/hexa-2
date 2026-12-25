#!/usr/bin/env python3
"""Audio review for Short 012: levels, voice presence per line, music bed under voice.

Checks:
  - mix integrated loudness target -14 LUFS (reported from ffmpeg ebur128 by the caller)
  - no clipping in mix.wav
  - every line has voice energy in voice.wav and in mix.wav
  - voice is clearly above the music bed while speaking (computed from the engine stems:
    voice.wav vs synth_bgm(minimal_pad) * BGM_GAIN * ducking -9 dB)
  - no line-to-line voice gap is longer than MAX_GAP (the calm music bed fills the pauses;
    mp4 check: no silence >= 0.8 s at -45 dB)
"""
import json, math, pathlib, sys, wave
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent
ENGINE_AUDIO = ROOT.parent.parent / "tools" / "explainer-video" / "core" / "audio"
sys.path.insert(0, str(ENGINE_AUDIO))
from synth_audio import synth_bgm, SR  # noqa: E402

BGM_GAIN = 0.8
MAX_GAP = 1.8
DUCK = 10 ** (-9.0 / 20)  # mix_master ducks the music by -9 dB under voice
tl = json.loads((ROOT / "scene" / "timeline.json").read_text())

def load(p):
    with wave.open(str(p), "rb") as w:
        assert w.getsampwidth() == 2, "expect 16-bit wav"
        n, ch, sr = w.getnframes(), w.getnchannels(), w.getframerate()
        x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        x = x.reshape(-1, ch).mean(axis=1)
    return x, sr

def db(v):
    return round(20 * math.log10(max(float(v), 1e-9)), 2)

mix, sr = load(ROOT / "out" / "mix.wav")
voice, _ = load(ROOT / "out" / "voice.wav")
dur = len(mix) / sr

def rms(x, a, b):
    s = x[int(a * sr): int(min(b, len(x) / sr) * sr)]
    return float(np.sqrt(np.mean(s ** 2))) if len(s) else 0.0

lines = []
for ln in tl["lines"]:
    lines.append({
        "id": ln["id"], "speaker": ln["speaker"], "start": ln["start"], "end": ln["end"],
        "voice_rms_dB": db(rms(voice, ln["start"], ln["end"])),
        "mix_rms_dB": db(rms(mix, ln["start"], ln["end"])),
    })

gaps = []
for i in range(len(tl["lines"]) - 1):
    a, b = tl["lines"][i]["end"], tl["lines"][i + 1]["start"]
    gaps.append({"after": tl["lines"][i]["id"], "seconds": round(b - a, 3)})

peak = float(np.max(np.abs(mix)))
clipped = int(np.sum(np.abs(mix) >= 0.999))
# voice speech frames (50 ms frames above -40 dB)
fr = int(0.05 * sr)
lv = [db(rms(voice, i / sr, i / sr + 0.05)) for i in range(0, len(voice) - fr, fr)]
voiced = [v for v in lv if v > -40]
voice_speech_db = round(sum(voiced) / len(voiced), 2) if voiced else -99.0

bgm_raw = synth_bgm("minimal_pad", round(dur, 2))
bgm_rms_db = db(float(np.sqrt(np.mean(np.square(bgm_raw)))) * BGM_GAIN)
music_under_voice_db = round(bgm_rms_db + 20 * math.log10(DUCK), 2)
voice_over_music_db = round(voice_speech_db - music_under_voice_db, 2)

report = {
    "duration_s": round(dur, 3), "sample_rate": sr,
    "mix_peak_dBFS": db(peak), "clipped_samples": clipped,
    "voice_speech_rms_dB": voice_speech_db,
    "music_bed_rms_dB": bgm_rms_db,
    "music_under_voice_rms_dB": music_under_voice_db,
    "voice_over_music_dB": voice_over_music_db,
    "bgm": f"minimal_pad x{BGM_GAIN}", "sfx_events": len(json.loads((ROOT / "events.json").read_text())),
    "longest_gap_s": max(g["seconds"] for g in gaps),
    "lines": lines, "gaps": gaps,
}
report["checks"] = {
    "no_clipping": clipped == 0 and db(peak) < -0.5,
    "every_line_has_voice": all(l["voice_rms_dB"] > -35 and l["mix_rms_dB"] > -35 for l in lines),
    "voice_clear_over_music": voice_over_music_db >= 12.0,
    "music_audible_calm_bed": bgm_rms_db > -32.0,
    "no_long_dead_air": report["longest_gap_s"] <= MAX_GAP,
    "duration_matches_timeline": abs(dur - tl["duration"]) < 0.6,
}
report["passed"] = all(report["checks"].values())
(ROOT / "out" / "audio-review.json").write_text(json.dumps(report, indent=1))
print(json.dumps({k: report[k] for k in ("duration_s", "mix_peak_dBFS", "clipped_samples", "voice_speech_rms_dB",
      "music_bed_rms_dB", "music_under_voice_rms_dB", "voice_over_music_dB", "longest_gap_s", "checks", "passed")}, indent=1))
