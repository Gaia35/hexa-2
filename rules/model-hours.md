# Model hours and job size

Read if: before a build, a long render, many fixes, a sync, a patch, a note or a file pull.
Skip if: never; read before you start.

Model hours are the working time a chat has left on its model. Before a big job, guess how many hours it will take. Add up the parts: hours left, file size, render time, and the number of fixes. Compare the guess with the hours left.

- If the job fits in the hours left, do it in this turn.
- If the job is bigger than the hours left, cut it into pieces. Do one piece per turn. Stop at a clean point. Write the next step down so the next turn can carry on.
- Say the guess at the start of the turn, in one line.
- Look at the size of each step too: hours left, file size, render time. Pick the step that fits.

## Which kind of model fits which kind of job

- **Light model**: library syncs, patches, notes, file pulls, small text changes, and checks.
- **Balanced model**: normal scripts, scenes, one short build or render, with time left for fixes.
- **Heavy model**: big builds, long renders, many fixes across many files, or a job that cannot be cut into pieces.

Do not use a heavy model for a light job. Do not use a light model for a heavy job that fits in one piece. If you are not sure, guess high and cut the job into pieces.
