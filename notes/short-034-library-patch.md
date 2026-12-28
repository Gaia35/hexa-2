# Short 34 on the main library — patch for Tua's chat (not deployed from this chat)

The main library site (8e565e58-5daa-4b70-be15-5ec438669a05, https://hexa-2-short-library-6xcc8r.freebuff.site) is deployed from Tua's chat. Gaia chose to let Tua add Short 34 from that chat. Nothing on the live site was changed from here.

Files to add (pull from the file site below, or copy from this folder):
- `videos/short-034.mp4` = this folder's `hexa2-short-034.mp4` (3,781,741 bytes, sha256 91c8efd3a0bea35339356a83cd9b5b8f38c70b5bdb3fad1124de6c3498c5aae9)
- `thumbs/short-034.webp` = this folder's `poster.webp` (37,912 bytes, sha256 01514dd8e17d341bd494ac95bbfd4e20400d6fe012a0aadd2a961b35af659b05)

File site (checked 2026-12-28: HTTP 200, byte size and sha256 equal the build files):
- https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-034.mp4
- https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-034.webp

One card at the front of `DATA_SHORTS` in the library `index.html` (author shown as "Una", as for Short 32):
`["34", "The Empty Slot", "45 s", "Una", "videos/short-034.mp4", "thumbs/short-034.webp"],`
Also change the heading count in the same file so it equals the number of cards in `DATA_SHORTS` (for example "All 37 shorts, newest first." when all pending cards are in).
No other file changes. Do not rename or duplicate existing files. The notes store and `/api/notes` stay untouched.
