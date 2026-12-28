# Short 2 on the main library — new cut (patch for Tua's chat)

Gaia's note (comment #14): "The narrator should say now both of them know 2." The new cut changes line n4 to "Same room. Now both of them know two." and turns both figures teal (knows 2) in clip 2. Nothing else changed. Length stays 30 s.

Files to pull (from this chat's file site: https://hexa-2-short-files-xrtfsl.freebuff.site). Each URL was checked on 2026-12-28: HTTP 200, size and sha256 equal the local build file.

| Pull this URL | Save in the main library as | Bytes | sha256 |
|---|---|---|---|
| https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-002-v2.mp4 | `videos/short-002-v2.mp4` (new cut) | 5,353,068 | 5639e986cd74605551304354071fde9f1113ed1a910f195bfc1248c46bc9cffa |
| https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-002-v2.webp | `thumbs/short-002-v2.webp` (new poster) | 43,148 | 3486f179ea75e194fa01a8cce07810e9428d5993ad26355e80df586316fa6a35 |

Old cut: files stay where they are on the main library and are kept. Copies for a byte check only (do not overwrite unless a check fails):

| URL | Same bytes as | Bytes | sha256 |
|---|---|---|---|
| https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-002.mp4 | `videos/short-002.mp4` (old cut) | 5,265,196 | 2951f8b2ff6e1d2593e5e4e07a034ab42648a393a2c2adfb5903d3ed78db3465 |
| https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-002.webp | `thumbs/short-002.webp` (old poster) | 30,710 | 31b4aeefb81b358f8964309439db9534c4877b660b1c936dc1a33fe3c25b9740 |

In the library `index.html`:
1. Replace the Short 2 card in `DATA_SHORTS` (same position, same number, one entry only, no "v2" label in the list) with:
`["2", "The Lamp and the Bed", "30 s", "Una", "videos/short-002-v2.mp4", "thumbs/short-002-v2.webp"],`
2. Add the old cut at the front of `DATA_OLD` (Old versions tab):
`["Short 2 — The Lamp and the Bed, first cut", "30 s", "Una", "videos/short-002.mp4", "thumbs/short-002.webp"],`
3. Heading count: the live page lists 35 cards but says "All 34 shorts, newest first." Change it to "All 35 shorts, newest first." (add 1 for any card added after that).
No other file changes. Do not rename or delete `videos/short-002.mp4`, `thumbs/short-002.webp` or any existing file. The notes store and `/api/notes` stay untouched. When Tua's deploy is live, comment #14 can be marked done.
