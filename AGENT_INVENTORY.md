# Agent inventory

**Before the upgrade you had no agents of your own.** None were found in this repository, in the cloud session's user folder, or in Google Drive. A folder on your own computer could hold some. This session could not see your computer.

## Your agents

### source-verifier (new)

| Field | Detail |
|---|---|
| File | `.claude/agents/source-verifier.md` |
| Purpose | Check every claim, number, date and quote in a draft before you publish it |
| Why it exists | 39 of 44 sources were checked through search results only, and the writer was also the only checker |
| Input | A post ID, or draft text with source links |
| Output | One verdict per claim, a result (READY, FIX FIRST or OPEN THE SOURCE FIRST), exact fixes, links to open |
| Tools | Read, Grep, Glob, WebSearch, WebFetch. It has no edit or shell access |
| Model | `inherit`, so it follows whatever the session uses |
| Context | Starts fresh and skips `CLAUDE.md`, so it does not inherit the writer's assumptions |
| Called by | `linkedin-post`, or by name |
| On failure | Records the page as not opened and labels search evidence as weaker. Never works around a paywall or block |
| Limits | Cannot open most publisher pages from this cloud environment |
| Overlap | None. `brand-voice:quality-assurance` checks tone, not facts |

## Vendor agents (audited, not changed)

These come from the Brand Voice plugin by Tribe AI. Updates overwrite local edits, so they were left alone. All use model aliases, so none names an outdated model.

| Agent | Purpose | Model | Tools | Max turns | Notes |
|---|---|---|---|---|---|
| content-generation | Writes long or batch content from brand guidelines | sonnet | Read, Glob, Grep | 15 | Overlaps your own writing skills. Not used for this engine |
| conversation-analysis | Extracts voice patterns from sales calls | sonnet | All | 15 | Needs Gong or similar |
| discover-brand | Searches connected platforms for brand material | sonnet | All | 25 | Needs working connectors |
| document-analysis | Extracts voice from brand documents | sonnet | All | 15 | |
| quality-assurance | Checks content against brand guidelines | haiku | Read, Glob, Grep | 10 | Uses `color: magenta`, which is not in the documented colour list. Cosmetic |

Claude Code also ships general agents such as Explore and Plan. They need no setup.

## Why there is only one new agent

Research, writing and review share the same context, so splitting them across agents would lose detail and cost more. Fact-checking is the one step that improves when a different reader does it.
