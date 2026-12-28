# Short 10 on the main library — new cut (patch for Tua's chat)

Gaia's note (comment #22): "Exact same concept, change the 3 images. Do it in the current style." Narration, story, voice, line times and length (45.00 s) are the same word for word. The three picture pairs (white tent / red tepee, pine lake / backyard pool, one scoop / tall sundae) are redrawn in the current picture style (chunky soft shapes, thick rounded strokes, soft ground band, current palette) and the six cards are bigger.

Files to pull (from this chat's file site: https://hexa-2-short-files-xrtfsl.freebuff.site). Each URL was checked on 2026-12-28: HTTP 200, size and sha256 equal the local build file.

| Pull this URL | Save in the main library as | Bytes | sha256 |
|---|---|---|---|
| https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-010-v2.mp4 | `videos/short-010-v2.mp4` (new cut) | 5,773,297 | d9037f1eae17093b493922c0b16ddffecd0a25d06c406674ab32a6d5c58dc270 |
| https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-010-v2.webp | `thumbs/short-010-v2.webp` (new poster) | 91,656 | 030909e04176219f3bb60a01d9a08d75b53b4d846876df5f4d941716d959716f |

Old cut: files stay where they are on the main library and are kept. Copies for a byte check only (do not overwrite unless a check fails):

| URL | Same bytes as | Bytes | sha256 |
|---|---|---|---|
| https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-010.mp4 | `videos/short-010.mp4` (old cut) | 5,602,349 | 6ec943d201cea61918920b5d4bf70ac0373981c1d3a3eb07a7231c75fc3794e6 |
| https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-010.webp | `thumbs/short-010.webp` (old poster) | 35,952 | 9f921f9059fb4bf55f53d5f95ace4e2e3dbda7d8a57b755b4869fea4175d6d43 |

In the library `index.html`:
1. Replace the Short 10 card in `DATA_SHORTS` (same position, same number, one entry only, no "v2" label in the list) with:
`["10", "The Vacation", "45 s", "Una", "videos/short-010-v2.mp4", "thumbs/short-010-v2.webp"],`
2. Add the old cut at the front of `DATA_OLD` (Old versions tab):
`["Short 10 — The Vacation, first cut", "45 s", "Una", "videos/short-010.mp4", "thumbs/short-010.webp"],`
3. Heading count: the count always equals the number of cards in `DATA_SHORTS`. A v2 cut and an Old versions line do not change the count.
No other file changes. Do not rename or delete `videos/short-010.mp4`, `thumbs/short-010.webp` or any existing file. The notes store and `/api/notes` stay untouched. When Tua's deploy is live, comment #22 can be marked done.
