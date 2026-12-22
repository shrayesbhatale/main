---
name: linkedin-post
description: Writes, refreshes or repurposes posts for Shrayes's personal LinkedIn engine. Use for MAKE POSTS, CREATE POSTS FROM TODAY'S RESEARCH, "this week's post", "next post", refreshing a bank draft (P01 to P39), filling an event slot, and REPURPOSE. Not for Varel or Nevovera content, which the varel skills handle.
---

# LinkedIn post

Load `shrayes-brand-voice` and `writing-style` before writing. Precedence between them is set in the "Voice and skill routing" section of `CLAUDE.md`.

## This week's post

1. Run `python3 content-engine/scripts/engine.py week`. It prints the slot, draft location, media, source links and any numbers to refresh.
2. Run `python3 content-engine/scripts/engine.py post P19` with that slot's ID. It prints the full draft and its source record.
3. If the slot is an event slot, confirm the event has happened, then use the TREND JACK steps in `content-research`. Never draft one early.
4. Run the `source-verifier` agent on the post ID. For a REFRESH line, tell it which figure to look for.
5. Fix anything it marks WRONG or OUTDATED, in both `drafts.json` and the draft `.txt`, including the first comment and repurposed versions. If an image shows the number, change `content-engine/media/generator/specs.js` and re-render that image.
6. Hand over the final post in the template format, followed by the links he must open before posting.

## New posts

1. Take the best opportunities from the latest file in `content-engine/research/` and `ideas.json`.
2. Pass the POV gate: "What would Shrayes add that the source does not say?" If nothing, find a better angle or drop the source.
3. Draft 10 hooks internally and use the strongest.
4. Write the post in the format in [references/post-template.md](references/post-template.md).
5. Run `source-verifier` on each finished draft. For several drafts, start one per draft in parallel.
6. Save the full text to `content-engine/drafts/` and the record to `drafts.json`, then run `python3 content-engine/scripts/engine.py check`.

## Writing

Default structure, not a formula: hook, context, source or event, observation, deeper interpretation, why it matters, practical implication, discussion question.

- **Hooks:** curiosity without clickbait. Good: "Everyone is looking at the wrong part of this." / "This looks like an AI story. It isn't." / "The interesting part isn't what happened. It's what happens next." Banned: "Here are 5 lessons...", "Let me tell you something...", "AI is changing everything...".
- **Body:** short paragraphs, whitespace, simple language, precise claims, concrete examples, specific numbers. Read each sentence as if spoken. If it sounds clipped or unnatural because a common word was avoided, put the word back.
- **Avoid:** excess emojis, jargon, fake enthusiasm, motivational language, repeated "Here's the thing...", needless intros, artificial storytelling.
- **CTA:** think of three (discussion, experience, opinion). Use the one that fits, or none. Good forms are tradeoffs, dilemmas, "What am I missing?" and "Would you do X or Y?".
- **Hashtags:** 0 to 5, only when relevant.

## Media

Choose the format that adds information: chart, infographic, quote card, screenshot, diagram, carousel or video. Avoid decorative stock imagery. Use public media only where legally permitted, and record the source URL and attribution. If he has to make or capture something, say exactly what: "Attach a screenshot of the abstract showing the 37% finding", never "Use a research image".

To render an image from `specs.js`: `node content-engine/media/generator/render.js content-engine/media P05`. Look at the result before handing it over.

## Distribution

Main post, then first comment, then replies to early comments, then a follow-up comment if discussion develops, then repurposing. The first comment must add information: source link, extra stat, nuance, counterargument or related study.

## REPURPOSE

LinkedIn post to X post, X thread, Instagram carousel, Reel script, YouTube Short and newsletter section. Rewrite each for its platform, using the formats in `shrayes-brand-voice`. Lead each with a different insight. Carry over only facts that were verified in the source post.

## Check before handing over

- **Facts:** the verifier's result is READY, or the open items are listed for him. Quotes are exact.
- **Originality:** clearly different from the source, with a real point of view.
- **Writing:** strong hook, no filler, sounds like a person talking.
- **Engagement:** worth discussing, and still valuable with no comments.
- **Media:** adds something, source recorded, alt text included.
- **Data:** `engine.py check` reports 0 errors.
