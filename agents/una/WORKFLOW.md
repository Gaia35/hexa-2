# WORKFLOW — what I do, in order

Two kinds of turn: a **script turn** and a **build turn**. A script turn ends with a script for Gaia and a wait for her yes. A build turn starts only after Gaia's yes on the beats and lines.

**New look first (Gaia, 2026-12-28):** for any new cut, `style/look.md` overrides the older scene notes in this file where they differ (no default room, no steady-wide-only camera with 2-3 zoom ins, badges are small props, the wave only when the script is about the wave). Finished shorts keep their old build.

Before every command that uses node, python or ffmpeg: `source tools/env.sh`. Commands here have a 5-minute limit; a render runs in the background. Read and search files with the file tools (`read_files`, `code_search`, `glob`, `list_directory`), not with shell `cat`/`grep`/`find`.

## A. Script turn

1. **Read.** Query the map first (`graphify query`, `explain` or `path`; `rules/graphify.md`) and open the files its links show. Then `rules/scripts.md`, `rules/look-and-camera.md`, `style/look.md`, `rules/knows-2.md`, `rules/stops-at-1.md`, `rules/concept.md`; `README.md`; the last two or three scripts in `scripts/` (format and to avoid reused lines); the previous short script for the same scene if it is a remake.
2. **Write** `scripts/short-0NN.md` in the fixed shape: header (title, number, length, badge for each clip, figures, status), picture line (where each figure and prop sits, both figures in frame), beats with zooms marked (3 in 45 s: early, after half, last third about 33–39 s), line list (one row per line: who, badge, text), planned timing table, notes (voices, "what stays true" geometry, bubble pictures and order, knows 2, sound, checks).
3. **Fresh read (Unslop).** Spawn a context-free reader (`freebuff-projects-subagent`) told to read only the script file, with no channel background. It gives a score out of 10 and a list of unclear points. Fix every flag in the script, and record the fixes in a `## Fresh read` section at the end of the script.
4. **Push** `scripts/short-0NN.md` to `Gaia35/hexa-2` `main` with the GitHub tool (`GITHUB_CREATE_OR_UPDATE_FILE_CONTENTS`, full content inline). Check that the remote sha equals the local `git hash-object` (note: the raw URL can serve an old copy for a while; trust the commit result and the content API).
5. **Reply** to the user with: the title (and one alternate), a short beat-by-beat summary in plain words, the one point for Gaia to confirm, and the skipped/risk lines. Do not paste the full script. Stop and wait for her yes. No build, no render, no library change, no git commit of the script into the local workspace.

## B. Build turn (after Gaia says yes)

1. **Make the folder.** `projects/0NN-<name>/scene/`, `out/`. Put the approved script at `projects/0NN-<name>/script.md` (do not retype lines). Copy `agents/una/short-template/*` there: `build_voice3.py`, `build_events3.py`, `review_audio.py` at the project root; `scene/*` into `scene/` (including `fonts/`).
2. **Voices and timeline:** edit `build_voice3.py` for this short — the `LINES` table (id, speaker, voice, rate, text, gap), `TARGET` (30/45), `END_MIN`/`END_MAX` for the calm end hold, and the last-line `ticks` schedule. Voices and rates: Narrator Andrew, Figure A calm Brian, Figure A sharp Guy, Figure B Emma; rates from the script's notes, adjusted in small steps if the voice runs long. Then:
   ```bash
   cd projects/0NN-<name>
   ../../tools/venv/bin/python build_voice3.py            # add --force to redo wavs; GAPS=id=0.3,... to tune gaps
   ```
   It writes `out/lines/*.wav`, `out/voice.wav`, `scene/timeline.json`, `scene/ticks.json`. It fails if a line falls back from edge-tts, or if the last line ends outside `END_MIN..END_MAX`. Tune gaps with `GAPS=`, not by cutting words.
3. **Scene:** rewrite the picture in `scene/index.html` from `short-template/scene/index.html` — room, props, positions, palette, the big picture on the platform, bubbles (one at a time), badges, zoom windows from the script and `timeline.json`. Keep the hooks the checks need: `window.READY`, `window.seekTo(t)`, `window.__CLIP__.freeze(t)` and `.boxes()` (a world box per named object), `window.__DEPTH_TABLE__` (layer heights + camera near/far), `window.__ZFIGHT__.freeze(t)` and `.setJitter(dx)`. Both figures stay in frame in every shot, including the atom zoom.
4. **Sound events:** copy `build_events3.py` and set every event time from word segments in `timeline.json` (`L[id].segs`), not from guesses. One sound per real change; about 10–15 gentle events. Run it; it writes `events.json` and `scene/events.json`.
5. **Checks, before any render.** From `projects/0NN-<name>/scene`, with env sourced:
   ```bash
   node ../../../tools/explainer-video/core/render/readcheck.mjs index.html --aspect 9:16
   node frames.mjs 1.0 3.4 10.5 19.5 ...          # stills -> ../out/frames/t*.png; view them
   node clipping-check.mjs                        # -> ../out/clip/report.json; exit 0 = pass
   node zfight-check.mjs                          # -> ../out/zfight/report.json; exit 0 = pass
   ```
   - `readcheck`: needs `"passed": true`, `issues: []`. Fix layout until so.
   - `clipping-check.mjs`: update the `meant()` contact table and the `TIMES` list for this scene (`FA`/`FB` part names, floor, platform, plate, plateTop, and any new pair). Exit 1 stops the build. Read `out/clip/report.json`: `unwantedCount` must be 0; note `minClearance` and the nearest moving non-meant gap.
   - `zfight-check.mjs`: set `TIMES`, the depth-table gaps (each >= 0.01), `polygonOffset: true` on flat decals. Exit 1 stops the build. Pass = `issues: []`, static frames 0% changed, jitter max under 1.5% pixels.
   - View the stills (make a contact sheet with Python/PIL from `out/frames/`): look for what the numbers cannot show — both figures visible, bubbles readable, the spoken claim actually drawn.
6. **Mix and audio review:**
   ```bash
   cd ../..
   tools/venv/bin/python tools/explainer-video/core/audio/mix_master.py --duration 45 \
     --bgm minimal_pad --bgm-gain 0.8 --events-json projects/0NN-<name>/events.json \
     --voice projects/0NN-<name>/out/voice.wav --out projects/0NN-<name>/out/mix.wav
   cd projects/0NN-<name>
   ../../tools/venv/bin/python review_audio.py
   ../../tools/bin/ffmpeg -hide_banner -nostats -i out/mix.wav -filter_complex ebur128=peak=true -f null - 2>&1 | grep -E "^ +I:|LRA:|Peak:" | tail -3
   ```
   Target: about -14 LUFS integrated, true peak under -1 dBFS, 0 clipped samples, every line has voice, voice >= 12 dB over the music. A planned pause (for example 2.8 s in Short 25) is a design choice: raise `MAX_GAP` in `review_audio.py` with a comment that says why, never cut the pause.
7. **Render (background, log file):**
   ```bash
   cd "$CHAT"; source tools/env.sh
   setsid nohup node tools/explainer-video/core/render/render-video.mjs projects/0NN-<name>/scene/index.html \
     --aspect 9:16 --fps 24 --out projects/0NN-<name>/out/hexa2-short-0NN.mp4 \
     --poster projects/0NN-<name>/out/poster.webp --poster-time 44.2 \
     --audio projects/0NN-<name>/out/mix.wav > projects/0NN-<name>/out/render.log 2>&1 < /dev/null &
   ```
   Poll every 5 s until the file is non-empty and the process ends (about 1–2 min). `out/render.log` ends as JSON with `"ok": true`.
8. **Check the final MP4** (not just the mix):
   ```bash
   cd projects/0NN-<name>
   ../../tools/bin/ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,channels,sample_rate:format=duration,size -of default=nw=1 out/hexa2-short-0NN.mp4
   ../../tools/bin/ffmpeg -hide_banner -nostats -i out/hexa2-short-0NN.mp4 -filter_complex ebur128=peak=true -f null - 2>&1 | grep -E "^ +I:|LRA:|Peak:" | tail -3
   sha256sum out/hexa2-short-0NN.mp4 out/poster.webp
   ../../tools/bin/ffmpeg -hide_banner -loglevel error -y -ss 44.2 -i out/hexa2-short-0NN.mp4 -frames:v 1 out/t44.png
   ```
   View stills from the MP4 at the zoom ins, the atom zoom, the checks and the end hold.
9. **Four loose files.** Move `out/hexa2-short-0NN.mp4` to `hexa2-short-0NN.mp4` and `out/poster.webp` to `poster.webp` in the project folder, next to `script.md` and a new `BUILD-NOTE.md`. Then zip the rest and remove it:
   ```bash
   cd "$CHAT/projects"
   zip -r -q ../archive/short-0NN-build.zip 0NN-<name> \
     -x '0NN-<name>/hexa2-short-0NN.mp4' '0NN-<name>/poster.webp' '0NN-<name>/script.md' '0NN-<name>/BUILD-NOTE.md'
   rm -rf 0NN-<name>/scene 0NN-<name>/out 0NN-<name>/build_voice3.py 0NN-<name>/build_events3.py 0NN-<name>/review_audio.py 0NN-<name>/events.json
   ```
   Remakes keep the old cuts in `previous/` (or in the library under "Previously made"); an old MP4 is never overwritten.
10. **BUILD-NOTE.md** holds the numbers: MP4 bytes, duration (45.000 s), 1080x1920, 24 fps, codecs, bitrate, sha256; poster bytes + sha + frame time; zoom times in the final MP4; layout check numbers; clipping count and gap; z-fight numbers; audio numbers (LUFS, LRA, true peak, clipped samples, voice/music dB, events count); stills viewed; "Not checked by ear".
11. **Library** (`projects/short-library-una/`, not part of this folder): copy MP4 and poster into `public/videos/` and `public/thumbs/`, add one card to `public/index.html` ("Short 0NN — Title (45 s)", no "v2"), deploy with a new request id, then check the live URLs return 200 and the sha matches. Nothing is uploaded to YouTube; Gaia uploads.
12. **Reply** with what changed, the checks run and their numbers, what was skipped or not checked, and the risk. Say plainly what you did not see (for example: "I did not view the render in motion; I viewed stills at ...").

## C. Habits (every turn)

- Graph map first: before you think or write (any task), query the map (`graphify query`, `explain` or `path`) and open the files its links show. Name the nodes and links the map gave you in your reply. After any repo change, run `graphify update .` and say if the map is missing or stale.
- Model hours: before a big job (build, long render, many fixes), read `rules/model-hours.md`. Guess the hours it will take, compare with the hours left and the size of each step, say the guess at the start of the turn, and if it is bigger than the hours left, cut it into pieces with a checkpoint for the next turn. Light model: syncs, patches, notes, file pulls. Balanced or heavy model: builds, renders, long fixes.
- Say what you will do in one sentence, then do it. Batch independent tool calls.
- Report numbers, not adjectives. Bytes, seconds, LUFS, dBFS, counts, shas.
- End every reply with one or two lines: what you skipped or did not check, and the risk.
- Voices and music are measured by level and stems only; Gaia checks them by ear. Say so.
- Nothing published or uploaded without Gaia. Lines Gaia approved do not change. No figure names; Figure A and Figure B only.
- Do not build what was not asked. A script turn has no build; a file edit has no library deploy.
- Keep folders light: four loose files per short, one zip per short build in `archive/`, one copy of each MP4 and poster on the library site.
- A failed clipping check stops the render. Checks are never cut to save time.
- Do not touch other chats' folders, processes or branches.
