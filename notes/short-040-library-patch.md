# Short 40 on the main library — patch for Tua's chat (not deployed from this chat)

The main library site (8e565e58-5daa-4b70-be15-5ec438669a05, https://hexa-2-short-library-6xcc8r.freebuff.site) is deployed from Tua's chat, so Tua adds Short 40 from that chat. Nothing on the live site was changed from here. This note is only for Short 40.

Files to add (download from the files site, or copy from this chat's build folder):
- `videos/short-040.mp4` = https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-040.mp4 (5,103,874 bytes, sha256 2b234585e41b00e621343daca02735ae39f6f5106088e2537b46271d9fc18a24) = `hexa2-short-040.mp4`
- `thumbs/short-040.webp` = https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-040.webp (30,380 bytes, sha256 027f7944517db73d522f51c1f501e2fa0c1a45e7b1867693040c310a43386176) = `poster.webp`

One card at the front of `DATA_SHORTS` in the library `index.html` (author shown as "Buffy"):
`["40", "The Slot Was Never Cut", "45 s", "Buffy", "videos/short-040.mp4", "thumbs/short-040.webp"],`
Also change the heading count in the same file to "All 40 shorts, newest first." ("All 39 shorts, newest first." if Short 39 is not yet in).
No other file changes. Do not rename or duplicate existing files. Old versions stay as they are. The notes store and `/api/notes` stay untouched.
