# System architecture audit

Audited on 22 December 2026, before any change. The last column shows what happened to each finding.

## What was audited

| Location | Found |
|---|---|
| Session folder on the cloud machine | Empty |
| GitHub | One repository: this one. Public, no agents, skills, hooks, settings or MCP configuration |
| claude.ai account | 14 custom skills, 9 vendor plugins with 51 skills and 5 agents |
| Google Drive | No agent or skill files found |
| Your own computer | Not reachable from this session, so not audited |

This repository was treated as the main folder because it is the only project that could be found.

## Original structure

One 15 KB `CLAUDE.md` held everything: identity, commands, research method, writing rules, templates, database format and quality checks. All of it loaded in every session, whatever the task. The content bank was in good order: 39 drafts and 44 sources, with no duplicates and no broken links between files.

## Findings

| # | Severity | Finding | Evidence | Outcome |
|---|---|---|---|---|
| 1 | High | Facts were checked by the same session that wrote the post | 39 of 44 sources rest on search results, 4 more still need checking | Fixed: `source-verifier` |
| 2 | High | `writing-style` banned common words | "it" appears once in 7,893 words of posts | Fixed in the account copy, waiting for upload |
| 3 | High | Nine Varel skills told Claude to read a file that does not exist | `/varel-skills/CLAUDE.md` | Fixed in the account copies, waiting for upload |
| 4 | Medium | Two Varel skills named different fonts from the brand file | Montserrat, Cormorant and Bethany Romance against Amoresa and Lora | Fixed, using the brand file. Please confirm the fonts |
| 5 | Medium | Every task loaded all instructions | 15 KB `CLAUDE.md` | Fixed: about half the size, detail moved to skills |
| 6 | Medium | Several skills react to "write a LinkedIn post" and nothing said which wins | Your two brands, plus three vendor skills | Fixed: routing section in `CLAUDE.md` |
| 7 | Medium | Style rules conflicted | `CLAUDE.md` allows hashtags and closing questions, `writing-style` did not | Fixed: one stated order |
| 8 | Medium | `sheets.js` crashed | Fixed path to a browser version that is not installed | Fixed |
| 9 | Medium | No check that JSON, drafts, calendar and images agree | Post text is stored twice | Fixed: `engine.py check` |
| 10 | Low | `app-scaffold` named three commands that do not exist and old versions | `/stack-check`, `/secure-review`, `/project-ideas` | Fixed in the account copy, waiting for upload |
| 11 | Low | Two skills used settings that claude.ai uploads reject | `version`, `argument-hint`, `disable-model-invocation` | Fixed in the account copies |
| 12 | Low | No post is logged as published, though 18 dates have passed | `published.json` is empty | Open: only you know which went out |
| 13 | Low | Vendor plugins you may not use add startup errors and context | About 20 failed connections | Open: your decision |
| 14 | Info | The repository is public | GitHub setting | Open: unpublished drafts are visible to anyone |

No outdated model names were found in the repository or in any skill. No secrets were found.

## Architecture after the upgrade

| Layer | Holds | Loads |
|---|---|---|
| `CLAUDE.md` | Identity, commands, hard rules, voice order, database format | Always |
| Project skills | How to do each job | When the job starts |
| `references/` | Mode outputs and the post template | When needed |
| `source-verifier` | Independent fact check | Before hand-over |
| `engine.py` | Checks that need exact answers | When run |

**Order when rules conflict:** `CLAUDE.md`, then `linkedin-post`, then `shrayes-brand-voice`, then `writing-style`.

## Considered and not added

| Idea | Why not |
|---|---|
| Separate research, writer and editor agents | They share context, so splitting loses detail and costs more |
| Pinned model or effort | The default already selects the right model, and a pin goes stale |
| Hooks | The one candidate, running `engine.py check` after edits, would also fire halfway through a two-file change |
| Changes to vendor plugins | Overwritten on the next update |
