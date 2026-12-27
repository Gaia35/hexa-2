# Graph map (Graphify)

Read if: you need to find where an idea, rule or short lives, or how two things in this repo connect.
Skip if: you already know the file you need.

The map is a set of points (notes, rules, scripts, files, ideas) and the lines between them.

**Rule:** before writing any script, note or rule change, query the map first (`graphify query`, `path` or `explain`) to find the existing notes, rules and shorts on the topic. Rebuild with `graphify update .` after repo changes. A fresh `graphify export html` loses the phone styling, so add the phone Menu button back.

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

The map is a finding aid, not proof. Open the source file it cites.

## Rebuild it

- Code changes: `graphify update .` (local, no key). It keeps the doc nodes but not new doc text.
- Doc changes: docs need a model. Set `GEMINI_API_KEY` and run `graphify extract .`, or ask the agent to redo the doc pass as on 2026-12-27.
- Then name the communities if needed, run `graphify export html`, and re-add the phone Menu button.
