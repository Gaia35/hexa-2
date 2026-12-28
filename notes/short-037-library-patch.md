# Short 37 on the main library — patch for Tua's chat (not deployed from this chat)

The main library site (8e565e58-5daa-4b70-be15-5ec438669a05, https://hexa-2-short-library-6xcc8r.freebuff.site) is deployed from Tua's chat, so Tua adds Short 37 from that chat. Nothing on the live site was changed from here. Short 34 and Short 36 cards (their own LIBRARY-PATCH.md notes) are still Tua's to add as agreed; this note is only for Short 37.

Files to add (pull from the file site below, or copy from this folder):
- `videos/short-037.mp4` = this folder's `hexa2-short-037.mp4` (4,421,880 bytes, sha256 13109ed4195d79269d68e2673b95b3b5d42f3027df3ccb3da2d541f6391e373e)
- `thumbs/short-037.webp` = this folder's `poster.webp` (21,384 bytes, sha256 fd00d06f4bd9a1e5a11183cb8139a2a85635fa59342560dfd565dd63f0819824)

File site (checked 2026-12-28: HTTP 200, byte size and sha256 equal the build files):
- https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-037.mp4
- https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-037.webp

One card at the front of `DATA_SHORTS` in the library `index.html` (author shown as "Una", as for Short 32):
`["37", "The Math Teacher", "60 s", "Una", "videos/short-037.mp4", "thumbs/short-037.webp"],`
Also change the heading count in the same file so it equals the number of cards in `DATA_SHORTS` (for example "All 37 shorts, newest first." when all pending cards are in).
No other file changes. Do not rename or duplicate existing files. The notes store and `/api/notes` stay untouched.
