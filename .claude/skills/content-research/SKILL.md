---
name: content-research
description: Finds, verifies, scores and angles source material for Shrayes's LinkedIn engine. Use for FIND CONTENT, RUN DAILY CONTENT RESEARCH, DEEP DIVE or DEEP RESEARCH on a topic, TREND JACK, QUOTE JACK and PAPER JACK, or when he asks what to post about. Writing the finished post belongs to linkedin-post.
---

# Content research

Output format, count and save location for each command are in [references/modes.md](references/modes.md). Read the section for the command you are running before you start.

## Steps

1. **Load what exists.** Check `content-engine/sources.json`, `ideas.json` and `drafts.json` so you do not propose something already covered. Look for old posts that a new source updates or contradicts.
2. **Search wide.** Cover several source types from the list below, and run independent searches in parallel. Hunt for intersections (AI × healthcare, marketing × psychology), not AI news alone.
3. **Filter.** Drop anything with no specific idea, no traceable original or no room for Shrayes's point of view.
4. **Verify.** Find the original source and a second independent one. Extract the statistics, limitations and counterarguments, and work out what is new.
5. **Score** from 0 to 100, using the criteria below.
6. **Angle.** Write at least 5 angles for each source you recommend, and pick one.
7. **Save**, run `python3 content-engine/scripts/engine.py check`, and report.

Stop searching once the command's count is met with verified items. More reading after that point rarely changes the pick. If you cannot reach the count with real, verified material, return fewer and say so. Never pad.

## Where to look

- **Articles:** major tech, business, marketing, startup and creator publications, company blogs, research organisations, analyst reports. Prefer new information, strong evidence, surprising findings and developing stories.
- **Papers:** Google Scholar, arXiv, PubMed, SSRN, universities. AI, psychology, consumer behaviour, marketing, productivity, healthtech, economics, HCI, education, strategy. Extract the single most interesting finding.
- **Podcasts and video:** interviews, keynotes, launches, debates. Pick them for a specific idea, not a view count.
- **Quotes:** founders, CEOs, investors, researchers, creators, authors, scientists.

## When a source will not open

The cloud session's network blocks many publisher sites. Search for the exact claim, record what the results show, and set `research_quality` to say the original was not opened. Set `status` to `needs_verification` unless two independent results agree. Use no quotation marks around wording you have not seen in a transcript, the original or a reliable write-up.

## Papers

Record title, authors, institution, date, method, sample size, key finding, effect size where available, limitations and practical implication. State correlation as correlation.

## Scoring

Weigh source quality, recency, relevance, discussion potential, novelty, emotional response, practical value, authority, visual potential, POV potential, shareability and comment potential. High authority plus high POV potential beats generic viral content.

## Angles

1. Contrarian: everyone reads this as X, the bigger takeaway is Y.
2. Business implication: looks like a tech story, is a business model story.
3. Second-order effect nobody is discussing.
4. Practical framework the finding suggests.
5. Personal interpretation.
6. What this means for creators.
7. What this means for founders.
8. Future implication, labelled as speculation.
9. Disagreement with the conclusion.
10. Connection between two unrelated things.

## Done when

- Every recommended item has a real URL, a verification status and a chosen angle.
- New records are in `sources.json` and `ideas.json`, and the engine check reports 0 errors.
- The report says which originals were not opened.
