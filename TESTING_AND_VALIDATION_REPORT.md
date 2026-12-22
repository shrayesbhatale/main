# Testing and validation report

22 December 2026, Claude Code 2.1.355. Live tests ran on Claude Opus 5.6 in throwaway copies, so no test touched your real files. The 12 live runs would cost about $5.50 at list price.

## Successfully tested

| Scenario | Test | Result |
|---|---|---|
| Simple task | "What is scheduled this week, and is anything overdue?" | Correct answer in 10 seconds, using `engine.py` |
| Complex multi-step task | "this week's post" | Found P19, verified it, corrected the text, database and first comment, and returned the finished post in the template |
| Specialist delegation | Same run | `linkedin-post` started `source-verifier` without being told to |
| Parallel execution, several agents | Verify P20 and P21 together | Two verifiers ran at once. Results were combined into one list |
| Tool failure | Publisher sites blocked in all verifier runs | Fell back to search, labelled evidence as weaker, listed links to open |
| Context-heavy task | DEEP DIVE on a new report | Saved a source, an idea and a report. Also noticed P21 was out of date |
| Final output check | `engine.py check` after each run that edited files | 0 errors each time |
| Metrics | ANALYZE PERFORMANCE with sample numbers | Logged correctly. Declined to draw a pattern from one post |
| Brand routing | "Write a short LinkedIn post for Varel" in this repository | Used the Varel skills, not `linkedin-post` |
| Skill and agent discovery | Start-up list in live runs | All three skills and the agent were found |
| `writing-style`, old against new | Same prompt to both | Old: repeated nouns to avoid "it", and only an "[add source]" note. New: natural wording, plus a clear warning that the figure is unverified |
| Varel font conflict | New `varel-art-direction` in isolation | Loaded the brand file and used its fonts. The old version reported the conflict itself |
| `engine.py` | Real data, plus nine broken copies | All nine faults caught, with exit code 1 |
| `render.js` | All 38 images | Rendered, no overflow |
| `sheets.js` | Four images | Contact sheet created and inspected |

## Configuration validated (not run live)

- Frontmatter of all three project skills and all 14 account skills passes the skill validator.
- 13 upload packages open without errors.
- No obsolete model names in the repository. No remaining reference to the missing Varel file.
- No hooks or MCP configuration exist in the project, so there was nothing to test.

## Not tested

| Item | Why |
|---|---|
| Uploading the skills to claude.ai | Only you can do this |
| FIND CONTENT, TREND JACK, QUOTE JACK, PAPER JACK, MAKE POSTS, REPURPOSE | Not run, to limit cost. They share the skills tested above |
| Seven Varel skills, `app-scaffold`, `humanizer` run live | Not run. Varel changes follow the same pattern as the two tested |
| Commit and push at the end of a command | Test runs were not allowed to commit |
| A Varel skill with no brand file at all | The test found the brand file elsewhere on disk and said so |
| Vendor plugins and their servers | Not part of the engine |

## Failed, then fixed

| Failure | Fix |
|---|---|
| `sheets.js` crashed on a missing browser | Fixed and retested |
| Verifiers kept trying blocked sites: 14 page fetches for two posts | Added a stopping rule. Retest: 3 fetches for one post |
| First Varel test loaded the old account copy | Repeated in isolation. This confirms the old versions stay active until you upload |

## Content problems the verifier found

These are in your drafts. They were **not** changed.

| Post | Date | Problem |
|---|---|---|
| P19 | 22 Dec 2026 | "They'll want those in any decade" goes further than Bezos did. He spoke about ten years. Compare the quote with the original page before posting |
| P20 | 29 Dec 2026 | The hook overstates Mosseri's view. A newer Instagram camera label is missing |
| P21 | 5 Jan 2027 | Uses the 2025 World Economic Forum figures. The 2027 report came out on 3 December: 217 million jobs created, 128 million displaced, net 89 million by 2032. "19% below trend" also names the wrong comparison. The image needs the same updates |

All three findings rest on search results. Open the original pages before acting on them.
