#!/usr/bin/env python3
"""Short 023 sound events from the real voice timeline (pops, ticks, chimes, whooshes)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
tl = json.loads((ROOT / "scene" / "timeline.json").read_text())
L = {l["id"]: l for l in tl["lines"]}
at = lambda i, e="start": L[i][e]
seg = lambda i, k: L[i]["segs"][min(k, len(L[i]["segs"]) - 1)]
r2 = lambda x: round(x, 3)

FLASH_IN = at("n05", "end") + 0.02
T_FLIP = seg("n05", 1)[0] + 0.65 * (seg("n05", 1)[1] - seg("n05", 1)[0])
T_EXC = seg("b01", 1)[0] + 0.62 * (seg("b01", 1)[1] - seg("b01", 1)[0])
T_ATOM = at("b05") + 0.64
T_CHK1 = at("a03") + 0.06
T_CHK2 = at("n08") + 0.14
T_SETTLE = at("n04") + 0.12
T_PLANE = at("b02")
T_TILE = at("b03") - 0.22
T_GLOW = at("n07") - 0.05
T_BALLS = at("b04") - 0.02

# shape ticks: same rule as scene/index.html shapeTicks()
n02, n03, n04 = L["n02"], L["n03"], L["n04"]
ct = [s[0] for s in n02["segs"]]
ticks = [{"t": ct[0], "n": 3}] + [{"t": ct[k + 1] - 0.04, "n": n} for k, n in enumerate([4, 5, 6])]
seq = [7, 8, 9, 10, 11, 12, 14, 17, 21, 27, 36]
t0, t1 = n03["segs"][0][0], n03["end"] - 0.12
w = [0.78 ** i for i in range(len(seq))]
acc, raw = 0.0, []
for i, n in enumerate(seq):
    acc += w[i]
    raw.append({"t": t0 + (t1 - t0) * acc / sum(w) - 0.04, "n": n})
for i in range(len(raw) - 2, -1, -1):
    if raw[i + 1]["t"] - raw[i]["t"] < 0.075:
        raw[i]["t"] = raw[i + 1]["t"] - 0.075
ticks += raw + [{"t": n04["start"] + 0.12, "n": 0}]
ticks.sort(key=lambda k: k["t"])

ev = []
def add(t, sfx, gain=0.72, pan=0.0):
    ev.append({"t": r2(t), "sfx": sfx, "gain": gain, "pan": pan})

# bubbles: pop on the speech bubble, soft pop on the thought bubble
add(at("a01") - 0.06, "pop", 0.72, -0.35)
add(at("a02") - 0.06, "pop", 0.72, -0.35)
add(at("n05") - 0.06, "pop", 0.58, -0.35)
add(at("b01") - 0.06, "pop", 0.72, -0.35)
add(at("b02") - 0.06, "pop", 0.70, -0.35)
add(at("b05") - 0.06, "pop", 0.72, -0.35)
add(at("a03") - 0.06, "pop", 0.72, 0.35)
add(at("n08") - 0.06, "pop", 0.72, -0.35)
# shape ticks: one quiet tick for each added side / each step; skip the first (triangle holds) and too-close twins
last = -9.0
for k in ticks:
    if k["n"] == 3:
        continue
    if k["t"] - last < 0.07:
        continue
    add(k["t"], "data_tick", 0.5, -0.12)
    last = k["t"]
add(T_SETTLE + 0.04, "data_tick", 0.42, -0.12)
# red X on "no shape"
add(T_FLIP, "chime", 0.66, -0.35)
# white fade to the knows-2 view
add(FLASH_IN - 0.04, "whoosh", 0.8, 0.0)
# clip 2: plane and hexagon, tiling, glow, packed balls
add(T_PLANE + 0.03, "pop", 0.52, 0.2)
add(T_TILE + 0.02, "data_tick", 0.45, 0.2)
add(T_TILE + 0.14, "data_tick", 0.40, 0.2)
add(T_TILE + 0.24, "data_tick", 0.36, 0.2)
add(T_GLOW + 0.1, "chime", 0.42, 0.2)
add(T_BALLS + 0.03, "pop", 0.52, 0.2)
# green check on "exception"
add(T_EXC, "chime", 0.80, -0.35)
# atom zoom and the two green checks
add(T_ATOM - 0.04, "whoosh", 0.55, 0.2)
add(T_CHK1, "chime", 0.86, 0.35)
add(T_CHK2, "chime", 0.80, -0.35)

ev.sort(key=lambda e: e["t"])
(ROOT / "events.json").write_text(json.dumps(ev, indent=1))
(ROOT / "scene" / "events.json").write_text(json.dumps(ev, indent=1))
print(f"{len(ev)} events; ticks {len(ticks)}; T_FLIP {T_FLIP:.2f} T_EXC {T_EXC:.2f} T_ATOM {T_ATOM:.2f} T_CHK1 {T_CHK1:.2f} T_CHK2 {T_CHK2:.2f}")
for k in ticks:
    print(f"  tick {k['t']:.2f} n={k['n']}")
