# Scripts: how they are written and shared

## Where a script lives

- Every script is saved in the repo at `scripts/short-0NN.md`, using the short's library number.
- The chat that writes the script saves it there. The chat that builds reads it from there. Nobody retypes the lines into a message.
- A remake saves the new script at the same path and keeps the old lines in the build notes.

## The fixed shape of a script

1. Header: title, short number, length (up to 45 s), badge for each clip.
2. **Picture line.** One short paragraph: where each figure stands, where each prop sits, and who stays visible in frame. Both figures stay visible in every shot. If a prop would block a figure, the picture is wrong. If the short does not need characters, the picture line says so and there are no figures: do not generate them. A picture in `style/` is inspiration for the look only, never the set the short takes place in. (Gaia, 2026-12-25 10:10)
3. Beats: clip 1 and clip 2, step by step, with the zoom ins marked (3 in a 45 s video, 2 in a 30 s one).
4. Line list: every line, who says it, and the badge.
5. Notes: voices, sound, checks.

## Before the script goes to Gaia

- Read `rules/` and `style/` again.
- Run a fresh read: a context-free reader checks the script (Unslop). Fix every unclear point.
- Then send Buffy a short beat-by-beat summary and a title suggestion. Gaia approves the beats before any build. Lines Gaia approves do not change after that.
- A script without a picture line is not ready.
