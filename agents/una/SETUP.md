# SETUP — make a fresh chat folder work like mine

Written from the Una chat on 2026-12-25. The versions below are what my chat has. I did not re-run this setup from zero today; the commands are the ones that build the same layout. A fresh chat folder has the path `/workspace/chats/<id>`. Below, `CHAT=$(pwd)` is that folder.

## 1. Where each file goes

| File in `agents/una/` | Goes to, in the chat folder |
| :--- | :--- |
| `AGENTS.md` | `<chat>/AGENTS.md` (the chat reads it at start) |
| `skills/ponytail/SKILL.md`, `skills/ponytail/LICENSE` | `<chat>/skills/ponytail/` |
| `tools/env.sh` | `<chat>/tools/env.sh` (then change the path, step 3) |
| `short-template/*` | Copy per short into `<chat>/projects/0NN-<name>/` (the `scene/` part into `scene/`). See `WORKFLOW.md` |
| channel files (`rules/`, `scripts/`, `style/`, `README.md`) | Already in the repo `Gaia35/hexa-2`. Get them into the chat folder so the chat can read them locally |

Commands for the channel files:

```bash
git clone --depth 1 https://github.com/Gaia35/hexa-2.git /tmp/hexa-2-dl
cp -r /tmp/hexa-2-dl/rules /tmp/hexa-2-dl/scripts /tmp/hexa-2-dl/style /tmp/hexa-2-dl/notes /tmp/hexa-2-dl/README.md /tmp/hexa-2-dl/agents .
rm -rf /tmp/hexa-2-dl
```

Reading and writing the repo: I read files with `curl https://raw.githubusercontent.com/Gaia35/hexa-2/main/<path>` and write with the Freebuff GitHub tool (`GITHUB_CREATE_OR_UPDATE_FILE_CONTENTS`, or `GITHUB_COMMIT_MULTIPLE_FILES` for many files), account `github_espy-aramu`, full file content inline. My chat has no git remote and no `gh` CLI.

## 2. Tools and versions

| Tool | Version I have | Where it lives in the chat folder |
| :--- | :--- | :--- |
| Node.js | v24.22.1 | system `node` |
| Video engine | `doorlessai/explainer-video`, package 4.0.0, MIT | `tools/explainer-video/` (with `node_modules/`) |
| Engine node deps | `playwright-core ^1.50.0`, `three ^0.170.0` | `tools/explainer-video/node_modules/` |
| Headless browser | chrome-headless-shell 159.0.8154.112 | `tools/browsers/chrome-headless-shell/linux-159.0.8154.112/chrome-headless-shell-linux64/chrome-headless-shell` |
| Chromium system libs | 69 packages (`libnss3`, `libgbm1`, `libgl1`, `libatk1.0-0t64`, ...) | downloaded `.deb` files in `tools/debs/`, extracted into `tools/libs/` |
| FFmpeg / FFprobe | 7.0.2 static (johnvansickle build) | `tools/bin/ffmpeg`, `tools/bin/ffprobe` |
| Python | 3.12.3 | `tools/venv/bin/python` (venv, `--system-site-packages` off) |
| Python packages | `edge-tts 7.4.2`, `numpy 2.5.5`, `pillow 13.0.0`, `scipy 1.18.1` | `tools/venv/lib/python3.12/site-packages/` |

How the pieces are used:
- Voices: `tools/explainer-video/core/audio/tts_align.py` (called with `tools/venv/bin/python`), which uses `edge-tts`. No API key. The build script refuses the offline fallback: it requires `"engine": "edge-tts"` in the JSON line that the engine prints.
- Mix: `tools/explainer-video/core/audio/mix_master.py` (with `synth_audio.py` for the music pad).
- Render, layout check, still frames: `tools/explainer-video/core/render/render-video.mjs` and `readcheck.mjs`.
- The three checks and the frame grabber are the `.mjs` files in each project's `scene/` folder (copied from `short-template/scene/`).

## 3. Exact setup commands

Run in the chat folder. Long steps come one at a time.

```bash
CHAT=$(pwd)
mkdir -p tools/bin tools/browsers tools/debs tools/libs

# 3.1 Python venv + packages
python3 -m venv tools/venv
tools/venv/bin/pip install --upgrade pip
tools/venv/bin/pip install edge-tts==7.4.2 numpy==2.5.5 pillow==13.0.0 scipy==1.18.1

# 3.2 FFmpeg static (ffmpeg + ffprobe into tools/bin)
curl -L https://johnvansickle.com/ffmpeg/releases/ffmpeg-release-amd64-static.tar.xz -o /tmp/ffmpeg.tar.xz
tar -xJf /tmp/ffmpeg.tar.xz -C /tmp
cp /tmp/ffmpeg-*-static/ffmpeg /tmp/ffmpeg-*-static/ffprobe tools/bin/
chmod +x tools/bin/ffmpeg tools/bin/ffprobe

# 3.3 Video engine + node deps
git clone --depth 1 https://github.com/doorlessai/explainer-video.git tools/explainer-video
rm -rf tools/explainer-video/.git
npm --prefix tools/explainer-video install

# 3.4 Headless browser
npx -y @puppeteer/browsers install chrome-headless-shell@159.0.8154.112 --path tools/browsers

# 3.5 Chromium system libs (only if chrome fails to start)
#     The 69 package names are in tools/debs in my chat, one .deb each.
#     Download the same set, then extract them instead of apt-installing:
cd tools/debs
apt-get download libacl1 libasound2t64 libatk-bridge2.0-0t64 libatk1.0-0t64 libatspi2.0-0t64 libattr1 \
  libavahi-client3 libavahi-common3 libbrotli1 libbsd0 libcairo2 libcap2 libcom-err2 libcups2t64 \
  libdatrie1 libdbus-1-3 libdrm2 libegl1 libexpat1 libfontconfig1 libfreetype6 libfribidi0 libgbm1 \
  libgcrypt20 libgl1 libgl1-mesa-dri libglib2.0-0t64 libglvnd0 libglx-mesa0 libglx0 libgpg-error0 \
  libgraphite2-3 libgssapi-krb5-2 libharfbuzz0b libice6 libk5crypto3 libkeyutils1 libkrb5-3 liblz4-1 \
  liblzma5 libmd0 libnspr4 libnss3 libpango-1.0-0 libpcre2-8-0 libpixman-1-0 libpng16-16t64 \
  libselinux1 libsm6 libsystemd0 libthai0 libwayland-server0 libx11-6 libxau6 libxcb1 libxcomposite1 \
  libxdamage1 libxdmcp6 libxext6 libxfixes3 libxi6 libxkbcommon0 libxrandr2 libxrender1 \
  libxshmfence1 libxt6t64 libxtst6 libxxf86vm1 libzstd1
cd "$CHAT"
for f in tools/debs/*.deb; do dpkg -x "$f" tools/libs; done

# 3.6 Environment file: copy from agents/una/tools/env.sh and fix the chat path
cp agents/una/tools/env.sh tools/env.sh
sed -i "s#/workspace/chats/a24216c1bbd21418f79a784f#$CHAT#g" tools/env.sh
```

Check that the paths in `tools/env.sh` are right for the new folder:

```bash
source tools/env.sh
node --version
tools/venv/bin/python --version
tools/bin/ffmpeg -version | head -1
ls -l "$CHROME_PATH"
ls tools/explainer-video/core/audio/tts_align.py tools/explainer-video/core/audio/mix_master.py \
   tools/explainer-video/core/render/render-video.mjs tools/explainer-video/core/render/readcheck.mjs
```

If the chrome build lands in a different version folder, change `CHROME_PATH` in `tools/env.sh` to the real path (the `chrome-headless-shell` binary inside `chrome-headless-shell-linux64/`).

## 4. Copy my instruction files into the chat folder

```bash
cp agents/una/AGENTS.md AGENTS.md
mkdir -p skills/ponytail
cp agents/una/skills/ponytail/SKILL.md agents/una/skills/ponytail/LICENSE skills/ponytail/
```

`AGENTS.md` is the file the chat reads at the start. It is the ponytail rules plus the channel rule: figure names stay Figure A and Figure B.

## 5. Scene fonts (Inter)

The scene loads three font files: `scene/fonts/inter-500.woff2`, `inter-700.woff2`, `inter-800.woff2`. They are binary, so they are not in this repo kit. My chat's files are Inter 500/700/800 (latin). Get the same font files into every new scene folder:

```bash
npm --prefix /tmp/inter-dl i @fontsource/inter@5.1.0
mkdir -p projects/0NN-<name>/scene/fonts
cp /tmp/inter-dl/node_modules/@fontsource/inter/files/inter-latin-500-normal.woff2 projects/0NN-<name>/scene/fonts/inter-500.woff2
cp /tmp/inter-dl/node_modules/@fontsource/inter/files/inter-latin-700-normal.woff2 projects/0NN-<name>/scene/fonts/inter-700.woff2
cp /tmp/inter-dl/node_modules/@fontsource/inter/files/inter-latin-800-normal.woff2 projects/0NN-<name>/scene/fonts/inter-800.woff2
```

If the browser warns that a font is missing, the files are in the wrong place: `index.html` reads `./fonts/inter-<weight>.woff2` relative to the scene folder.

## 6. Per short

Each short starts by copying `agents/una/short-template/` into `projects/0NN-<name>/` and editing the copy. That is in `WORKFLOW.md`.
