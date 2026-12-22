# Skill inventory

17 skills are yours: 3 new ones in this repository and 14 in your claude.ai account. Another 51 come from 9 vendor plugins.

## Skills in this repository (new)

They hold the working detail that used to load with `CLAUDE.md` in every session.

| Skill | Purpose | Commands | Tools and files | Done when |
|---|---|---|---|---|
| `content-research` | Find, verify, score and angle source material | FIND CONTENT, DEEP DIVE, TREND JACK, QUOTE JACK, PAPER JACK | Web search, `sources.json`, `ideas.json`, `research/`, `references/modes.md` | Findings saved, `engine.py check` clean |
| `linkedin-post` | Write, refresh and repurpose posts | MAKE POSTS, "this week's post", REPURPOSE | `engine.py`, `source-verifier`, `shrayes-brand-voice`, `writing-style`, `references/post-template.md` | Verdict is READY, or open items are listed for you |
| `performance-review` | Log published posts and learn from metrics | ANALYZE PERFORMANCE | `published.json`, `performance.json`, `analytics/` | Numbers logged, next decision stated |

## Your account skills

The edited copies need uploading to claude.ai before they take effect. Until then the old versions still load.

| Skill | Purpose | Depends on | Problem found | Result |
|---|---|---|---|---|
| writing-style | Style floor for all written output | None | Banned common words such as "it" and "can". Also applied to code and reports. No order against other skills | Rewritten |
| shrayes-brand-voice | Your personal brand voice | writing-style | None that needed a change | Unchanged |
| humanizer | Remove signs of AI writing | None | `version` key that uploads reject | Key moved, text unchanged |
| app-scaffold | Start a new project with current versions | Web search | Old lockfile name, old version examples, three commands that do not exist, keys that uploads reject | Fixed |
| varel-brand-dna | Brand facts for all Varel skills | None | Did not say it was the only source of truth | Header clarified |
| varel-brief | Idea to brief | varel-brand-dna | Pointed to a missing file | Fixed |
| varel-trends | Topics worth owning | varel-brand-dna | Same | Fixed |
| varel-concept | Three creative concepts | varel-brand-dna | Same | Fixed |
| varel-script-writer | Scripts and posts | varel-brand-dna | Same | Fixed |
| varel-art-direction | Visual direction | varel-brand-dna | Same, and its fonts disagreed with the brand file | Fixed |
| varel-storyboard | Shot list | varel-brand-dna | Same, and its fonts disagreed with the brand file | Fixed |
| varel-publish | Caption and hashtags | varel-brand-dna | Same, and its hashtag template ignored its own LinkedIn rule | Fixed |
| varel-repurpose | One piece to many platforms | varel-brand-dna | Same | Fixed |
| varel-content-plan | Weekly calendar | varel-brand-dna | Same | Fixed |

Common to all: they load when a request matches the description, set no model, and need no secrets.

**Overlap kept on purpose:** `linkedin-post` and `varel-script-writer` both write LinkedIn posts, for different brands. `CLAUDE.md` now says which one applies. `humanizer` and `writing-style` share a goal, but one edits finished text and the other guides new text.

## Vendor skills (audited, not changed)

A script checked all 65 installed skills for broken links, model names and frontmatter. No vendor skill names a specific model. Vendor updates overwrite local edits.

| Plugin | Skill | Purpose | Lines | Notes |
|---|---|---|---|---|
| brand-voice | brand-voice-enforcement | This skill applies brand guidelines to content creation. | 98 | Also reacts to "write a LinkedIn post" |
| brand-voice | discover-brand | This skill orchestrates autonomous discovery of brand materials across enterprise platforms (Notion, Confluence, Google Drive, Box, SharePoint,... | 120 |  |
| brand-voice | guideline-generation | This skill generates, creates, or builds brand voice guidelines from source materials. | 133 |  |
| cowork-plugin-management | cowork-plugin-customizer | Customize a Claude Code plugin for a specific organization's tools and workflows. | 146 |  |
| cowork-plugin-management | create-cowork-plugin | Guide users through creating a new plugin from scratch in a cowork session. | 267 |  |
| design | accessibility-review | Run a WCAG 2.1 AA accessibility audit on a design or page. | 128 |  |
| design | design-critique | Get structured design feedback on usability, hierarchy, and consistency. | 118 |  |
| design | design-handoff | Generate developer handoff specs from a design. | 131 |  |
| design | design-system | Audit, document, or extend your design system. | 190 |  |
| design | research-synthesis | Synthesize user research into themes, insights, and recommendations. | 92 |  |
| design | user-research | Plan, conduct, and synthesize user research. | 41 |  |
| design | ux-copy | Write or review UX copy — microcopy, error messages, empty states, CTAs. | 107 |  |
| desktop-commander | ai-tools-setup | Set up, connect, validate, and repair Claude Desktop and MCP servers using Desktop Commander — inspecting and fixing mcp.json /... | 97 |  |
| desktop-commander | computer-health-check | Run a comprehensive, read-only health check on the user's computer and return a scored chat summary with prioritized, plain-English recommendations... | 154 |  |
| desktop-commander | desktop-commander-overview | Use for Desktop Commander MCP capabilities — persistent shells and REPLs, long-running processes, filesystem beyond the workspace, structured files... | 108 |  |
| desktop-commander | knowledge-base | Create and maintain a Markdown knowledge base that any AI agent can read, search, and update. | 191 | One relative link does not resolve. It looks like sample text |
| desktop-commander | obsidian-vault | Organize Obsidian vaults with MOCs, wikilinks, frontmatter/properties, dashboards, orphan-note checks, and cleanup workflows. | 198 |  |
| desktop-commander | terminal | Use Desktop Commander for terminal and command-line work, especially anything that needs a shell whose state persists across turns: Python/Node... | 190 |  |
| engineering | architecture | Create or evaluate an architecture decision record (ADR). | 85 |  |
| engineering | code-review | Review code changes for security, performance, and correctness. | 118 | Overlaps the built-in /code-review |
| engineering | debug | Structured debugging session — reproduce, isolate, diagnose, and fix. | 95 |  |
| engineering | deploy-checklist | Pre-deployment verification checklist. | 78 |  |
| engineering | documentation | Write and maintain technical documentation. | 49 |  |
| engineering | incident-response | Run an incident response workflow — triage, communicate, and write postmortem. | 158 |  |
| engineering | standup | Generate a standup update from recent activity. | 75 |  |
| engineering | system-design | Design systems, services, and architectures. | 42 |  |
| engineering | tech-debt | Identify, categorize, and prioritize technical debt. | 32 |  |
| engineering | testing-strategy | Design test strategies and test plans. | 33 |  |
| finance | audit-support | Support SOX 404 compliance with control testing methodology, sample selection, and documentation standards. | 374 |  |
| finance | close-management | Manage the month-end close process with task sequencing, dependencies, and status tracking. | 221 |  |
| finance | financial-statements | Generate financial statements (income statement, balance sheet, cash flow) with period-over-period comparison and variance analysis. | 335 |  |
| finance | journal-entry-prep | Prepare journal entries with proper debits, credits, and supporting documentation for month-end close. | 186 | Overlaps journal-entry |
| finance | journal-entry | Prepare journal entries with proper debits, credits, and supporting detail. | 131 | Overlaps journal-entry-prep |
| finance | reconciliation | Reconcile accounts by comparing GL balances to subledgers, bank statements, or third-party data. | 175 |  |
| finance | sox-testing | Generate SOX sample selections, testing workpapers, and control assessments. | 218 |  |
| finance | variance-analysis | Decompose financial variances into drivers with narrative explanations and waterfall analysis. | 266 |  |
| marketing | brand-review | Review content against your brand voice, style guide, and messaging pillars, flagging deviations by severity with specific before/after fixes. | 276 | Overlaps brand-voice-enforcement |
| marketing | campaign-plan | Generate a full campaign brief with objectives, audience, messaging, channel strategy, content calendar, and success metrics. | 308 |  |
| marketing | competitive-brief | Research competitors and generate a positioning and messaging comparison with content gaps, opportunities, and threats. | 331 |  |
| marketing | content-creation | Draft marketing content across channels — blog posts, social media, email newsletters, landing pages, press releases, and case studies. | 157 | Overlaps draft-content. Also reacts to "write a LinkedIn post" |
| marketing | draft-content | Draft blog posts, social media, email newsletters, landing pages, press releases, and case studies with channel-specific formatting and SEO... | 117 | Overlaps content-creation. Also reacts to "write a LinkedIn post" |
| marketing | email-sequence | Design and draft multi-email sequences with full copy, timing, branching logic, exit conditions, and performance benchmarks. | 220 |  |
| marketing | performance-report | Build a marketing performance report with key metrics, trend analysis, wins and misses, and prioritized optimization recommendations. | 392 |  |
| marketing | seo-audit | Run a comprehensive SEO audit — keyword research, on-page analysis, content gaps, technical checks, and competitor comparison. | 190 |  |
| meshy-3d-agent | meshy-3d-generation | Create or edit digital 3D assets with Meshy: models, textures, rigging, animation, and reference images. | 54 |  |
| meshy-3d-agent | meshy-3d-printing | Generate or prepare models for physical 3D printing, including white or multicolor prints, Creative Lab products, sizing, and slicer handoff. | 71 |  |
| meshy-3d-agent | meshy-openclaw | Create 3D models, textures, reference images, rigging and animation with Meshy, and prepare models for physical 3D printing: white or multicolor... | 129 |  |
| productivity | memory-management | Two-tier memory system that makes Claude a true workplace collaborator. | 323 |  |
| productivity | start | Initialize the productivity system and open the dashboard. | 158 |  |
| productivity | task-management | Simple task management using a shared TASKS.md file. | 91 |  |
| productivity | update | Sync tasks and refresh memory from your current activity. | 168 |  |
