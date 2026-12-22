#!/usr/bin/env python3
"""Content engine helper. Standard library only, never writes anything.

  python3 content-engine/scripts/engine.py week [--date YYYY-MM-DD]   slots for that week (or the next one)
  python3 content-engine/scripts/engine.py post P19                   full draft text and source record for one post
  python3 content-engine/scripts/engine.py check [--date YYYY-MM-DD]  validate the database, drafts, calendar and media

`check` exits 1 if it finds errors. Warnings do not change the exit code.
"""
import argparse
import json
import re
import signal
import sys
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
IST = timezone(timedelta(hours=5, minutes=30))
POST_KEYS = {"post_id", "source_id", "topic", "angle", "hook", "body", "cta", "hashtags", "media",
             "source_links", "first_comment", "platform", "status", "created_at", "published_at", "performance"}
SOURCE_KEYS = {"source_id", "title", "source_type", "author", "publication", "date", "url", "original_source",
               "topic", "key_claim", "important_data", "research_quality", "content_jacking_score",
               "potential_angles", "media_available", "selected_angle", "status"}


def load(name):
    return json.loads((BASE / name).read_text(encoding="utf-8"))


def parse_day(text):
    """'Tue 22 Dec 2026, 8:30 AM IST' -> date(2026, 12, 22). None if there is no full date."""
    m = re.search(r"(\d{1,2}) ([A-Z][a-z]{2}) (\d{4})", text or "")
    return datetime.strptime(" ".join(m.groups()), "%d %b %Y").date() if m else None


def refresh_notes():
    """Posts the calendar lists as having time-sensitive numbers -> what to refresh."""
    text = (BASE / "calendar-200-days.txt").read_text(encoding="utf-8")
    m = re.search(r"^POSTS WITH TIME-SENSITIVE NUMBERS.*?\n(.*?)\n\n", text, re.S | re.M)
    notes = {}
    for line in (m.group(1).splitlines() if m else []):
        ids, _, note = line.partition(":")
        for pid in re.findall(r"P\d+", ids):
            notes[pid] = note.strip()
    return notes


def slots():
    out = []
    for p in load("drafts.json"):
        out.append({"id": p["post_id"], "day": parse_day(p.get("scheduled_for")), "post": p})
    for i in load("ideas.json"):
        if i.get("type") == "event_slot":
            out.append({"id": i["idea_id"], "day": parse_day(i.get("scheduled_for")), "event": i})
    return sorted((s for s in out if s["day"]), key=lambda s: s["day"])


def published_ids():
    return {p.get("post_id") for p in load("published.json")}


def draft_text(pid, text):
    """The block for one post in a drafts .txt file, or None."""
    m = re.search(rf"^POST ID: {re.escape(pid)}\n(.*?)(?=^POST ID: |\Z)", text, re.S | re.M)
    return m.group(1) if m else None


def post(pid):
    p = next((p for p in load("drafts.json") if p["post_id"] == pid.upper()), None)
    if not p:
        sys.exit(f"{pid} is not in drafts.json")
    text = draft_text(p["post_id"], (BASE / p["file"]).read_text(encoding="utf-8")) if p.get("file") else None
    print(f"POST ID: {p['post_id']}\n{(text or p['body']).rstrip()}\n")
    source = next((s for s in load("sources.json") if s["source_id"] == p["source_id"]), None)
    print("SOURCE RECORD:\n" + json.dumps(source, ensure_ascii=False, indent=1))


def week(today):
    monday = today - timedelta(days=today.weekday())
    all_slots, done, notes = slots(), published_ids(), refresh_notes()
    current = [s for s in all_slots if monday <= s["day"] <= monday + timedelta(days=6)]
    if current:
        print(f"Week of {monday:%a %d %b %Y}")
    else:
        current = [s for s in all_slots if s["day"] > today][:1]
        print(f"No slot in the week of {monday:%d %b %Y}. " + ("Next slot:" if current else "The calendar has ended."))
    for s in current:
        if "event" in s:
            e = s["event"]
            print(f"\n{s['id']}  {s['day']:%a %d %b %Y}  EVENT SLOT: {e['event']}\n  {e['status']}. Never draft before the event happens.")
            continue
        p = s["post"]
        state = "published" if s["id"] in done else p["status"]
        print(f"\n{s['id']}  {s['day']:%a %d %b %Y}  [{state}]  {p['topic']}")
        print(f"  Hook:    {p['hook']}")
        print(f"  Draft:   content-engine/{p.get('file', 'drafts/')}  (search 'POST ID: {s['id']}')")
        print("  Media:   " + (", ".join("content-engine/" + m["file"] for m in p["media"] if m.get("file")) or "none made, see the draft"))
        if s["id"] in notes:
            print(f"  REFRESH: {notes[s['id']]}")
        for link in p["source_links"]:
            print(f"  Source:  {link}")


def check(today):
    errors, warnings, data = [], [], {}
    for name in ("sources", "ideas", "drafts", "published", "performance", "topics", "people"):
        try:
            data[name] = load(name + ".json")
        except (OSError, ValueError) as exc:
            errors.append(f"{name}.json: {exc}")
    if errors:
        return errors, warnings

    drafts, sources = data["drafts"], data["sources"]
    for label, rows, key, required in (("drafts", drafts, "post_id", POST_KEYS), ("sources", sources, "source_id", SOURCE_KEYS)):
        for rid, n in Counter(r.get(key) for r in rows).items():
            if n > 1:
                errors.append(f"{label}.json: duplicate {key} {rid}")
        for r in rows:
            if required - r.keys():
                errors.append(f"{label}.json {r.get(key)}: missing {sorted(required - r.keys())}")
    if errors:
        return errors, warnings

    text = {f.name: f.read_text(encoding="utf-8") for f in (BASE / "drafts").glob("*.txt")}
    calendar = (BASE / "calendar-200-days.txt").read_text(encoding="utf-8")
    source_ids, done = {s["source_id"] for s in sources}, published_ids()
    for p in drafts:
        pid = p["post_id"]
        if p["source_id"] not in source_ids:
            errors.append(f"{pid}: source_id {p['source_id']} is not in sources.json")
        for m in p["media"]:
            if m.get("file") and not (BASE / m["file"]).exists():
                errors.append(f"{pid}: media file {m['file']} is missing")
        if len(p["hashtags"]) > 5:
            errors.append(f"{pid}: {len(p['hashtags'])} hashtags, the limit is 5")
        if "—" in p["body"]:
            errors.append(f"{pid}: em dash in the body")
        if p.get("file"):
            body = text.get(Path(p["file"]).name, "")
            block = draft_text(pid, body)
            if block is None:
                errors.append(f"{pid}: not found in {p['file']}")
            elif p["body"].strip() not in block:
                errors.append(f"{pid}: the post text in {p['file']} differs from drafts.json")
        day = parse_day(p.get("scheduled_for"))
        if day and not re.search(rf"\| {day:%a} {day.day} {day:%b}\s+\| {re.escape(pid)}\s", calendar):
            errors.append(f"{pid}: scheduled {day:%a %d %b %Y} in drafts.json, but the calendar disagrees")

    overdue = [s["id"] for s in slots() if "post" in s and s["day"] < today and s["id"] not in done]
    if overdue:
        warnings.append(f"{len(overdue)} slots have passed with nothing in published.json: {', '.join(overdue)}")
    unverified = [s["source_id"] for s in sources if s["status"] == "needs_verification"]
    if unverified:
        warnings.append(f"{len(unverified)} sources still need verification: {', '.join(unverified)}")
    unopened = sum("original pages blocked" in s["research_quality"] for s in sources)
    if unopened:
        warnings.append(f"{unopened} sources were checked through search results only. Open the original before posting.")
    return errors, warnings


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["week", "post", "check"])
    ap.add_argument("post_id", nargs="?", help="for 'post', such as P19")
    ap.add_argument("--date", type=date.fromisoformat, default=datetime.now(IST).date(), help="default: today in IST")
    args = ap.parse_args()
    if args.command == "week":
        return week(args.date)
    if args.command == "post":
        return post(args.post_id) if args.post_id else ap.error("post needs a post ID, such as P19")
    errors, warnings = check(args.date)
    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"{len(errors)} errors, {len(warnings)} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    if hasattr(signal, "SIGPIPE"):  # allow "| head" without a traceback
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    main()
