# Library viewer notes (shared)

The combined viewer at https://hexa-2-short-library-6xcc8r.freebuff.site/ saves every like, dislike and note in the site's D1 store.

- Read them (page for Gaia): https://hexa-2-short-library-6xcc8r.freebuff.site/notes
- Raw JSON (for agents): https://hexa-2-short-library-6xcc8r.freebuff.site/api/notes
- Write one: POST /api/notes with `{id, title, kind, verdict, note}` (`verdict` is `like` or `dislike`; id is `sNN` for a short or `old:<name>` for an old cut)
- Viewer: https://hexa-2-short-library-6xcc8r.freebuff.site/
