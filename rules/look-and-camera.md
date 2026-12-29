# hexa 2 look, camera and rules

## Format

- Channel: hexa 2. A faceless YouTube Shorts channel.
- 9:16, 1080x1920, 24 fps.
- Look: the medium-poly 3D cartoon world in `style/look.md` (Gaia, 2026-12-28). Warm cinematic light, a real set that changes per short, real camera moves, and a hand-finished poster. The old pale-blue room look (`style/una.md`) is kept only for the finished shorts.
- No flat 2D bird's-eye style. Vary the settings: not always a park with birds. (Gaia, 2026-12-24 16:21)
- Calm male narrator, calm and clear. Other voices swing to the extremes. The wave: `rules/wave-harmonics.md`.
- Brand "hexa 2" at the top.
- Captions at the bottom, colored by speaker. One bubble at a time.
- Speech and thought bubbles with pictures: the speaker shows what they mean, the listener pictures a variant and checks with a clear question, the speaker confirms or corrects, and the agreed picture gets a green check. This is a story beat, not a fixed visual template.
- Length: up to 45 seconds. It can be shorter if there is not enough information or the cuts run too slow. (Gaia, 2026-12-25 02:59)

## Comparison shorts

- Clip 1 first, then clip 2 in the same set, with the same figures.
- Badges: "STOPS AT ONE / SELF" for clip 1, "KNOWS 2" for clip 2. Show them as small props in the set, not as the main visual.
- In a "KNOWS 2" clip, both people know 2. Both give small chunks. Both can ask checking questions, in either direction. Listener replies are clear questions. A yes returns to neutral.
- People who stop at 1 speak in commands (imperative). They push for actions to match their words. They treat disagreement as an argument or a fight.

## Style pictures and characters (Gaia, 2026-12-25 10:10)

- A picture in `style/` is style inspiration only: colours, light, materials, shape language. It is not the set. The video does not have to take place in the place shown in a reference picture, and does not copy its props, its layout or its set pieces.
- If a video does not need characters, do not generate the figures again. No figures standing in a scene that only needs balls, shapes or objects. Add characters only when the story or the idea needs them.
- How many figures are on screen is up to the script. One figure, two figures, or none. A figure is shown when the script needs her in that shot, and a prop or frame does not block her. There is no rule that both characters are visible in every shot. (Gaia, 2026-12-25 10:19)

## Camera (Gaia, 2026-12-28)

- Real camera moves in a 3D world: push-in, pull-back, track, crane, orbit, tilt, rack to a detail. Cuts between shots are allowed. See `style/look.md`.
- A 45 s short has 4 to 7 set-ups; a 30 s short has 3 or 4. No move for every line.
- Each move goes to what a line is about, a part of the set, or a face with its feeling. Moves ease in and out.
- The old rule (a steady wide shot with 2 or 3 zoom ins) is dropped as the default.

## Optimizations (Gaia, 2026-12-29)

- Every 3D scene uses these to stay fast: camera culling and backface culling, frustum culling (skip objects the camera cannot see), occlusion culling (skip objects hidden behind nearer objects), LODs (simpler shapes at a distance) and chunk loading (draw the world in parts). (Gaia, 2026-12-29)

## Atom zoom (Gaia, 2026-12-23 18:58)

- When atoms are mentioned, not every time, the camera can do a quick move into the character, or an object, or the set, and show a hexagonal packed array of balls.
- One single hexagon gets highlighted.
- Then the camera moves back out to the main frame.
- This is an optional extra move.

## Names rule

- The video figures stay unnamed: Figure A and Figure B in text. Both take "her".
- Una and Tua are the names of the two agent chats. Never use them as character names.

## Checks before any final render

- These checks are hard rules, not style. They stay under every look. A note to ignore a style rule never removes them. (Gaia, 2026-12-28)
- Clipping check: no unwanted clipping of objects. A failed check stops the render. (Gaia, 2026-12-24)
- Z-fighting check: no flicker where two surfaces share a depth. Keep a real gap between layers, and use polygonOffset on flat decals. A failed check stops the render. (Gaia, 2026-12-28)
- Look at stills from the final MP4 at each set-up and check for z-fighting and clipping by eye too. The checks run before every render. No step is skipped to save time.
- Layout check: no text overlap, nothing out of frame (`readcheck.mjs`).
- Audio check: about -14 LUFS, true peak under -1 dBFS, no clipping. The build cannot hear with ears, so Gaia checks the voices.
- Optional extra reads, free and local: `ffmpeg-skill edit ... --lufs -14` checks the file it wrote, and `claude-video-vision` watches a clip (frames plus a Whisper transcript with times). See `agents/una/SETUP.md`, section 7.
- Nothing is published or uploaded. Gaia uploads the MP4 himself to YouTube as a Short with his handle @hexa2official (he must confirm the handle in YouTube Studio).
