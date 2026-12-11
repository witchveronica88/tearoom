#!/usr/bin/env python3
"""Validate data/teas.json and data/notes.json before committing.

usage: python3 tools/check.py

Problems stop the commit (exit 1). Warnings are things to look at but may be fine.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TYPES = {"green", "white", "yellow", "oolong", "black", "sheng", "shou", "dark", "blend"}
TYPE_LABELS = {"green": "녹차", "white": "백차", "yellow": "황차", "oolong": "우롱", "black": "홍차",
               "sheng": "생차", "shou": "숙차", "dark": "흑차"}
STATUSES = {"owned", "finished", "tasted"}
# every tea has exactly these fields, in this order (see CLAUDE.md "입력 규칙")
FIELDS = [
    "id", "name", "name_ko", "producer", "tea_type", "country", "region", "cultivar", "year", "form", "weight_g",
    "photo_url", "photo_thumbnail_url",
    "status", "remaining", "price_krw", "purchase_place",
    "features", "aroma", "taste", "finish", "basis_note",
    "buy_verdict", "exchange_rate_date", "info_notes",
    "sessions", "created_at", "updated_at",
]
SESSION_FIELDS = [
    "date", "place", "amount_g", "water_temp", "teaware", "steeping",
    "aroma", "taste", "liquor", "leaves",
    "rating", "my_comment", "personal_notes",
]
REQUIRED = ["id", "name", "tea_type", "status", "created_at", "updated_at"]
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
CAVEAT = re.compile(r"(자료\s*기준|자료(를)?\s*보면|출처)")
# 가격 근거는 값만 다룬다. 점수 · 평점 이야기는 넣지 않는다
SCORE_TALK = re.compile(r"(점수|평점|평가|\d\s*점\b|별점)")
VERDICT_LINE = re.compile(r"^• [^:：]{1,6}: .+")
NOTE_KINDS = ["types", "regions", "basics"]
SEPARATORS = r"[\s·.,()\-_/]"


def norm(text):
    return re.sub(SEPARATORS, "", str(text).lower())


def check_notes(notes, problems):
    for kind in NOTE_KINDS:
        rows = notes.get(kind)
        if not isinstance(rows, list):
            problems.append("notes.json: %s must be a list" % kind)
            continue
        titles = set()
        for row in rows:
            if not (isinstance(row, list) and len(row) == 5 and isinstance(row[3], list)):
                problems.append("notes.json %s: rows are [title, subtitle, summary, [aliases], group]: %s" % (kind, row))
                continue
            if row[0] in titles:
                problems.append("notes.json %s: duplicate title %s" % (kind, row[0]))
            titles.add(row[0])
        for title, pairs in (notes.get("details", {}).get(kind) or {}).items():
            if title not in titles:
                problems.append("notes.json details.%s: no note called %s" % (kind, title))
            for pair in pairs:
                if not (isinstance(pair, list) and len(pair) == 2):
                    problems.append("notes.json details.%s.%s: items are [label, text]" % (kind, title))
                elif pair[0] in ("특징", "뜻"):
                    problems.append("notes.json details.%s.%s: label %s is taken by the summary" % (kind, title, pair[0]))


def region_names(notes):
    return [norm(n) for r in notes.get("regions", []) for n in [r[0], r[1], *r[3]] if len(norm(n)) > 1]


def check_session(label, s, problems, warnings):
    if not isinstance(s, dict):
        problems.append("%s: each session is an object" % label)
        return
    missing = [k for k in SESSION_FIELDS if k not in s]
    unknown = [k for k in s if k not in SESSION_FIELDS]
    if missing:
        problems.append("%s: session missing fields %s" % (label, missing))
    if unknown:
        problems.append("%s: session unknown fields %s" % (label, unknown))
    if not DATE.match(str(s.get("date") or "")):
        problems.append("%s: session date must be YYYY-MM-DD" % label)
    rating = s.get("rating")
    if rating is not None and rating not in range(1, 11):
        problems.append("%s: rating is stars x 2 (1-10) or null" % label)
    for key in ("amount_g", "water_temp"):
        value = s.get(key)
        if value is not None and not isinstance(value, (int, float)):
            problems.append("%s: %s must be a number or null" % (label, key))


def main():
    teas = json.loads((ROOT / "data" / "teas.json").read_text(encoding="utf-8"))
    notes = json.loads((ROOT / "data" / "notes.json").read_text(encoding="utf-8"))
    problems, warnings = [], []
    check_notes(notes, problems)
    regions = region_names(notes)
    if not isinstance(teas, list):
        problems.append("teas.json must be a list")
        teas = []
    seen = set()
    sessions = 0
    for tea in teas:
        label = "#%s %s" % (tea.get("id", "?"), tea.get("name", "(no name)"))
        missing = [k for k in FIELDS if k not in tea]
        unknown = [k for k in tea if k not in FIELDS]
        if missing:
            problems.append("%s: missing fields %s" % (label, missing))
        if unknown:
            problems.append("%s: unknown fields %s" % (label, unknown))
        if list(tea) != [k for k in FIELDS if k in tea]:
            warnings.append("%s: fields are not in the usual order" % label)
        for key in REQUIRED:
            if not tea.get(key):
                problems.append("%s: %s is required" % (label, key))
        if not tea.get("name_ko"):
            warnings.append("%s: name_ko (한글 이름) is empty" % label)
        if not isinstance(tea.get("id"), int):
            problems.append("%s: id must be an integer" % label)
        elif tea["id"] in seen:
            problems.append("%s: duplicate id" % label)
        seen.add(tea.get("id"))
        if tea.get("tea_type") not in TYPES:
            problems.append("%s: tea_type must be one of %s" % (label, sorted(TYPES)))
        if tea.get("status") not in STATUSES:
            problems.append("%s: status must be owned, finished or tasted" % label)
        for key in ("weight_g", "price_krw"):
            value = tea.get(key)
            if value is not None and not isinstance(value, (int, float)):
                problems.append("%s: %s must be a number or null" % (label, key))
        for key in ("photo_url", "photo_thumbnail_url"):
            path = tea.get(key)
            if path and str(path).startswith("data:"):
                problems.append("%s: %s must be a file in photos/, not a data URI" % (label, key))
            elif path and not (ROOT / path).is_file():
                problems.append("%s: %s not found: %s" % (label, key, path))
        verdict = [line for line in str(tea.get("buy_verdict") or "").split("\n") if line.strip()]
        for line in verdict:
            if not VERDICT_LINE.match(line):
                problems.append("%s: buy_verdict lines must be '• 이름: 내용' (적정가격 · 시세 · 국내 · 중국 · 예상 …): %s" % (label, line))
        if any(line.startswith("• 적정가격: ") for line in verdict[1:]):
            problems.append("%s: buy_verdict has at most one '• 적정가격: …' line, and it goes first" % label)
        if verdict and verdict[0].startswith("• 적정가격: ") and "원" not in verdict[0]:
            warnings.append("%s: 적정가격 has no KRW price" % label)
        if SCORE_TALK.search("\n".join(verdict)):
            problems.append("%s: buy_verdict talks about scores; keep it to prices" % label)
        exch = tea.get("exchange_rate_date")
        if exch is not None and not DATE.match(str(exch)):
            problems.append("%s: exchange_rate_date must be YYYY-MM-DD or null" % label)
        for key in ("aroma", "taste", "finish"):
            if CAVEAT.search(str(tea.get(key) or "")):
                problems.append("%s: %s mentions its source; put that in basis_note" % (label, key))
        if tea.get("region") and not any(n in norm(tea["region"]) for n in regions):
            warnings.append("%s: region has no 산지 note: %s" % (label, tea["region"]))
        tea_sessions = tea.get("sessions")
        if not isinstance(tea_sessions, list):
            problems.append("%s: sessions must be a list" % label)
            continue
        for i, s in enumerate(tea_sessions):
            check_session("%s session %d" % (label, i), s, problems, warnings)
        sessions += len(tea_sessions)
    for line in warnings:
        print("warning:", line)
    if problems:
        print("\n".join(problems))
        sys.exit(1)
    owned = sum(1 for t in teas if t.get("status") == "owned")
    print("ok: %d teas (%d owned), %d sessions, next id %d" % (len(teas), owned, sessions, max(seen | {0}) + 1))


if __name__ == "__main__":
    main()
