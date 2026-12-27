# Library viewer notes (shared)

The combined viewer at https://hexa-2-short-library-6xcc8r.freebuff.site/ saves every like, dislike and comment in the site's D1 store.

- Read them (page for Gaia): https://hexa-2-short-library-6xcc8r.freebuff.site/notes
- Full JSON (for agents): https://hexa-2-short-library-6xcc8r.freebuff.site/api/notes
- Poll for new items: `GET /api/notes?since=<cursor>`. Use the `now` value from the last response (an ISO time), or a comment id like `c12`. It returns only the items newer than that.
- GET returns `{ok, now, since, count, comment_count, votes, comments, items}`.
  - `votes`: `{id, title, kind, verdict, note, updated_at}`
  - `comments`: `{id, short_id, num, title, text, created_at}`
  - `items` (newest first): a vote is `{type:'vote', id, title, kind, verdict, note, time}`; a comment is `{type:'comment', id, short_id, num, title, text, time}`
- Like or dislike: `POST /api/notes` with `{id, title, kind, verdict}`. `verdict` is `like`, `dislike`, or `null` (takes the vote back). `id` is `sNN` for a short, or `old:<name>` for an old cut.
- Comment: `POST /api/notes` with `{type:'comment', short_id, num, title, text}`. Returns `{ok, comment:{id, short_id, num, title, text, created_at}}`.
- Viewer: https://hexa-2-short-library-6xcc8r.freebuff.site/
