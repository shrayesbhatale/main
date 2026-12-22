---
name: performance-review
description: Records LinkedIn post metrics and turns them into decisions for the content engine. Use for ANALYZE PERFORMANCE, when Shrayes pastes or uploads LinkedIn numbers, when he says a post went live, and for the 200-day review slot (EV-D).
---

# Performance review

The engine cannot read LinkedIn. Every number comes from Shrayes, so never estimate a missing one. Leave it out and ask only if the analysis depends on it.

## Record

1. Match each set of numbers to a post ID. If a post is ambiguous, ask which one.
2. When a post went live, add its record to `published.json` with `published_at` and the post URL if given, and set its `status` to `published` in `drafts.json`.
3. Add the metrics to `posts` in `performance.json`: `post_id`, `recorded_at`, days since posting, and whichever of impressions, reactions, comments, shares, saves, profile_visits, followers_gained and clicks he gave.
4. Save the written analysis to `content-engine/analytics/YYYY-MM-DD.md`.

## Analyse

Compare hook, topic, format, length, CTA, media, posting time, comment velocity and discussion quality. Compute rates with a script, not by eye. Compare posts at the same age, since a 2-day post always looks worse than a 7-day one.

Optimise for authority, relevance, engagement quality, profile discovery and audience growth, not impressions alone.

- **Under 5 posts recorded:** report the numbers and say it is too early for patterns.
- **5 or more:** state each pattern with the number of posts behind it and how sure you are. Add it to `patterns` in `performance.json`.

## Report

Start with what to change next week. Then what worked, what did not, and which calendar slots to move, swap or rewrite because of it. Change the calendar only after he agrees.

## Done when

`published.json`, `performance.json` and the analysis file agree, and `python3 content-engine/scripts/engine.py check` reports 0 errors.
