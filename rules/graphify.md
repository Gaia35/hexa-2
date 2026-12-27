# Graph map (Graphify)

Read if: before any task — a script, a note, a rule change, a build, or a question about an idea.
Skip if: never; every task starts at the map. If you could not run it, say so in the report.

The map is a set of points (notes, rules, scripts, files, ideas) and the lines between them.

**Rule (Gaia, 2026-12-27): the map is the first step of thinking for every task.** Think in the map: connections become obvious and fast. Before you think or write anything — a script, a note, a rule change, a build or a question about an idea — query the map with `graphify query "..."`, `graphify explain "..."` or `graphify path "A" "B" --undirected`. Use the links it shows to find the related notes, rules and shorts (`src=` gives the file), and open those files before you think or write.

**Report it:** in every report, name the nodes and links the map gave you. Shape: `node "Knows 2" (notes/understanding-una.md) → "2 = the hexagon" → "Number, Shape (Short 28)" (scripts/short-028.md)`.

**Upkeep:** after any repo change (script, note, rule, build, code), run `graphify update .`. It reads only the files that changed through its cache, so only the parts that need rebuilding are rebuilt. Never rebuild the whole map for a small change. Rebuild the whole map only when the map is stale or broken, and say in your report why it was needed. In your report, say what changed in the map and if anything in it is missing or stale.

The map is a finding aid, not proof. Open the source file it cites.

- `graphify-out/` holds the map: `graph.html` (open in a browser), `graph.json` (what queries read), `GRAPH_REPORT.md` (hubs, communities, suggested questions) and `manifest.json`. Do not commit `cache/`.
- Phone view: https://hexa-2-short-library-6xcc8r.freebuff.site/graph.html
- Built 2026-12-27 without an API key: code by Graphify's local parser, docs read by helper agents, community names set by hand.
- The phone Menu button in `graph.html` is a small edit made after export. Run the sync workflow (or ask the agent) to put the phone version back in the repo.

## Query it

From the repo root, with `graphify` installed (`uv tool install graphifyy`, Python 3.11.5+):

- `graphify query "gravel"` — nodes and edges near a topic
- `graphify explain "Knows 2"` — one node and its neighbors
- `graphify path "gravel" "Stops at 1" --undirected` — shortest path between two ideas
- `graphify def NAME` and `graphify callers NAME` — code lookups

## Rebuild it

- After any repo change: `graphify update .` (local, no key). It reads only changed files through its cache, so only the parts that need rebuilding are rebuilt. It keeps the doc nodes but not new doc text. Check `git diff graphify-out/` and say what is missing or stale.
- Full rebuild: only when the map is stale or broken, and say why it was needed. Docs need a model: set `GEMINI_API_KEY` and run `graphify extract .`, or ask the agent to redo the doc pass as on 2026-12-27. Then name the communities if needed, run `graphify export html`, and re-add the phone Menu button.
