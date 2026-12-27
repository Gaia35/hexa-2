# Graph Report - hexa-2  (2026-12-27)

## Corpus Check
- 51 files · ~66,909 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 1 file(s) not represented in the graph (top: (none) 1)

## Summary
- 458 nodes · 672 edges · 22 communities (21 shown, 1 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 84 edges (avg confidence: 0.82)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Repo home base and rule index
- Knows 2 vs stops at 1
- Scene scaffold and check tools
- Design notes and listening
- Agent kit and ponytail rules
- The talk is the subject (shorts 31-32)
- Voice and audio pipeline
- Look, camera and style
- Short 29 and the fast yes
- Channel concept: shape of 2
- Short 28: Number, Shape
- Short 27: The Third Number
- Short 22: The Honeycomb Question
- Short 23: Before It's All Circles
- Short 24: One Board Short
- Short 26: Two Things at Once
- Short 30: The Return Path
- Build environment variables
- Notes: what I understand
- People who know 2
- Short 25: Why Six?
- Buffy commands

## God Nodes (most connected - your core abstractions)
1. `Stops at 1: the self only` - 22 edges
2. `Knows 2` - 21 edges
3. `2 = the hexagon` - 20 edges
4. `Build turn (voice, scene, checks, render, library)` - 9 edges
5. `main()` - 7 edges
6. `The logic read` - 7 edges
7. `index.html (short-template scene)` - 7 edges
8. `Badges: STOPS AT ONE / SELF and KNOWS 2` - 6 edges
9. `The Check That Was Skipped (Short 29)` - 6 edges
10. `speech_segments()` - 5 edges

## Surprising Connections (you probably didn't know these)
- `Wave of not success` --conceptually_related_to--> `Stops at 1: the self only`  [INFERRED]
  notes/story-dilemma.md → rules/stops-at-1.md
- `Got it, I know. (the fast yes)` --conceptually_related_to--> `Stops at 1: the self only`  [INFERRED]
  scripts/short-029.md → rules/stops-at-1.md
- `19-cell hexagon tiling and packed balls` --conceptually_related_to--> `2 = the hexagon`  [INFERRED]
  agents/una/short-template/scene/index.html → notes/the-talk-is-the-subject.md
- `Number, Shape (Short 28)` --conceptually_related_to--> `2 = the hexagon`  [INFERRED]
  scripts/short-028.md → notes/the-talk-is-the-subject.md
- `2D means flat only` --conceptually_related_to--> `2 = the hexagon`  [INFERRED]
  scripts/short-028.md → notes/the-talk-is-the-subject.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **The two kinds of people: knows 2 and stops at 1** — rules_knows_2, rules_stops_at_1, rules_knows_2_knows_2_view, rules_stops_at_1_stops_at_1, rules_concept_self_and_other [INFERRED 0.85]
- **The wave harmonics picture and shares** — rules_concept_wave, rules_concept_tress, rules_concept_distress, rules_wave_harmonics_dot_rule, rules_wave_harmonics_colour_code, style_wave_harmonics_svg [EXTRACTED 1.00]
- **From talk to short: the logic read and fresh read** — rules_concept_video_from_talk, rules_scripts_talk_is_story, rules_scripts_logic_read, rules_scripts_fresh_read, rules_scripts_one_yes [EXTRACTED 1.00]
- **Story seed method** — notes_story_seeds_story_seed, notes_story_scaffold_while_gate, notes_story_dilemma_action_before_clarity [INFERRED 0.85]
- **Knows 2 and stops at 1 seen across notes and shorts** — rules_knows_2_knows_2, rules_stops_at_1_stops_at_1, notes_understanding_tua_two_views, notes_understanding_una_geometry_and_behavior, notes_agent_shock_the_shock [INFERRED 0.85]
- **Comparison shorts: clip 1 stops at 1, clip 2 knows 2** — scripts_short_022_the_honeycomb_question, scripts_short_023_before_its_all_circles, scripts_short_024_one_board_short, scripts_short_026_two_things_at_once [INFERRED 0.85]
- **The hexagon is the shape of 2, flatness and packed balls** — scripts_short_022_the_honeycomb_question, scripts_short_023_before_its_all_circles, scripts_short_025_why_six, scripts_short_026_hexagon_route, scripts_short_027_self_other_hexagon, rules_concept_2_is_hexagon [INFERRED 0.85]
- **The talk is the subject: the same story changes with how they talk** — scripts_short_022_the_honeycomb_question, scripts_short_026_two_things_at_once, scripts_short_027_the_third_number, notes_the_talk_is_the_subject_talk_is_the_subject [INFERRED 0.75]
- **Shorts 28-32 carry the channel ideas (hexagon, knows 2, stops at 1)** — scripts_short_028, scripts_short_029, scripts_short_030, scripts_short_031, scripts_short_032, rules_concept_2_is_hexagon, rules_knows_2_knows_2, rules_stops_at_1_stops_at_1 [INFERRED 0.85]
- **Una's working self kit** — agents_una_agents, agents_una_readme, agents_una_setup, agents_una_workflow, agents_una_skills_ponytail_skill, agents_una_short_template_scene_index [EXTRACTED 1.00]
- **The talk shorts: one shared picture, one check question** — scripts_short_029_the_check_that_was_skipped, scripts_short_030_the_return_path, scripts_short_031_the_fast_yes, scripts_short_032_two_is_a_hexagon [INFERRED 0.85]

## Communities (22 total, 1 thin omitted)

### Community 0 - "Repo home base and rule index"
Cohesion: 0.05
Nodes (47): Folders, hexa 2 home base, How agents use it, Where the videos come from (Gaia, 2026-12-25 16:09), Who adds what, Distress (the remaining 25%), Harmonic laws of the universe, 2 is the hexagon (+39 more)

### Community 1 - "Knows 2 vs stops at 1"
Cohesion: 0.06
Nodes (36): Talking versus doing, The two views in a scene, 1. What hexa 2 is doing, and why, 2. The two views, and what each one does to a scene, 3. The shorts, 4. What the rules are for, 5. Where my recent videos read clumsy to me, and what I would change, What I understand (+28 more)

### Community 2 - "Scene scaffold and check tools"
Cohesion: 0.05
Nodes (37): ENGINE, FA, FB, FIG, fixed, HERE, lineTimes, names (+29 more)

### Community 3 - "Design notes and listening"
Cohesion: 0.07
Nodes (28): The shock at a belligerent stops-at-1 character, The shock: how to see a belligerent or combative stops-at-1 character, How to listen to Gaia (note for Buffy), The echo, The echo (Buffy only), The repeat, Video ideas kept from this night, Header rule for every note (+20 more)

### Community 4 - "Agent kit and ponytail rules"
Cohesion: 0.06
Nodes (30): Before you write, Channel rule: no character names, Channel rule: no character names, Ponytail: lazy senior dev mode, Ponytail, lazy senior dev mode, The smallest complete change, agents/una — Una's working self (copy kit for Tua), One line on what would be wrong to copy (+22 more)

### Community 5 - "The talk is the subject (shorts 31-32)"
Cohesion: 0.06
Nodes (32): A check is a return path, The miss to avoid, The rule, The talk is the subject, What we said on 2026-12-25 that is ready to draw, Beats, Did you get it? (one question back), Honeycomb: seven flat hexagons, six sides (+24 more)

### Community 6 - "Voice and audio pipeline"
Cohesion: 0.16
Nodes (8): compress_pauses(), main(), speech_segments(), trim_silence(), wav_dur(), db(), load(), rms()

### Community 7 - "Look, camera and style"
Cohesion: 0.10
Nodes (20): Atom zoom (Gaia, 2026-12-23 18:58), Camera rule: 3 zoom ins for a 45 second video, Camera rule (Gaia, updated 2026-12-23 18:14), Checks before any final render, Comparison shorts, Format, hexa 2 look, camera and rules, Names rule (+12 more)

### Community 8 - "Short 29 and the fast yes"
Cohesion: 0.12
Nodes (18): Bubble pictures and badges, Badges: KNOWS 2 over Figure A, STOPS AT ONE / SELF over Figure B, Beats, Got it, I know. (the fast yes), Fresh read (context-free read, 2026-12-25), Green check on the agreed picture, Line list, Notes (+10 more)

### Community 9 - "Channel concept: shape of 2"
Cohesion: 0.11
Nodes (18): In one line, Self and other, The goal, The method we used, The missing shape: 2 and the hexagon, The series, The shape of 2: channel concept, The wave (+10 more)

### Community 10 - "Short 28: Number, Shape"
Cohesion: 0.13
Nodes (15): Beats, Beats, lines 1 to 17, Claims about the shape of 2, Fresh read (Unslop, context-free reader, 2026-12-25), Line list, Notes, Number, Shape (Short 28), 1 is a line, not quite a shape (+7 more)

### Community 11 - "Short 27: The Third Number"
Cohesion: 0.17
Nodes (12): Beats, Fresh read (Unslop, context-free reader, 2026-12-25), Line list, Notes, Picture line, Short 27: The Third Number, The fact under it (wide; Zoom 3, holds to the end), The morning, and the two lists (wide; Zoom 1) (+4 more)

### Community 12 - "Short 22: The Honeycomb Question"
Cohesion: 0.18
Nodes (11): Beats, Build record (2026-12-25, new cut v4), Clip 1 — Figure A (the dad) stops at 1 (badge "STOPS AT ONE / SELF"), Clip 2 — both know 2 (badge "KNOWS 2"), Fresh read (context-free reader), Line list, Logic read (Buffy, "does this even make sense?" at every beat), Notes (+3 more)

### Community 13 - "Short 23: Before It's All Circles"
Cohesion: 0.20
Nodes (10): Beats, Clip 1 — Figure A stops at 1 (badge "STOPS AT ONE / SELF"), Clip 2 — both know 2 (badge "KNOWS 2"), Fresh read (Unslop, context-free reader, 2026-12-25), Line list, Notes, Opening (wide, before Line 1), Picture line (+2 more)

### Community 14 - "Short 24: One Board Short"
Cohesion: 0.20
Nodes (10): Beats, Clip 1 — Figure A stops at 1 (badge "STOPS AT ONE / SELF"), Clip 2 — Figure B knows 2 (badge "KNOWS 2"; Figure A still stops at 1), Fresh read (Unslop, context-free reader, 2026-12-25), Line list, Notes, Opening (wide, before Line 1), Picture line (+2 more)

### Community 15 - "Short 26: Two Things at Once"
Cohesion: 0.20
Nodes (10): Beats, Clip 1 — Figure B stops at 1 (badge "STOPS AT ONE / SELF"), Clip 2 — both know 2 (badge "KNOWS 2"), Fresh read (Unslop, context-free reader, 2026-12-25), Line list, Notes, Opening (wide, before Line 1), Picture line (+2 more)

### Community 16 - "Short 30: The Return Path"
Cohesion: 0.20
Nodes (10): Beats, Fresh read (Unslop, context-free reader), Line list, Notes, Opening (wide, before Line 1), Part 1 — Figure A's closed circle (badge "STOPS AT ONE / SELF"), Part 2 — the line followed through the other point (badge "KNOWS 2"), Picture line (+2 more)

### Community 17 - "Build environment variables"
Cohesion: 0.33
Nodes (5): CHROME_PATH, EXPLAINER_PYTHON, LD_LIBRARY_PATH, PATH, env.sh script

### Community 18 - "Notes: what I understand"
Cohesion: 0.33
Nodes (6): 1. What hexa 2 is doing, and why, 2. The two views, and what each one does to a scene, 3. The shorts, 4. What the rules are for, 5. Where my recent videos read clumsy, What I understand

### Community 19 - "People who know 2"
Cohesion: 0.40
Nodes (5): How they see things (Gaia, 2026-12-24 16:01), How they speak and act, People who know 2, What 2 means to them, Why they come across as calm

### Community 20 - "Short 25: Why Six?"
Cohesion: 0.40
Nodes (5): Beats, Lines, Picture line, Short 25: Why Six?, Timing (planned, set from the real voice at build)

## Knowledge Gaps
- **22 isolated node(s):** `LD_LIBRARY_PATH`, `CHROME_PATH`, `EXPLAINER_PYTHON`, `PATH`, `The shape of 2` (+17 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 240 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Build turn (voice, scene, checks, render, library)` connect `Scene scaffold and check tools` to `Agent kit and ponytail rules`, `Voice and audio pipeline`?**
  _High betweenness centrality (0.252) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `Stops at 1: the self only` (e.g. with `The shock at a belligerent stops-at-1 character` and `Action before clarity`) actually correct?**
  _`Stops at 1: the self only` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `LD_LIBRARY_PATH`, `CHROME_PATH`, `EXPLAINER_PYTHON` to the rest of the system?**
  _22 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Repo home base and rule index` be split into smaller, more focused modules?**
  _Cohesion score 0.05023796932839767 - nodes in this community are weakly interconnected._
- **Why does `2 = the hexagon` connect `Knows 2 vs stops at 1` to `Scene scaffold and check tools`, `Design notes and listening`, `Agent kit and ponytail rules`, `The talk is the subject (shorts 31-32)`, `Short 28: Number, Shape`?**
  _High betweenness centrality (0.150) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `Knows 2` (e.g. with `Action before clarity` and `Story seed`) actually correct?**
  _`Knows 2` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `Knows 2 vs stops at 1` be split into smaller, more focused modules?**
  _Cohesion score 0.0649895178197065 - nodes in this community are weakly interconnected._