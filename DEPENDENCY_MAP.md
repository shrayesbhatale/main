# Dependency map

## How a request flows

```mermaid
flowchart TD
  U[Your command] --> C[CLAUDE.md: command table, hard rules, voice order]
  C --> R[content-research]
  C --> L[linkedin-post]
  C --> P[performance-review]
  R --> DB[(sources.json, ideas.json, research/)]
  DB --> L
  L --> V[source-verifier]
  V -->|verdict per claim| L
  L --> DR[(drafts.json and drafts/*.txt)]
  P --> PF[(published.json, performance.json, analytics/)]
  E[engine.py] -->|reads only| DB
  E -->|reads only| DR
  E -->|reads only| PF
```

## Repository

| Component | Uses | Used by |
|---|---|---|
| `CLAUDE.md` | The three project skills, `source-verifier`, `engine.py` | Every session |
| `content-research` | `references/modes.md`, `engine.py`, web search | FIND CONTENT, DEEP DIVE, the JACK commands, event slots |
| `linkedin-post` | `engine.py`, `source-verifier`, `references/post-template.md`, `shrayes-brand-voice`, `writing-style`, `render.js` | MAKE POSTS, "this week's post", REPURPOSE |
| `performance-review` | `published.json`, `performance.json`, `engine.py` | ANALYZE PERFORMANCE, the 200-day review |
| `source-verifier` | Read-only file tools, web search and fetch | `linkedin-post` |
| `engine.py` | Python standard library, the JSON files, drafts, calendar | All three skills |
| `render.js`, `specs.js` | Node, Playwright, Chromium, `generator/fonts/` | Post images |
| `sheets.js` | Same, plus images already in `out/` | Contact sheets for review |

## Account skills

```mermaid
flowchart LR
  WS[writing-style] --> SB[shrayes-brand-voice]
  SB --> LP[linkedin-post]
  DNA[varel-brand-dna] --> B[brief] & T[trends] & CO[concept] & SW[script-writer] & AD[art-direction] & ST[storyboard] & PU[publish] & RE[repurpose] & CP[content-plan]
```

All nine Varel skills depend on `varel-brand-dna`. Before the upgrade they pointed to `/varel-skills/CLAUDE.md`, which does not exist.

`humanizer` and `app-scaffold` depend on nothing else.

## External services

| Service | Needed for | State in this session |
|---|---|---|
| Web search | Research and verification | Works |
| Publisher websites | Opening original sources | Mostly blocked by the cloud network policy |
| GitHub | Saving work | Reading works. Pushing was not tested |
| LinkedIn | Publishing, metrics | No connection. You post and paste numbers back |
| Vendor plugin servers | Vendor plugins only | About 20 fail to connect because of network policy or sign-in. The engine uses none of them |

There are no project hooks, no project MCP configuration and no secrets in this repository.
