# Graph Report - hexa-2  (2026-12-27)

## Corpus Check
- 59 files · ~88,034 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: (none) 1)

## Summary
- 548 nodes · 752 edges · 46 communities (44 shown, 2 thin omitted)
- Extraction: 89% EXTRACTED · 11% INFERRED · 0% AMBIGUOUS · INFERRED: 84 edges (avg confidence: 0.82)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d110c701`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- concept.md
- Stops at 1: the self only
- clipping-check.mjs
- notes/README.md
- AGENTS.md
- Short 31: The Fast Yes
- build_voice3.py
- look-and-camera.md
- Short 29: The Check That Was Skipped
- The shape of 2: channel concept
- short-028.md
- Short 27: The Third Number
- Short 22 — "The Honeycomb Question" — new cut (v4: the dad in the words, bubbles on their speakers)
- Short 23 — Before It's All Circles
- Short 24 — One Board Short
- Short 26 — Two Things at Once
- Short 32 — "Two Is a Hexagon 🍯" (Zack D. Films style)
- env.sh
- What I understand
- People who know 2
- scripts.md
- buffy-commands.md
- Short 28 — "Every Number Has a Shape 🔢" — Zack D. Films remake (v2)
- SETUP — make a fresh chat folder work like mine
- graph-map-sync.yml
- Short 22 — "Why Every Honeycomb Is a Hexagon 🐝" — Zack D. Films restyle (v5)
- Short 34 — The Empty Slot
- Short 16 — "Why hexa 2? 🐝" (Zack D. Films style)
- Short 33 — Which Shape Goes With Two? (remake)
- README.md
- Gaia's library notes on five shorts
- zfight-check.mjs
- Scripts: how they are written and shared
- What I understand
- frames.mjs
- Short 35 — The Square Answer
- Graph map (Graphify)
- Wave harmonics: the wave picture and the dot rule
- Library viewer notes (shared)
- Una's look: style reference
- WORKFLOW — what I do, in order
- Build turn (voice, scene, checks, render, library)
- Short 25: Why Six?
- agents/una — Una's working self (copy kit for Tua)
- The dilemma the address story shows
- The talk is the subject

## God Nodes (most connected - your core abstractions)
1. `Stops at 1: the self only` - 22 edges
2. `Knows 2` - 21 edges
3. `2 = the hexagon` - 20 edges
4. `Build turn (voice, scene, checks, render, library)` - 9 edges
5. `main()` - 7 edges
6. `The logic read` - 7 edges
7. `index.html (short-template scene)` - 7 edges
8. `The Check That Was Skipped (Short 29)` - 6 edges
9. `Badges: STOPS AT ONE / SELF and KNOWS 2` - 6 edges
10. `speech_segments()` - 5 edges

## Surprising Connections (you probably didn't know these)
- `Closed ring: comes back to his own feet` --conceptually_related_to--> `Stops at 1: the self only`  [INFERRED]
  scripts/short-030.md → rules/stops-at-1.md
- `Hairpin: out to the second ball and back` --conceptually_related_to--> `Knows 2`  [INFERRED]
  scripts/short-030.md → notes/understanding-una.md
- `19-cell hexagon tiling and packed balls` --conceptually_related_to--> `2 = the hexagon`  [INFERRED]
  agents/una/short-template/scene/index.html → notes/the-talk-is-the-subject.md
- `Number, Shape (Short 28)` --conceptually_related_to--> `2 = the hexagon`  [INFERRED]
  scripts/short-028.md → notes/the-talk-is-the-subject.md
- `2D means flat only` --conceptually_related_to--> `2 = the hexagon`  [INFERRED]
  scripts/short-028.md → notes/the-talk-is-the-subject.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **From talk to short: the logic read and fresh read** — rules_concept_video_from_talk, rules_scripts_talk_is_story, rules_scripts_logic_read, rules_scripts_fresh_read, rules_scripts_one_yes [EXTRACTED 1.00]
- **Una's working self kit** — agents_una_agents, agents_una_readme, agents_una_setup, agents_una_workflow, agents_una_skills_ponytail_skill, agents_una_short_template_scene_index [EXTRACTED 1.00]
- **The wave harmonics picture and shares** — rules_concept_wave, rules_concept_tress, rules_concept_distress, rules_wave_harmonics_dot_rule, rules_wave_harmonics_colour_code, style_wave_harmonics_svg [EXTRACTED 1.00]
- **The talk is the subject: the same story changes with how they talk** — scripts_short_022_the_honeycomb_question, scripts_short_026_two_things_at_once, scripts_short_027_the_third_number, notes_the_talk_is_the_subject_talk_is_the_subject [INFERRED 0.75]
- **Comparison shorts: clip 1 stops at 1, clip 2 knows 2** — scripts_short_022_the_honeycomb_question, scripts_short_023_before_its_all_circles, scripts_short_024_one_board_short, scripts_short_026_two_things_at_once [INFERRED 0.85]
- **The hexagon is the shape of 2, flatness and packed balls** — scripts_short_022_the_honeycomb_question, scripts_short_023_before_its_all_circles, scripts_short_025_why_six, scripts_short_026_hexagon_route, scripts_short_027_self_other_hexagon, rules_concept_2_is_hexagon [INFERRED 0.85]
- **Shorts 28-32 carry the channel ideas (hexagon, knows 2, stops at 1)** — scripts_short_028, scripts_short_029, scripts_short_030, scripts_short_031, scripts_short_032, rules_concept_2_is_hexagon, rules_knows_2_knows_2, rules_stops_at_1_stops_at_1 [INFERRED 0.85]
- **Story seed method** — notes_story_seeds_story_seed, notes_story_scaffold_while_gate, notes_story_dilemma_action_before_clarity [INFERRED 0.85]
- **The talk shorts: one shared picture, one check question** — scripts_short_029_the_check_that_was_skipped, scripts_short_030_the_return_path, scripts_short_031_the_fast_yes, scripts_short_032_two_is_a_hexagon [INFERRED 0.85]
- **The two kinds of people: knows 2 and stops at 1** — rules_knows_2, rules_stops_at_1, rules_knows_2_knows_2_view, rules_stops_at_1_stops_at_1, rules_concept_self_and_other [INFERRED 0.85]
- **Knows 2 and stops at 1 seen across notes and shorts** — rules_knows_2_knows_2, rules_stops_at_1_stops_at_1, notes_understanding_tua_two_views, notes_understanding_una_geometry_and_behavior, notes_agent_shock_the_shock [INFERRED 0.85]

## Communities (46 total, 2 thin omitted)

### Community 0 - "concept.md"
Cohesion: 0.13
Nodes (14): Distress (the remaining 25%), Harmonic laws of the universe, 2 is the hexagon, The series: a set of rules, The shape of 2, 3 goes with the triangle, Tress (75% calm and good), The wave: 50% neutral, 25% positive, 25% negative (+6 more)

### Community 1 - "Stops at 1: the self only"
Cohesion: 0.06
Nodes (41): Bubble pictures and badges, Talking versus doing, Action before clarity, Wave of not success, A check is a return path, The two views in a scene, 2 = the hexagon, Badges: STOPS AT ONE / SELF and KNOWS 2 (+33 more)

### Community 2 - "clipping-check.mjs"
Cohesion: 0.11
Nodes (15): ENGINE, FA, FB, FIG, fixed, HERE, lineTimes, names (+7 more)

### Community 3 - "notes/README.md"
Cohesion: 0.09
Nodes (22): The shock at a belligerent stops-at-1 character, The shock: how to see a belligerent or combative stops-at-1 character, How to listen to Gaia (note for Buffy), The echo, The echo (Buffy only), The repeat, Video ideas kept from this night, Header rule for every note (+14 more)

### Community 4 - "AGENTS.md"
Cohesion: 0.17
Nodes (10): Before you write, Channel rule: no character names, Channel rule: no character names, Ponytail: lazy senior dev mode, Ponytail, lazy senior dev mode, The smallest complete change, Before you write, Levels (+2 more)

### Community 5 - "Short 31: The Fast Yes"
Cohesion: 0.18
Nodes (11): Beats, Line list, Notes, Opening and the picture (wide; Zoom 1), Picture line, Reads (logic read and fresh read), Real line times (from the voice files), Short 31: The Fast Yes (+3 more)

### Community 6 - "build_voice3.py"
Cohesion: 0.16
Nodes (8): compress_pauses(), main(), speech_segments(), trim_silence(), wav_dur(), db(), load(), rms()

### Community 7 - "look-and-camera.md"
Cohesion: 0.14
Nodes (14): Atom zoom (Gaia, 2026-12-23 18:58), Camera rule: 3 zoom ins for a 45 second video, Camera rule (Gaia, updated 2026-12-23 18:14), Checks before final render, Checks before any final render, Comparison shorts, Format, hexa 2 look, camera and rules (+6 more)

### Community 8 - "Short 29: The Check That Was Skipped"
Cohesion: 0.18
Nodes (11): Beats, Fresh read (context-free read, 2026-12-25), Line list, Notes, Opening and the picture sent (wide; Zoom 1), Picture line, Real line times (from the voice files), Short 29: The Check That Was Skipped (+3 more)

### Community 9 - "The shape of 2: channel concept"
Cohesion: 0.11
Nodes (18): In one line, Self and other, The goal, The method we used, The missing shape: 2 and the hexagon, The series, The shape of 2: channel concept, The wave (+10 more)

### Community 10 - "short-028.md"
Cohesion: 0.06
Nodes (31): Beats, Beats, lines 1 to 17, Claims about the shape of 2, Fresh read (Unslop, context-free reader, 2026-12-25), Hexagon tiles and atoms stack in hexagons, Line list, Notes, Number, Shape (Short 28) (+23 more)

### Community 11 - "Short 27: The Third Number"
Cohesion: 0.17
Nodes (12): Beats, Fresh read (Unslop, context-free reader, 2026-12-25), Line list, Notes, Picture line, Short 27: The Third Number, The fact under it (wide; Zoom 3, holds to the end), The morning, and the two lists (wide; Zoom 1) (+4 more)

### Community 12 - "Short 22 — "The Honeycomb Question" — new cut (v4: the dad in the words, bubbles on their speakers)"
Cohesion: 0.18
Nodes (11): Beats, Build record (2026-12-25, new cut v4), Clip 1 — Figure A (the dad) stops at 1 (badge "STOPS AT ONE / SELF"), Clip 2 — both know 2 (badge "KNOWS 2"), Fresh read (context-free reader), Line list, Logic read (Buffy, "does this even make sense?" at every beat), Notes (+3 more)

### Community 13 - "Short 23 — Before It's All Circles"
Cohesion: 0.20
Nodes (10): Beats, Clip 1 — Figure A stops at 1 (badge "STOPS AT ONE / SELF"), Clip 2 — both know 2 (badge "KNOWS 2"), Fresh read (Unslop, context-free reader, 2026-12-25), Line list, Notes, Opening (wide, before Line 1), Picture line (+2 more)

### Community 14 - "Short 24 — One Board Short"
Cohesion: 0.20
Nodes (10): Beats, Clip 1 — Figure A stops at 1 (badge "STOPS AT ONE / SELF"), Clip 2 — Figure B knows 2 (badge "KNOWS 2"; Figure A still stops at 1), Fresh read (Unslop, context-free reader, 2026-12-25), Line list, Notes, Opening (wide, before Line 1), Picture line (+2 more)

### Community 15 - "Short 26 — Two Things at Once"
Cohesion: 0.20
Nodes (10): Beats, Clip 1 — Figure B stops at 1 (badge "STOPS AT ONE / SELF"), Clip 2 — both know 2 (badge "KNOWS 2"), Fresh read (Unslop, context-free reader, 2026-12-25), Line list, Notes, Opening (wide, before Line 1), Picture line (+2 more)

### Community 16 - "Short 32 — "Two Is a Hexagon 🍯" (Zack D. Films style)"
Cohesion: 0.22
Nodes (9): Beats (23 shots; times are the real voice times in the final MP4), Build record (2026-12-27), Fresh read (context-free reader), Line list, Logic read (Buffy, "does this even make sense?" at every beat), Notes, Picture line, Real line times (from the voice files) (+1 more)

### Community 17 - "env.sh"
Cohesion: 0.33
Nodes (5): CHROME_PATH, EXPLAINER_PYTHON, LD_LIBRARY_PATH, PATH, env.sh script

### Community 18 - "What I understand"
Cohesion: 0.33
Nodes (6): 1. What hexa 2 is doing, and why, 2. The two views, and what each one does to a scene, 3. The shorts, 4. What the rules are for, 5. Where my recent videos read clumsy, What I understand

### Community 19 - "People who know 2"
Cohesion: 0.40
Nodes (5): How they see things (Gaia, 2026-12-24 16:01), How they speak and act, People who know 2, What 2 means to them, Why they come across as calm

### Community 20 - "scripts.md"
Cohesion: 0.13
Nodes (17): Small chunks, paraphrase, wait for yes, Checking questions in either direction, In the name of thought, body and light, A real yes returns both to neutral, Small chunks, one idea at a time, The fresh read, The logic read, One yes per short (+9 more)

### Community 22 - "Short 28 — "Every Number Has a Shape 🔢" — Zack D. Films remake (v2)"
Cohesion: 0.12
Nodes (16): Beats, Build record (2026-12-27, v2 remake), Fresh read (context-free reader), Length, Line list, Logic read (Buffy, "does this even make sense?" at every beat), Notes, Opening — number, then shape (three pairs) (+8 more)

### Community 23 - "SETUP — make a fresh chat folder work like mine"
Cohesion: 0.29
Nodes (7): 1. Where each file goes, 2. Tools and versions, 3. Exact setup commands, 4. Copy my instruction files into the chat folder, 5. Scene fonts (Inter), 6. Per short, SETUP — make a fresh chat folder work like mine

### Community 24 - "graph-map-sync.yml"
Cohesion: 0.15
Nodes (12): jobs, sync, name, on, workflow_dispatch, permissions, contents, name (+4 more)

### Community 25 - "Short 22 — "Why Every Honeycomb Is a Hexagon 🐝" — Zack D. Films restyle (v5)"
Cohesion: 0.17
Nodes (11): Beats, Build record (2026-12-27, v5 restyle), Clip 1 — the dad stops at 1 (the child's question is a delay), Clip 2 — both know 2, Fresh read (context-free reader), Line list, Logic read (Buffy, "does this even make sense?" at every beat), Notes (+3 more)

### Community 26 - "Short 34 — The Empty Slot"
Cohesion: 0.25
Nodes (7): Beats, Fresh read (context-free reader), Line list, Logic read (knows 2 / stops at 1), before build, Notes, Picture line, Short 34 — The Empty Slot

### Community 27 - "Short 16 — "Why hexa 2? 🐝" (Zack D. Films style)"
Cohesion: 0.20
Nodes (9): Beats (14 shots, 13 cuts; times are the real voice times in the final MP4), Build record (2026-12-27), Fresh read, Line list, Logic read (Buffy, "does this even make sense?" at every beat), Notes, Picture line, Real line times (from the voice files) (+1 more)

### Community 28 - "Short 33 — Which Shape Goes With Two? (remake)"
Cohesion: 0.25
Nodes (7): Beats, Fresh read (context-free reader), Line list, Logic read (knows 2 / stops at 1), before build, Notes, Picture line, Short 33 — Which Shape Goes With Two? (remake)

### Community 29 - "README.md"
Cohesion: 0.19
Nodes (8): Short build template, Una's working self (copy kit for Tua), Script turn, Folders, hexa 2 home base, How agents use it, Where the videos come from (Gaia, 2026-12-25 16:09), Who adds what

### Community 30 - "Gaia's library notes on five shorts"
Cohesion: 0.29
Nodes (6): Gaia's library notes on five shorts, Short 14 — "The Bend" (like, no words), Short 17 — "One Late Merge" (dislike, no words), Short 18 — "Where Can You Get?" (dislike), Short 5 — "Tress and Distress" (like), Short 8 — "The Shape of 2, Fixed" (like)

### Community 31 - "zfight-check.mjs"
Cohesion: 0.15
Nodes (10): ENGINE, HERE, html, outDir, PY, report, resolved, ROOT (+2 more)

### Community 32 - "Scripts: how they are written and shared"
Cohesion: 0.33
Nodes (6): Before the script goes to the build, One yes per short (Gaia, 2026-12-25 10:13), Scripts: how they are written and shared, The fixed shape of a script, The logic read (knows 2) before the build (Gaia, 2026-12-25 16:00), Where a script lives

### Community 33 - "What I understand"
Cohesion: 0.33
Nodes (6): 1. What hexa 2 is doing, and why, 2. The two views, and what each one does to a scene, 3. The shorts, 4. What the rules are for, 5. Where my recent videos read clumsy to me, and what I would change, What I understand

### Community 34 - "frames.mjs"
Cohesion: 0.18
Nodes (7): ENGINE, HERE, outDir, pageErrors, resolved, target, times

### Community 35 - "Short 35 — The Square Answer"
Cohesion: 0.25
Nodes (7): Beats, Fresh read (context-free reader), Line list, Logic read (knows 2 / stops at 1), before build, Notes, Picture line, Short 35 — The Square Answer

### Community 36 - "Graph map (Graphify)"
Cohesion: 0.50
Nodes (3): Graph map (Graphify), Query it, Rebuild it

### Community 37 - "Wave harmonics: the wave picture and the dot rule"
Cohesion: 0.50
Nodes (4): How to use it, The dot rule, The picture, Wave harmonics: the wave picture and the dot rule

### Community 39 - "Una's look: style reference"
Cohesion: 0.29
Nodes (7): Short 10, The Vacation, Short 1, Same Room, Same Box, Short 2, The Lamp and the Bed, Short 3, The Wave, Short 6, Turn Left at the Big Tree, Short 8, The Shape of 2, Fixed, Una's look: style reference

### Community 40 - "WORKFLOW — what I do, in order"
Cohesion: 0.40
Nodes (5): meant(), A. Script turn, B. Build turn (after Gaia says yes), C. Habits (every turn), WORKFLOW — what I do, in order

### Community 41 - "Build turn (voice, scene, checks, render, library)"
Cohesion: 0.40
Nodes (6): Setup steps for a fresh chat folder, index.html (short-template scene), 19-cell hexagon tiling and packed balls, Scene scaffold and check hooks, Camera: steady wide and three zoom ins, Build turn (voice, scene, checks, render, library)

### Community 42 - "Short 25: Why Six?"
Cohesion: 0.40
Nodes (5): Beats, Lines, Picture line, Short 25: Why Six?, Timing (planned, set from the real voice at build)

### Community 43 - "agents/una — Una's working self (copy kit for Tua)"
Cohesion: 0.50
Nodes (4): agents/una — Una's working self (copy kit for Tua), One line on what would be wrong to copy, What is here, What is not here, and why

### Community 44 - "The dilemma the address story shows"
Cohesion: 0.50
Nodes (4): The dilemma the address story shows, The knows-2 side, The two friends leaving the house, Why it does not add up

### Community 45 - "The talk is the subject"
Cohesion: 0.50
Nodes (4): The miss to avoid, The rule, The talk is the subject, What we said on 2026-12-25 that is ready to draw

## Knowledge Gaps
- **22 isolated node(s):** `CHROME_PATH`, `EXPLAINER_PYTHON`, `LD_LIBRARY_PATH`, `PATH`, `The series: a set of rules` (+17 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 312 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Build turn (voice, scene, checks, render, library)` connect `Build turn (voice, scene, checks, render, library)` to `clipping-check.mjs`, `build_voice3.py`, `README.md`, `zfight-check.mjs`, `frames.mjs`?**
  _High betweenness centrality (0.176) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `Stops at 1: the self only` (e.g. with `The shock at a belligerent stops-at-1 character` and `Action before clarity`) actually correct?**
  _`Stops at 1: the self only` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `CHROME_PATH`, `EXPLAINER_PYTHON`, `LD_LIBRARY_PATH` to the rest of the system?**
  _22 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `concept.md` be split into smaller, more focused modules?**
  _Cohesion score 0.13450292397660818 - nodes in this community are weakly interconnected._
- **Why does `2 = the hexagon` connect `Stops at 1: the self only` to `notes/README.md`, `short-028.md`, `README.md`, `Build turn (voice, scene, checks, render, library)`?**
  _High betweenness centrality (0.104) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `Knows 2` (e.g. with `Action before clarity` and `Story seed`) actually correct?**
  _`Knows 2` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `Stops at 1: the self only` be split into smaller, more focused modules?**
  _Cohesion score 0.06246799795186892 - nodes in this community are weakly interconnected._