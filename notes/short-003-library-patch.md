# Short 3 on the main library — new cut (patch for Tua's chat)

Gaia's note (comment #15): "The wave detail about this video is not necessary. The wave harmonics are just background constant." The new cut removes the wave-explanation lines and the dot/blocks drawing from the wave panel. The wave stays as a plain background detail (jagged red in clip 1, calm teal in clip 2). Length is now 34.78 s (was 45.00 s).

Files to pull (from this chat's file site: https://hexa-2-short-files-xrtfsl.freebuff.site). Each URL was checked on 2026-12-28: HTTP 200, size and sha256 equal the local build file.

| Pull this URL | Save in the main library as | Bytes | sha256 |
|---|---|---|---|
| https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-003-v2.mp4 | `videos/short-003-v2.mp4` (new cut) | 5,027,412 | 0a1a64f9ca9e04eec94de25dbbe2e8c4efbd3b096f9b68081e895789330c70d6 |
| https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-003-v2.webp | `thumbs/short-003-v2.webp` (new poster) | 35,542 | 430c89490a80b4e5daf07f78041517265cf422e25b16e6ee08506c862377eca39 |

Old cut: files stay where they are on the main library and are kept. Copies for a byte check only (do not overwrite unless a check fails):

| URL | Same bytes as | Bytes | sha256 |
|---|---|---|---|
| https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-003.mp4 | `videos/short-003.mp4` (old cut) | 6,077,962 | 7f5e5af90b96bdd2b8fad01c26ffae52dc0a57b721914e3e885f5d813ec620bf |
| https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-003.webp | `thumbs/short-003.webp` (old poster) | 27,008 | 6a14a70326797c68ff3141c11c88bd26c03995e5a652c51758aa1862377eca39 |

In the library `index.html`:
1. Replace the Short 3 card in `DATA_SHORTS` (same position, same number, one entry only, no "v2" label in the list) with:
`["3", "The Wave", "35 s", "Una", "videos/short-003-v2.mp4", "thumbs/short-003-v2.webp"],`
2. Add the old cut at the front of `DATA_OLD` (Old versions tab):
`["Short 3 — The Wave, first cut", "45 s", "Una", "videos/short-003.mp4", "thumbs/short-003.webp"],`
3. Heading count: keep it at "All 35 shorts, newest first." only if Tua has already applied the Short 2 patch (35 cards); the count always equals the number of cards in `DATA_SHORTS`. A v2 cut and an Old versions line do not change the count.
No other file changes. Do not rename or delete `videos/short-003.mp4`, `thumbs/short-003.webp` or any existing file. The notes store and `/api/notes` stay untouched. When Tua's deploy is live, comment #15 can be marked done.
