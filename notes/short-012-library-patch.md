# Short 12 on the main library — new cut (patch for Tua's chat)

Gaia's note (comment #26), two parts: "The parent should answer hexagon right away." and "And the demonstration should be in screen and not on the table." The new cut: in clip 2 the parent answers "Two goes with the hexagon." at once, as the first reply to the child's question. The demonstration is no longer on the table: a wall screen turns on in clip 2 and shows the gold hexagon "2", the flat hexagon with "2D · flat", then the honeycomb base with the blue 3D cube and the blue atoms. Clip 1 is the same as before. Length stays 45 s.

Files to pull (from this chat's file site: https://hexa-2-short-files-xrtfsl.freebuff.site). Each URL was checked on 2026-12-28: HTTP 200, size and sha256 equal the local build file.

| Pull this URL | Save in the main library as | Bytes | sha256 |
|---|---|---|---|
| https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-012-v2.mp4 | `videos/short-012-v2.mp4` (new cut) | 4,353,619 | 88464ce58411e0d94b93a9dccebaf33bba902855ad3aab13b7d33c66486977da |
| https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-012-v2.webp | `thumbs/short-012-v2.webp` (new poster) | 36,078 | 3ae8d9f063ce9da09f79c7c56c1028d0d25d79d1abafde806b59463513cf778f |

Old cut: files stay where they are on the main library and are kept. Copies for a byte check only (do not overwrite unless a check fails):

| URL | Same bytes as | Bytes | sha256 |
|---|---|---|---|
| https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-012.mp4 | `videos/short-012.mp4` (old cut) | 4,333,765 | 12d36e8a648d1d3f16708adb2fadc5a17bab2c0498c7ca21f8be5f11d95c44c4 |
| https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-012.webp | `thumbs/short-012.webp` (old poster) | 34,114 | 56d7b8bafecab8b15345f68fb72b7a8ac51b9cea96ca4c27c504c6e03b5c5b |

In the library `index.html`:
1. Replace the Short 12 card in `DATA_SHORTS` (same position, same number, one entry only, no "v2" label in the list) with:
`["12", "The Parents", "45 s", "Una", "videos/short-012-v2.mp4", "thumbs/short-012-v2.webp"],`
2. Add the old cut at the front of `DATA_OLD` (Old versions tab):
`["Short 12 — The Parents, first cut", "45 s", "Una", "videos/short-012.mp4", "thumbs/short-012.webp"],`
3. Heading count: the count always equals the number of cards in `DATA_SHORTS`. A v2 cut and an Old versions line do not change the count.
No other file changes. Do not rename or delete `videos/short-012.mp4`, `thumbs/short-012.webp` or any existing file. The notes store and `/api/notes` stay untouched. When Tua's deploy is live, comment #26 can be marked done.
