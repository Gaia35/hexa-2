# hexa 2 look — medium-poly cartoon world

(Gaia, 2026-12-28) This file replaces the old defaults (the pale-blue room, faceless capsule figures, badges as the main visual, the steady wide shot with a few zoom ins, the wave panel as a fixed element). Finished videos stay as they are. See `style/una.md` for the old look.

**One line:** a medium-poly 3D cartoon world with one or two recurring, expressive characters, warm cinematic light, a real set that changes per short, real camera moves, and a hand-finished poster.

## Base template (from explainer-video's 133 styles)

- Base style: **`ai-risk-creature-fable`** — #31, *Illustrated Thought-Experiment Fable* (卡通寓言与思想实验动画), in `tools/explainer-video/styles/ai-risk-creature-fable/` (STYLE.md and demo/index.html).
- What we take from it: Three.js 3D shaped forms through a perspective camera, faceted medium-poly surfaces, one warm key light against darker planes, a narrow warm rim, a staged fable look. Read its STYLE.md as the quality bar.
- The template gives the technique and the light. The rules below give the channel its own art direction.

## World

- Medium-poly 3D: solid shapes with visible facets. No photo-realism, no tiny detail. A form reads in silhouette from 1080x1920.
- Real scale and real materials: wood, stone, metal, cloth, paper, glass, grass. Objects have weight; they cast and take shadows.
- Palette: warm cream `#FFF0CB` for daylight, amber `#FFC34D` for key light and warmth, teal `#599F95` for cool fill and rim and for "knows 2" ideas, brick red `#FA202C` only for the stop-at-1 pressure, umber and midnight `#741526`–`#0D0A12` for deep shade. The gold hexagon stays the sign of 2.

## Characters (recurring, with feeling)

- One or two recurring characters: Figure A and Figure B. The names rule still applies: never Una or Tua as figure names.
- Same two designs in every short: recognisable across shorts by proportion, silhouette, colours and clothes (one coat or hat detail). Build them once in a shared scene library so they look the same each time.
- They have faces: eyes, brows, mouth. They feel: interest, doubt, calm, alarm, delight. The face and body react to the line; eyes lead, body follows. Blink and breathe once in a while, but no idle bouncing.
- A figure appears only when the script needs her. A scene of only shapes and objects has no figures. In a comparison short, both clips use the same set and the same figures.

## Light (warm and cinematic)

- One warm key from one side (amber or cream), one cooler fill and rim (teal), soft cast shadows. Time of day comes from the set: morning gold, afternoon cream, lamp-lit dusk. Not flat pale daylight.
- Depth: near, mid and far planes; the background is darker and softer; a rim light separates a figure from the set.
- Calm or bright mood. No eerie mood, no horror darkness.

## Set (changes per short)

- Every short has a real set: a place with a floor, walls or land, and props with a reason to be there (a workshop, a kitchen, a bus, a hill, a dock, a classroom). Never the same room in two shorts in a row. The set comes from the script and the idea, never from a style picture.
- Props carry the idea: nothing is in the frame just for decoration.

## Camera (real moves)

- The camera is a physical camera in the 3D world: push-in, pull-back, track, crane, orbit or arc, tilt, rack to a detail and back. It moves with a reason: it follows a gesture, reveals the place, lands on the object a line is about, or holds a face.
- Cuts are allowed: wide → medium → detail → reaction → wide.
- A steady wide shot can hold a beat, but it is no longer the default. A 45 s short has 4 to 7 set-ups (a cut or a move counts as one); a 30 s short has 3 or 4. No move for every line: about one move or cut per 1.5 to 3 lines. Moves ease in and out; no linear sweeps.
- Every shot keeps brand, captions and figures inside the safe area; nothing clips. The optional atom zoom in `rules/look-and-camera.md` stays as a special move.

## Captions, brand, badges, bubbles, wave

- Brand "hexa 2" small at the top. Captions at the bottom, colored by speaker, one bubble at a time, readable at feed size.
- Badges ("STOPS AT ONE", "KNOWS 2") are small props inside the set (a sign, a stamp, a placard) when a comparison short needs them. They are not the main visual.
- Speech and thought bubbles and the green check are story beats when the script uses them, not a fixed template.
- The wave is drawn only when the script is about the wave. It is not a fixed style element.

## Poster (hand-finished)

- Take the poster from a frame of the final MP4 with ffmpeg (1080x1920): the frame that says the idea.
- Finish it by hand with the poster skills: `canvas-design` and `theme-factory` (anthropics/skills) for layout, type and palette, and `taste-skill` for art direction. One title, crisp lettering, a little paint or grain, the hexagon or "2" motif. Not a raw screenshot. Readable at feed size.

## What stays

- The subject and concept rules (`rules/concept.md`, `rules/knows-2.md`, `rules/stops-at-1.md`, `rules/wave-harmonics.md`).
- The 45 second limit, readable captions, the checks (clipping, z-fight, layout, audio), the library, and Gaia's YouTube uploads. The clipping and z-fight checks are hard rules, not style: they stay under this look. Finished videos stay as they are.
