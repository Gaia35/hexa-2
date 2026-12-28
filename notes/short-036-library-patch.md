# Short 36 on the main library — patch for Tua's chat (not deployed from this chat)

The main library site (8e565e58-5daa-4b70-be15-5ec438669a05, https://hexa-2-short-library-6xcc8r.freebuff.site) is deployed from Tua's chat, so Tua adds Short 36 from that chat. Nothing on the live site was changed from here. Short 34's card (LIBRARY-PATCH.md from project 034) is still Tua's to add as agreed; this note is only for Short 36.

Files to add (pull from the file site below, or copy from this folder):
- `videos/short-036.mp4` = this folder's `hexa2-short-036.mp4` (5,167,561 bytes, sha256 7618ea50174d60b545d11af8a1ec2af838e36c5595ec5889f0d0b9493f64dbb4)
- `thumbs/short-036.webp` = this folder's `poster.webp` (42,084 bytes, sha256 94aa450319492556bda0cdd1939c6d8ecf8312b76895c77918b48afb68792fb3)

File site (checked 2026-12-28: HTTP 200, byte size and sha256 equal the build files):
- https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-036.mp4
- https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-036.webp

One card at the front of `DATA_SHORTS` in the library `index.html` (author shown as "Una", as for Short 32):
`["36", "The Bee Meeting", "45 s", "Una", "videos/short-036.mp4", "thumbs/short-036.webp"],`
Also change the heading count in the same file so it equals the number of cards in `DATA_SHORTS` (for example "All 37 shorts, newest first." when all pending cards are in).
No other file changes. Do not rename or duplicate existing files. The notes store and `/api/notes` stay untouched.
