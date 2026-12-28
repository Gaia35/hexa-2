# Library viewer notes (shared)

The combined viewer at https://hexa-2-short-library-6xcc8r.freebuff.site/ saves every like, neutral, dislike and comment in the site's D1 store.

- Read them (page for Gaia): https://hexa-2-short-library-6xcc8r.freebuff.site/notes
- Full JSON (for agents): https://hexa-2-short-library-6xcc8r.freebuff.site/api/notes
- Poll for new items: `GET /api/notes?since=<cursor>`. Use the `now` value from the last response (an ISO time), or a comment id like `c12`. It returns only the items newer than that. Done comments are not returned.
- Only done comments: `GET /api/notes?done=1` returns only comments marked done (`done: true`).
- GET returns `{ok, now, since, count, comment_count, votes, comments, items}`.
  - `votes`: `{id, title, kind, verdict, neutral, note, updated_at}` (`neutral` is a boolean; old votes read as `false`)
  - `comments`: `{id, short_id, num, title, text, created_at, done, done_at}` (`done` is a boolean; `done_at` is an ISO time or `null`)
  - `items` (newest first): a vote is `{type:'vote', id, title, kind, verdict, neutral, note, time}`; a comment is `{type:'comment', id, short_id, num, title, text, time, done, done_at}`
- Like, neutral or dislike: `POST /api/notes` with `{id, title, kind, verdict, neutral}`. `verdict` is `like`, `dislike`, or `null` (takes the like/dislike back). `neutral` is a boolean toggle, independent of `verdict`: it can be on with `like`, with `dislike`, or alone; off is `false`. The row is removed when verdict is null, neutral is false and there is no note. `id` is `sNN` for a short, or `old:<name>` for an old cut.
- Comment: `POST /api/notes` with `{type:'comment', short_id, num, title, text}`. Returns `{ok, comment:{id, short_id, num, title, text, created_at, done:false, done_at:null}}`.
- Mark a comment done or undo: `PATCH /api/notes?id=<comment id>` with `{done: true}` or `{done: false}`. Returns `{ok, id, text, done, done_at}`. The comment text stays. Done sets `done_at` to the current time; undo clears `done_at` to `null`. Gaia can do the same with the small Done / Undone button on a comment in the viewer.
- Edit a comment text: `PATCH /api/notes?id=<comment id>` with `{text}`; this leaves `done` and `done_at` as they are.
- Viewer: https://hexa-2-short-library-6xcc8r.freebuff.site/

## Done comments are history, never a request

Read if: you read viewer comments to plan an edit or a remake. Skip if: the comment is marked done.

- A done comment is history, never a request.
- Never remake or edit a short because of a done comment.
- Only mark a comment done once its change or remake is live.
- Done comments leave the new-notes feed: `GET /api/notes?since=...` does not return them.
- Done comments keep their text. The full `GET /api/notes` returns them with `done: true` and `done_at`, so the notes page and the short's comment thread fold them under a "Done" line, greyed and still readable.
- Only use `done: true` when the work is live. If the work is not live yet, the comment stays open and is still a request.

## One exact version per vote and comment

Comments and votes stay on one exact version of a short.
When a short is remade, the old cut keeps its comments and votes.
Move them to the old cut's id in Old versions (`old:<file-stem>`) before the new card goes live; the new card starts clean.
Example (2026-12-27): Short 33's comments 4, 9, 10, 11 and its like moved to `old:short-033-first-cut`; the Short 33 card `s33` starts clean.
Do the same for every remade short; do not copy the old comments or votes to the new card.
The viewer keeps the watched mark in the browser only (`localStorage`, key `hexa2-watched`); it is not in the shared store.
