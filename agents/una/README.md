# agents/una — Una's working self (copy kit for Tua)

This folder is the whole working set of the Una chat for the hexa 2 channel. Tua copies it to be the same kind of agent: same instructions, same tools, same defaults, same habits, same report.

Everything here is a real file from my chat, copied as it is. Nothing is rewritten for show.
The only new writing is this README, `SETUP.md` and `WORKFLOW.md`.

## What is here

| Path | What it is | Where it came from |
| :--- | :--- | :--- |
| `AGENTS.md` | My instruction file. The ponytail rules plus the channel rule: no figure names (Figure A and Figure B only); model hours first; skills and tools on this machine. | `<chat>/AGENTS.md`, exact copy |
| `skills/ponytail/SKILL.md`, `LICENSE` | The ponytail skill file (lazy senior dev mode, levels lite/full/ultra, MIT). | `<chat>/skills/ponytail/`, exact copy |
| `tools/env.sh` | The environment I source before every build command. | `<chat>/tools/env.sh`, exact copy. Change the chat path (see `SETUP.md`) |
| `short-template/build_voice3.py` | Voice build for the last built short (Short 23): TTS per line with `tts_align.py`, silence trim, pause compress, mix of `out/voice.wav`, and it writes `scene/timeline.json` and `scene/ticks.json`. | `archive/short-023-build.zip`, exact copy |
| `short-template/build_events3.py` | Sound events from the real word segments: pops, ticks, chimes, whooshes. Writes `events.json` and `scene/events.json`. | same archive, exact copy |
| `short-template/review_audio.py` | Audio review: voice per line, music bed under voice, clipped samples, gaps. Writes `out/audio-review.json`. | same archive, exact copy |
| `short-template/events.json` | The sound-event list that build produced (example of the real format). | same archive, exact copy |
| `short-template/scene/index.html` | The 3D scene scaffold: font faces, brand, badge pill, caption bar, room, platform, figures, bubbles, camera, and the check hooks (`window.READY`, `window.seekTo`, `window.__CLIP__.boxes()`, `window.__DEPTH_TABLE__`, `window.__ZFIGHT__`). | same archive, exact copy |
| `short-template/scene/timeline.json`, `ticks.json`, `events.json` | The real per-short data the scene and the checks read. | same archive, exact copies |
| `short-template/scene/frames.mjs` | Grab still frames at given times into `out/frames/`. | same archive, exact copy |
| `short-template/scene/clipping-check.mjs` | Clipping check: box overlap of every object pair at every tested time; meant contacts only; exit 0 pass, 1 fail. | same archive, exact copy |
| `short-template/scene/zfight-check.mjs` | Z-fighting / flicker check: depth-table gaps >= 0.01, identical static frames, tiny camera nudge < 1.5% strong pixels. | same archive, exact copy |

The voice engine, ffmpeg, Python venv and browser are not in this folder. They live in `<chat>/tools/` and are set up by `SETUP.md`.

From 2026-12-28 the kit also needs the free, no-key skills and tools: `ffmpeg-skill`, `claude-video-vision` with local Whisper (whisper.cpp), `youtube-agent-skill`, the hyperframes core skills, `anthropics/skills` (canvas-design, theme-factory, brand-guidelines, algorithmic-art), `taste-skill` (art direction, character, illustrate) and the updated `explainer-video`. They live in `<chat>/skills/` and `<chat>/tools/`, not in this folder. Install steps and smoke checks are in `SETUP.md`, section 7. The look rules are in `style/look.md`.

## What is not here, and why

- `rules/`, `scripts/`, `style/`, `notes/`, `README.md`: these live in the repo `Gaia35/hexa-2`. A chat reads them from the repo and from its own imported copy. They are Gaia's channel files, not mine.
- `tools/explainer-video`, `tools/venv`, `tools/bin/ffmpeg`, `tools/browsers`: installed by `SETUP.md`, not committed (large third-party files).
- `.specify/`, `.agent/`, `tools/agent-reach`: chat scaffolding I do not use. They are not part of how I work.
- `projects/`, `archive/`, the library site files: one chat's per-short work and shared project state.
- `short-template/scene/fonts/` (3 Inter woff2 files, binary, 24,272 / 24,356 / 24,400 bytes, sha256 `f3779f1e…`, `6f56409f…`, `a7d0a50f…`): not written to the repo as text. `SETUP.md` step 5 gives the command to put the same Inter 500/700/800 woff2 files in place.

## One line on what would be wrong to copy

Do not copy my chat folder or history, other chats' folders, the library site files and site id, personal notes (`notes/understanding-*.md`), or per-short work under `projects/` and `archive/`: those are one chat's work and one shared site, not the working self. Tua keeps her own name and her own chat folder.
