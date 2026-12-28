# Short 7 on the main library — remake, new cut (patch for Tua's chat)

Gaia's note (comment #20): "this one should be remade". The new cut remakes Short 7 with his new dialogue. Clip 1 (STOPS AT ONE / SELF) is the same as the old cut. Clip 2 (KNOWS 2): the two-triangle trick is gone; a gold hexagon already sits on the table from the start of clip 2, and the two figures talk about the angles that stop curvature, thickness and the 2-D definition, and the logic checks out. Length stays 45 s. Current look and current voice.

Files to pull (from this chat's file site: https://hexa-2-short-files-xrtfsl.freebuff.site). Each URL was checked on 2026-12-28: HTTP 200, size and sha256 equal the local build file.

| Pull this URL | Save in the main library as | Bytes | sha256 |
|---|---|---|---|
| https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-007-v2.mp4 | `videos/short-007-v2.mp4` (new cut) | 5,556,613 | 0066750a8b07bed7ea4f94e00a87910bd892a89cc9abe27fb8bc567582657d2e |
| https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-007-v2.webp | `thumbs/short-007-v2.webp` (new poster) | 57,850 | b9d184838211a5375612757781ce33c89dfab32e71e7b184b80184d76dfc2615 |

Old cut: files stay where they are on the main library and are kept. Copies for a byte check only (do not overwrite unless a check fails):

| URL | Same bytes as | Bytes | sha256 |
|---|---|---|---|
| https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-007.mp4 | `videos/short-007.mp4` (old cut) | 5,761,145 | ce9a6d19277bfa6675a4f2d1a5e6fb9d67d52abddce7d73acc6138508690d659 |
| https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-007.webp | `thumbs/short-007.webp` (old poster) | 40,640 | b88e88b1bda319555e1028ddae6cf7782a167cf91e916951c15e7e46855b925b |

In the library `index.html`:
1. Replace the Short 7 card in `DATA_SHORTS` (same position, same number, one entry only, no "v2" label in the list) with:
`["7", "What Shape Goes With 2?", "45 s", "Una", "videos/short-007-v2.mp4", "thumbs/short-007-v2.webp"],`
2. Add the old cut at the front of `DATA_OLD` (Old versions tab):
`["Short 7 — What Shape Goes With 2?, first cut", "45 s", "Una", "videos/short-007.mp4", "thumbs/short-007.webp"],`
3. Heading count: the count always equals the number of cards in `DATA_SHORTS`. A v2 cut and an Old versions line do not change the count.
No other file changes. Do not rename or delete `videos/short-007.mp4`, `thumbs/short-007.webp` or any existing file. The notes store and `/api/notes` stay untouched. When Tua's deploy is live, comment #20 can be marked done.
