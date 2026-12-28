# Short 8 on the main library — new cut (patch for Tua's chat)

Gaia's note (comment #21): "Take this narration and make new visuals with updated style." The narration is word for word the same (15 narrator lines, same voice, same times, same 45.00 s). Only the visuals are new: rebuilt in the current channel look (pale blue room, cream table, chunky beveled tiles, four-pane window, soft blue rounded cube). Same story beats, same 2 zoom ins.

Files to pull (from this chat's file site: https://hexa-2-short-files-xrtfsl.freebuff.site). Each URL was checked on 2026-12-28: HTTP 200, size and sha256 equal the local build file.

| Pull this URL | Save in the main library as | Bytes | sha256 |
|---|---|---|---|
| https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-008-v2.mp4 | `videos/short-008-v2.mp4` (new cut) | 3,525,986 | 91b6beba260cfaadea68c21b93d64424fadcebed7d0aab48292175b0dbc2be05 |
| https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-008-v2.webp | `thumbs/short-008-v2.webp` (new poster) | 59,448 | 56d8c9233d18fd92147c52dd75c08f21b69685481dd691f8aa013a0baab14973 |

Old cut: files stay where they are on the main library and are kept. Copies for a byte check only (do not overwrite unless a check fails):

| URL | Same bytes as | Bytes | sha256 |
|---|---|---|---|
| https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-008.mp4 | `videos/short-008.mp4` (old cut) | 3,123,885 | 4fea700c975159ab6b4db251694ccaa4bb2adfd3484e246e81cea4ca550529c0 |
| https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-008.webp | `thumbs/short-008.webp` (old poster) | 30,178 | c2d10dfaf9135aebfd052adee08d7c5581e80ecd64440f0af48cd58bb04399c5 |

In the library `index.html`:
1. Replace the Short 8 card in `DATA_SHORTS` (same position, same number, one entry only, no "v2" label in the list) with:
`["8", "The Shape of 2, Fixed", "45 s", "Una", "videos/short-008-v2.mp4", "thumbs/short-008-v2.webp"],`
2. Add the old cut at the front of `DATA_OLD` (Old versions tab):
`["Short 8 — The Shape of 2, Fixed, first cut", "45 s", "Una", "videos/short-008.mp4", "thumbs/short-008.webp"],`
3. Heading count: the count always equals the number of cards in `DATA_SHORTS`. A v2 cut and an Old versions line do not change the count.
No other file changes. Do not rename or delete `videos/short-008.mp4`, `thumbs/short-008.webp` or any existing file. The notes store and `/api/notes` stay untouched. When Tua's deploy is live, comment #21 can be marked done.
