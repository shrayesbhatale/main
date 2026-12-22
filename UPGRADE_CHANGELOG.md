# Upgrade changelog

22 December 2026. Backup of every original: `backups/2026-12-22/`, delivered separately because it holds private skill text. Base commit: `63db8d2`.

"Model behaviour used" says which documented trait of Claude Opus 5.6 the change responds to. "None" means the change is a plain fix.

## In this repository

### 1. `CLAUDE.md` restructured
- **Before:** 15,432 bytes holding every instruction.
- **After:** 7,957 bytes. Keeps identity, positioning, hard rules and database format. Adds the command table, voice order, brand routing and verification rule. Working detail moved to skills.
- **Reason:** everything loaded for every task, and style rules conflicted.
- **Model behaviour used:** follows standing rules literally, so there should be few and they must agree.
- **Expected benefit:** less context per session, no conflicting rules.
- **Validation:** tested live in seven runs.

### 2. `.claude/skills/content-research/` added
- **Before:** research method and five mode formats inside `CLAUDE.md`.
- **After:** one skill plus `references/modes.md`, with a stopping point.
- **Reason:** only needed during research.
- **Model behaviour used:** tends to read more than needed in research.
- **Expected benefit:** focused research, saved in the right place.
- **Validation:** DEEP DIVE tested live. Other modes not tested.

### 3. `.claude/skills/linkedin-post/` added
- **Before:** writing, media, distribution and quality rules inside `CLAUDE.md`.
- **After:** one skill plus `references/post-template.md`. Requires verification before hand-over.
- **Reason:** same as above, and a post could be called ready without a check.
- **Model behaviour used:** can run a multi-step job end to end when completion is defined.
- **Expected benefit:** one command gives a checked post.
- **Validation:** "this week's post" tested live. MAKE POSTS and REPURPOSE not tested.

### 4. `.claude/skills/performance-review/` added
- **Before:** a short section in `CLAUDE.md`.
- **After:** a skill that logs published posts and refuses to see patterns in too little data.
- **Reason:** `published.json` was empty and nothing said how to fill it.
- **Model behaviour used:** none.
- **Expected benefit:** the learning loop can start.
- **Validation:** tested live with sample numbers in a throwaway copy.

### 5. `.claude/agents/source-verifier.md` added
- **Before:** the writer checked its own facts.
- **After:** a read-only agent with a fresh context gives a verdict per claim. After the first live test it was told to stop fetching once the network has refused twice.
- **Reason:** accuracy is your first priority, and most sources were never opened.
- **Model behaviour used:** calls independent searches together. Reads images as well as text.
- **Expected benefit:** errors caught before publishing.
- **Validation:** tested live four times, twice in parallel. It found real errors in three drafts.

### 6. `content-engine/scripts/engine.py` added
- **Before:** Claude read whole files to find the current post, and nothing checked consistency.
- **After:** `week`, `post P19` and `check`. It never writes files.
- **Reason:** dates and matching need exact answers.
- **Model behaviour used:** quick calculations at lower effort can be wrong.
- **Expected benefit:** faster, repeatable checks.
- **Validation:** tested on real data and on nine deliberately broken copies.

### 7. `content-engine/media/generator/sheets.js` fixed
- **Before:** crashed, because it named a browser version that is not installed.
- **After:** uses the installed browser and creates its output folder.
- **Reason:** broken script. **Model behaviour used:** none.
- **Expected benefit:** contact sheets work again.
- **Validation:** tested, output inspected.

### 8. `content-engine/media/generator/render.js` simplified
- **Before:** tried the same missing browser first, then fell back.
- **After:** uses the installed browser directly.
- **Reason:** dead path. **Model behaviour used:** none.
- **Expected benefit:** no hidden failure on each run.
- **Validation:** all 38 images rendered with no overflow. Four compared with the originals: under 1% of pixels differ.

### 9. `.gitignore` extended
- **Before:** one temporary file. **After:** also generated image folders and Python cache.
- **Reason:** keep generated files out of commits. **Model behaviour used:** none.
- **Expected benefit:** clean commits. **Validation:** configuration checked.

## In your claude.ai account (active only after you upload them)

| Skill | Before | After | Reason | Model behaviour used | Expected benefit | Validation |
|---|---|---|---|---|---|---|
| writing-style | One ban list mixing buzzwords with "it", "can", "that". Applied to all output | Buzzwords stay banned. Filler words are cut only when the sentence survives. Applies to published text only. States which skill wins | Writing sounded clipped, and warnings could be suppressed | Follows blanket style rules literally | Natural sentences, and warnings reach you | Tested live against the old version |
| Nine varel skills | Pointed to a missing file. Descriptions named one person | Load `varel-brand-dna`. Descriptions say "the user" | Broken reference | None | Brand facts always load | art-direction and brief tested live. Others: configuration checked |
| varel-art-direction, varel-storyboard | Named their own fonts | Take fonts from the brand file | Conflict | Follows instructions literally, so conflicts matter | One set of fonts | art-direction tested live |
| varel-publish | Hashtag template said 3 everywhere | Matches its own rule: 3 on Instagram, 4 to 5 on LinkedIn | Conflict | None | Consistent captions | Configuration checked |
| varel-brand-dna | Did not say it was the only source | Header says so | Prevents new conflicts | None | One place to edit | Tested live |
| app-scaffold | Old lockfile and versions, three missing commands, rejected settings | Corrected. Description now limits when it loads | Outdated | None | Accurate scaffolds | Configuration checked |
| humanizer | `version` setting that uploads reject | Moved into `metadata` | Upload error | None | Uploads cleanly | Configuration checked |

`shrayes-brand-voice` needed no change.

**One behaviour change:** `app-scaffold` used to load only when you typed its name. Uploads do not accept that setting, so its description now limits it to explicit requests for a new project.

## Removed

Nothing. All instructions taken out of `CLAUDE.md` now live in a skill or reference file. No draft, source, image or schedule was changed.
