# Output for each research command

## FIND CONTENT / RUN DAILY CONTENT RESEARCH

Search web, podcasts, YouTube, news, papers, quotes and emerging discussions. Return the TOP 10 CONTENT OPPORTUNITIES, each with:

TITLE, SOURCE, URL, WHY IT MATTERS, KEY FACT, CONTENT-JACKING ANGLE, MY POTENTIAL POV, MEDIA OPPORTUNITY, CONTENT SCORE, RECOMMENDED FORMAT

Save the report to `content-engine/research/YYYY-MM-DD.md`. Add records to `sources.json` and `ideas.json`.

## DEEP DIVE / DEEP RESEARCH [topic]

At least 5 high-quality sources, including the primary source, relevant papers and one opposing interpretation. Produce:

executive summary, facts, statistics, timeline, expert perspectives, disagreements, implications, content opportunities, 10 LinkedIn angles, 3 complete posts

Write the 3 posts with the `linkedin-post` skill. Save the report to `content-engine/research/YYYY-MM-DD-topic.md`.

## TREND JACK

Find fast-rising topics. Evaluate recency, velocity, discussion, authority, relevance and POV potential. Prioritise stories where something happened in the last few days and a meaningful interpretation exists. Do not chase every viral story.

If the trend fills an event slot (EV-A to EV-D), confirm the event has happened before drafting. If it replaces an evergreen post, follow the FLEX RULE in `content-engine/calendar-200-days.txt`.

## QUOTE JACK

20 strong verifiable quotes, each with:

QUOTE, PERSON, SOURCE, SOURCE URL, DATE, CONTEXT, WHAT IT MEANS, MY POSSIBLE TAKE, POST ANGLE, MEDIA IDEA

Return fewer than 20 if fewer can be verified. Never fabricate or uncertainly attribute one.

## PAPER JACK

Recent research, each with:

PAPER, AUTHORS, INSTITUTION, DATE, LINK, RESEARCH QUESTION, METHOD, SAMPLE, KEY FINDING, LIMITATIONS, WHY PEOPLE SHOULD CARE, BUSINESS IMPLICATION, LINKEDIN ANGLE

Then write one LinkedIn post in plain language with the `linkedin-post` skill.
