# Short 6 on the main library — new cut (patch for Tua's chat)

Gaia's notes (comments #18 and #19): "The scaling is cartoonish/ child's drawing like." and "The story is ok, but the presentation is a bit cluttered." The new cut keeps the story and all 19 lines word for word (same voice files). It rebuilds the 3D scene at real-world scale (1 unit = 1 metre: car 4.3 m long, figures adult size seated in an open car, big tree 10.5 m tall beside a 5.6 m-eave red barn, small tree 5.4 m tall, blue house with a 1.1 m picket fence) and clears the clutter (one steady wide shot plus 2 zoom ins only, no per-line cuts or portraits, no lurch, one bubble at a time with bigger cleaner pictures, no object in front of the car). Length stays 45.00 s.

Files to pull (from this chat's file site: https://hexa-2-short-files-xrtfsl.freebuff.site). Each URL was checked on 2026-12-28: HTTP 200, size and sha256 equal the local build file.

| Pull this URL | Save in the main library as | Bytes | sha256 |
|---|---|---|---|
| https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-006-v2.mp4 | `videos/short-006-v2.mp4` (new cut) | 6,263,999 | 1bf00a2e60f3874ce26d446857198b0e9a91259d0cdde2aaaed55efc75b85918 |
| https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-006-v2.webp | `thumbs/short-006-v2.webp` (new poster) | 50,526 | c8d6cedc074d4e5c8d37c6448e3f751ee766d469a30dc16e5bc7e38cd165723b |

Old cut: files stay where they are on the main library and are kept. Copies for a byte check only (do not overwrite unless a check fails):

| URL | Same bytes as | Bytes | sha256 |
|---|---|---|---|
| https://hexa-2-short-files-xrtfsl.freebuff.site/videos/short-006.mp4 | `videos/short-006.mp4` (old cut) | 7,770,123 | b254c9a5b3c586c4a1bbb8e4ff704d9c79477fe66263dcdc2206dfd3d5300ac3 |
| https://hexa-2-short-files-xrtfsl.freebuff.site/thumbs/short-006.webp | `thumbs/short-006.webp` (old poster) | 30,132 | 5a0cacc1e36d2815fbda24c723b535b6d62c8aad073b15228231190bed0ab1fd |

In the library `index.html`:
1. Replace the Short 6 card in `DATA_SHORTS` (same position, same number, one entry only, no "v2" label in the list) with:
`["6", "Turn Left at the Big Tree", "45 s", "Una", "videos/short-006-v2.mp4", "thumbs/short-006-v2.webp"],`
2. Add the old cut at the front of `DATA_OLD` (Old versions tab):
`["Short 6 — Turn Left at the Big Tree, first cut", "45 s", "Una", "videos/short-006.mp4", "thumbs/short-006.webp"],`
3. Heading count: the count equals the number of cards in `DATA_SHORTS`; a v2 cut and an Old versions line do not change the count.
No other file changes. Do not rename or delete `videos/short-006.mp4`, `thumbs/short-006.webp` or any existing file. The notes store and `/api/notes` stay untouched. When Tua's deploy is live, comments #18 and #19 can be marked done.
