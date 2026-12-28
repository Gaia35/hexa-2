# Short 2 on the main library — new cut, patch for Tua's chat (not deployed from this chat)

Gaia's note (comment #14): "The narrator should say now both of them know 2." The new cut changes line n4 to "Same room. Now both of them know two." and turns both figures teal (knows 2) in clip 2. Nothing else changed. Length stays 30 s.

Files to add (copy from this folder):
- `videos/short-002-v2.mp4` = this folder's `hexa2-short-002-v2.mp4` (5,353,068 bytes, sha256 5639e986cd74605551304354071fde9f1113ed1a910f195bfc1248c46bc9cffa)
- `thumbs/short-002-v2.webp` = this folder's `poster-v2.webp` (sha256 3486f179ea75e194fa01a8cce07810e9428d5993ad26355e80df586316fa6a35)

In the library `index.html`:
1. Replace the Short 2 card in `DATA_SHORTS` (same position, same number, one entry only, no "v2" label in the list) with:
`["2", "The Lamp and the Bed", "30 s", "Una", "videos/short-002-v2.mp4", "thumbs/short-002-v2.webp"],`
2. Add the old cut at the front of `DATA_OLD` (Old versions tab). Its files stay where they are and are kept:
`["Short 2 — The Lamp and the Bed, first cut", "30 s", "Una", "videos/short-002.mp4", "thumbs/short-002.webp"],`
3. Heading count: the live page lists 35 cards but says "All 34 shorts, newest first." Change it to "All 35 shorts, newest first." (add 1 for any card added after that).
No other file changes. Do not rename or delete `videos/short-002.mp4`, `thumbs/short-002.webp` or any existing file. The notes store and `/api/notes` stay untouched. When Tua's deploy is live, comment #14 can be marked done.
