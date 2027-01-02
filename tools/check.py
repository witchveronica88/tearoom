#!/usr/bin/env python3
"""Validate data/teas.json, data/notes.json, data/quiz.json and data/history.json before committing.

usage: python3 tools/check.py

Problems stop the commit (exit 1). Warnings are things to look at but may be fine.
"""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # tools/__pycache__를 남기지 않는다
import quiz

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
NOTE_KINDS = ["types", "teas", "regions", "basics"]
# 펼친 노트의 이름표. 요약 줄이 '특징'(개념은 '뜻')을 쓰므로 여기에는 넣지 않는다
DETAIL_LABELS = {
    "types": ["만들기", "맛", "우리기", "대표", "정보", "주의"],
    "teas": ["산지", "만들기", "맛", "우리기", "정보"],
    "regions": ["환경", "차", "정보"],
    "basics": ["종류", "설명", "방법", "정보"],
}
SEPARATORS = r"[\s·.,()\-_/]"
# 노트 사진은 위키미디어 공용의 500px 그림을 주소로만 쓴다. 다른 곳의 사진은 photos/notes에 파일로 두고 page(원본 쪽)와 site(그곳 이름)를 적는다
LOCAL_PHOTO = re.compile(r"^photos/notes/[a-z0-9-]+\.webp$")
PHOTO_URL = re.compile(r"^https://thumb\.wikimedia\.org/wikipedia/commons/thumb/[0-9a-f]/[0-9a-f]{2}/[^/]+/500px-[^/]+$")
PRIVATE_PHOTO = re.compile(r"^[a-z0-9-]{1,40}$")
FOCUS = re.compile(r"^\d{1,3}% \d{1,3}%$")
FREE_LICENSE = re.compile(r", (CC0|Public domain|CC BY(-SA)? \d\.\d( [a-z]{2})?|공공누리 제1유형)$")


def norm(text):
    return re.sub(SEPARATORS, "", str(text).lower())


def check_photo(label, photo, problems, inner=False):
    if not isinstance(photo, dict):
        problems.append("%s: a photo is an object" % label)
        return
    unknown = [k for k in photo if k not in (("url", "credit", "ratio", "caption", "small", "site", "page") if inner else ("url", "credit", "ratio", "caption", "small", "site", "page", "focus", "more"))]
    if unknown:
        problems.append("%s: unknown fields %s" % (label, unknown))
    if LOCAL_PHOTO.match(str(photo.get("url") or "")):
        if not (ROOT / photo["url"]).is_file():
            problems.append("%s: no such file: %s" % (label, photo["url"]))
        if not str(photo.get("page") or "").startswith("https://") or not photo.get("site"):
            problems.append("%s: a photo kept here needs page (address of the original) and site (its name)" % label)
    elif not PHOTO_URL.match(str(photo.get("url") or "")):
        problems.append("%s: url must be a 500px thumbnail on thumb.wikimedia.org: %s" % (label, photo.get("url")))
    if not FREE_LICENSE.search(str(photo.get("credit") or "")):
        problems.append("%s: credit is 'author, license' and only CC0, Public domain, CC BY, CC BY-SA or 공공누리 제1유형: %s" % (label, photo.get("credit")))
    if not isinstance(photo.get("ratio"), (int, float)):
        problems.append("%s: ratio is width / height" % label)
    if "small" in photo and photo["small"] is not True:
        problems.append("%s: small is true (original no wider than 960px) or left out" % label)
    if "focus" in photo and not FOCUS.match(str(photo["focus"])):
        problems.append("%s: focus is 'x%% y%%'" % label)
    for i, extra in enumerate(photo.get("more") or []):
        check_photo("%s more %d" % (label, i), extra, problems, inner=True)


def check_notes(notes, problems):
    names = {}
    known = set()
    for kind in NOTE_KINDS:
        rows = notes.get(kind)
        if not isinstance(rows, list):
            problems.append("notes.json: %s must be a list" % kind)
            continue
        titles = set()
        for row in rows:
            if not (isinstance(row, list) and len(row) == 4 and isinstance(row[3], list)):
                problems.append("notes.json %s: rows are [title, subtitle, summary, [aliases]]: %s" % (kind, row))
                continue
            if row[0] in titles:
                problems.append("notes.json %s: duplicate title %s" % (kind, row[0]))
            titles.add(row[0])
            known.add("%s:%s" % (kind, row[0]))
            for name in [row[0], *row[3]]:
                owner = names.setdefault(norm(name), row[0])
                if owner != row[0]:
                    problems.append("notes.json %s: the name %s belongs to both %s and %s" % (kind, name, owner, row[0]))
        for title, pairs in (notes.get("details", {}).get(kind) or {}).items():
            if title not in titles:
                problems.append("notes.json details.%s: no note called %s" % (kind, title))
            for pair in pairs:
                if not (isinstance(pair, list) and len(pair) == 2):
                    problems.append("notes.json details.%s.%s: items are [label, text]" % (kind, title))
                elif pair[0] not in DETAIL_LABELS[kind]:
                    problems.append("notes.json details.%s.%s: label %s is not one of %s" % (kind, title, pair[0], DETAIL_LABELS[kind]))
    for key, photo in (notes.get("images") or {}).items():
        if key not in known:
            problems.append("notes.json images: no note called %s" % key)
        check_photo("notes.json images %s" % key, photo, problems)
    # 나만 보는 사진: 파일은 Cloudflare Worker(tearoom-stars)의 KV에 photo:이름 으로 두고, 저장소에는 이름과 원본 쪽만 적는다
    for key, photo in (notes.get("private") or {}).items():
        label = "notes.json private %s" % key
        if key not in known:
            problems.append("%s: no such note" % label)
        if key in (notes.get("images") or {}):
            problems.append("%s: the note already has a public photo" % label)
        unknown = [k for k in photo if k not in ("photo", "ratio", "caption", "focus", "site", "page")]
        if unknown:
            problems.append("%s: unknown fields %s" % (label, unknown))
        name = str(photo.get("photo") or "")
        if not PRIVATE_PHOTO.match(name):
            problems.append("%s: photo is a short name such as gongmei: %s" % (label, name))
        if (ROOT / "photos" / "notes" / (name + ".webp")).exists():
            problems.append("%s: keep the file out of the public repo" % label)
        if not isinstance(photo.get("ratio"), (int, float)) or not photo.get("site") or not str(photo.get("page") or "").startswith("https://"):
            problems.append("%s: needs ratio, site and page" % label)
        if "focus" in photo and not FOCUS.match(str(photo["focus"])):
            problems.append("%s: focus looks like '50%% 30%%'" % label)


def check_menu(notes, problems):
    """사전의 분류(menu): 모든 노트가 꼭 한 번씩 들어 있어야 한다"""
    known = {"%s:%s" % (kind, row[0]) for kind in NOTE_KINDS for row in notes.get(kind) or []}
    placed = []
    names = set()
    for tab, groups in notes.get("menu") or []:
        for name, items in groups:
            if (tab, name) in names:
                problems.append("notes.json menu: %s › %s is there twice" % (tab, name))
            names.add((tab, name))
            if not items or items[-1].startswith("#"):
                problems.append("notes.json menu: %s › %s is empty or ends with a label" % (tab, name))
            placed += [x for x in items if not x.startswith("#")]
    for key in sorted(known - set(placed)):
        problems.append("notes.json menu: %s is in no group" % key)
    for key in sorted(set(placed) - known):
        problems.append("notes.json menu: no note called %s" % key)
    for key in sorted({x for x in placed if placed.count(x) > 1}):
        problems.append("notes.json menu: %s is there twice" % key)


# 연대기의 연도 칸: 1706년 · 기원전 141년 · 1839~1842년 · 1840년경 · 17세기 · 10세기 후반 · 1980년대 · 2019년 12월 · 1998년 6월 29일
YEAR = re.compile(r"^(기원전 )?\d{1,4}(~\d{3,4})?(년|년경|년대|세기)( (전반|후반|초|말))?( \d{1,2}월( \d{1,2}일)?)?$")
CHR_SIDES = ["서양", "브랜드", "동양"]


def year_key(text):
    """연대기 줄의 차례를 정하는 해: 세기와 연대는 시작하는 해"""
    n = int(re.search(r"\d+", text).group())
    if "세기" in text:
        n = n * 100 - (0 if text.startswith("기원전") else 99) + (50 if "후반" in text and not text.startswith("기원전") else 0) - (50 if "후반" in text and text.startswith("기원전") else 0)
    return -n if text.startswith("기원전") else n


def check_history(history, problems):
    """연대기: 시대마다 이름 · 연도 · 소개와 줄들, 줄은 [연도, 갈래, 글, 확인한 자료], 오래된 것부터"""
    rows = 0
    for era in history["eras"]:
        label = "history.json %s" % era.get("name")
        if list(era) != ["name", "years", "intro", "rows"] or not all(era.values()):
            problems.append("%s: needs name, years, intro, rows" % label)
            continue
        last = None
        start, end = re.match(r"^(\d{4})?~(\d{4}|현재)?$", era["years"]).groups()
        for row in era["rows"]:
            rows += 1
            if len(row) != 4 or not all(isinstance(x, str) and x.strip() == x and x for x in row):
                problems.append("%s: a row is [year, side, text, source]: %s" % (label, row))
                continue
            year, side, text, _ = row
            if not YEAR.match(year):
                problems.append("%s: unusual year %s" % (label, year))
                continue
            if side not in CHR_SIDES:
                problems.append("%s: %s side must be one of %s" % (label, year, CHR_SIDES))
            if not text.endswith("다."):
                problems.append("%s: %s must end in ~다." % (label, year))
            key = year_key(year)
            if last is not None and key < last:
                problems.append("%s: %s is out of order" % (label, year))
            last = key
            if (start and key < int(start)) or (end and end != "현재" and key > int(end)):
                problems.append("%s: %s is outside %s" % (label, year, era["years"]))
    return rows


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
    check_menu(notes, problems)
    events = check_history(json.loads((ROOT / "data" / "history.json").read_text(encoding="utf-8")), problems)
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
    # 오늘의 퀴즈(data/quiz.json): 문제마다 노트가 있는지, 답이 하나로 정해지는지, 번호가 겹치지 않는지
    problems += quiz.check(verbose=False)
    for line in warnings:
        print("warning:", line)
    if problems:
        print("\n".join(problems))
        sys.exit(1)
    owned = sum(1 for t in teas if t.get("status") == "owned")
    count = sum(len(notes.get(kind) or []) for kind in NOTE_KINDS)
    questions = sum(1 for q in quiz.load_quiz()["questions"] if not quiz.closed(q))
    print("ok: %d teas (%d owned), %d sessions, next id %d; %d notes, %d with a photo and %d with a private one; %d quiz questions; %d chronology rows"
          % (len(teas), owned, sessions, max(seen | {0}) + 1, count, len(notes.get("images") or {}), len(notes.get("private") or {}), questions, events))


if __name__ == "__main__":
    main()
