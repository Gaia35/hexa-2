# Short 32 on the main library — new cut (patch for Tua's chat)

Gaia's note (comment #27): "The style is nice, but the script is very vague to follow." The new cut keeps the look (Zack D. Films style: dark bare room, long table, dusty worker, photo-still shots, fast cuts, lowercase outlined captions) and remakes the script: one idea per line, one clear picture per line, in a clean order. 22 lines, 39.91 s. Same voices, same photos.

Files to pull (from this chat's file site: https://hexa-2-short-files-xrtfsl.freebuff.site). Each URL was checked on 2026-12-28: HTTP 200, size and sha256 equal the local build file.

| Pull this URL | Save in the main library as | Bytes | sha256 |
|---|---|---|---|
| https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-032-v2.mp4 | `videos/short-032-v2.mp4` (new cut) | 24,568,018 | cde85ad8585e1d2e41a4d815fe7878d049c4a6441f72933d8625eb49ab2c80bf |
| https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-032-v2.webp | `thumbs/short-032-v2.webp` (new poster) | 165,716 | 0a4952be6e4a8da3093517baef8ef23bb671f8f47c05cb6fec9dbbd309013804 |

Old cut: files stay where they are on the main library and are kept. Copies for a byte check only (do not overwrite unless a check fails):

| URL | Same bytes as | Bytes | sha256 |
|---|---|---|---|
| https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-032.mp4 | `videos/short-032.mp4` (old cut) | 17,423,077 | 2169cf10ed99a3c35544f3192de76f0e89c302fa5cbf28d5b244108007390bca |
| https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-032.webp | `thumbs/short-032.webp` (old poster) | 89,670 | 35969deafd7b4771788e7f0577082ffa2080143ad9774243efa8781f2dc6986e |

In the library `index.html`:
1. Replace the Short 32 card in `DATA_SHORTS` (same position, same number, one entry only, no "v2" label in the list) with:
`["32", "Two Is a Hexagon 🍯", "40 s", "Una", "videos/short-032-v2.mp4", "thumbs/short-032-v2.webp"],`
2. Add the old cut at the front of `DATA_OLD` (Old versions tab):
`["Short 32 — Two Is a Hexagon 🍯, first cut", "44 s", "Una", "videos/short-032.mp4", "thumbs/short-032.webp"],`
3. Heading count: the count always equals the number of cards in `DATA_SHORTS`. A v2 cut and an Old versions line do not change the count.
No other file changes. Do not rename or delete `videos/short-032.mp4`, `thumbs/short-032.webp` or any existing file. The notes store and `/api/notes` stay untouched. When Tua's deploy is live, comment #27 can be marked done.
