# hexa 2 home base

This private repo is the shared home base for the hexa 2 video channel. Every agent reads it before it starts a new short, and starts every task at the graph map.

## Where the videos come from (Gaia, 2026-12-25 16:09)

- Every talk between Gaia and Buffy is the subject of the channel. What they conclude, and any picture Buffy can describe from it, is the next video.
- A short is a simple illustrated version of what was said. No story is made up for it, ever. See `rules/scripts.md`, "The logic read".
- The one thing under every short: people stop at one. They act and they imagine. They never check with the other. And 2 is the hexagon.
- What we said on 2026-12-25 that is ready to draw: `notes/the-talk-is-the-subject.md`.

## Folders

- `rules/` Written rules for the channel. Start here.
  - `rules/concept.md`: the channel concept in Gaia's words ("the shape of 2", the wave, tress and distress), and where the other rules live.
  - `rules/look-and-camera.md`: the format, comparison shorts, characters, the camera rule, the atom zoom, the names rule, the checks.
  - `style/look.md`: the current look (Gaia, 2026-12-28): medium-poly 3D cartoon world, base template `ai-risk-creature-fable` from explainer-video, recurring figures with faces, warm cinematic light, a real set per short, real camera moves, a hand-finished poster.
  - `rules/scripts.md`: how a script is written, saved and checked before it goes to Gaia.
  - `rules/knows-2.md` and `rules/stops-at-1.md`: the two kinds of people: what 2 means to them, how they speak and act.
  - `rules/wave-harmonics.md`: the wave picture and the dot rule.
  - `rules/model-hours.md`: guess the model hours before a big job, check the size of each step, and pick the right kind of model (light, balanced or heavy).
- `scripts/` Every script, one file per short: `scripts/short-0NN.md`. The chat that writes a script saves it here; the chat that builds reads it here.
- `style/` The look: `style/look.md` (current) and pictures of the finished shorts (the old pale look in `style/una.md`, kept as history). Pictures show the look, not the set.
- `notes/` Few, short design notes for the design agent. See `notes/the-talk-is-the-subject.md`: every talk with Gaia is the subject of a video, and what was said on 2026-12-25. Also `notes/to-be-bee-zoom-out.md`: the bee and the flower, "to be" (two and B), the zoom out, and the method for finding a know-2 idea.
- `agents/una/` Una's whole working self, the copy Tua is built from. `SETUP.md` section 7 holds the install steps for the skills and tools added on 2026-12-28 (free, no key).

## How agents use it

The graph map is the first step of thinking for every task — a script, a note, a rule change, a build or a question about an idea. Query it first, follow the links it shows, name the nodes and links in your report, and run `graphify update .` after any repo change. See `rules/graphify.md`.

1. Before writing a script: read `rules/`, `style/look.md` and the pictures in `style/` for the look only.
2. Write the script from `rules/scripts.md`, with the picture line, and save it in `scripts/short-0NN.md`.
3. One yes per short: when Gaia has already said yes to the idea, build straight away after the fresh read. Do not stop to ask him to approve the lines.
4. Before building: read the script from `scripts/short-0NN.md`, `style/look.md` and the pictures in `style/` again, for the look and colours. The set comes from the script, never from a style picture. If the script does not need characters, do not generate figures.
5. The names rule is in `rules/look-and-camera.md`.
6. See all your work from the knows-2 view, in every moment. Hexagons are the second dimension, so the view applies to every placement, story and reason. It should slow you down and make your work more intentional. (Gaia, 2026-12-24 16:06)
7. When you tell yourself a story, zoom out of it and observe it. That observation becomes a story; zoom out of that too. At every scale, look for the hexagon. (Gaia, 2026-12-24 23:44)

## Who adds what

- Gaia adds pictures (through Buffy) and design notes.
- Buffy keeps `rules/` up to date when Gaia confirms a new rule.
