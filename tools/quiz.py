#!/usr/bin/env python3
"""오늘의 퀴즈 문제(data/quiz.json)를 검사하고, 직접 쓴 새 문제를 붙인다.

usage:
  python3 tools/quiz.py check          # 질문 · 보기 · 답 · 풀이 검사 (tools/check.py도 부른다)
  python3 tools/quiz.py add new.txt    # 직접 쓴 새 문제를 맨 뒤 번호로 붙인다
  python3 tools/quiz.py show N [M]     # N번(부터 M번까지)을 사람이 읽기 좋게
  python3 tools/quiz.py seen N [N …]   # 노트 글이 바뀐 문제를 다시 읽고 맞는 것을 확인했을 때
  python3 tools/quiz.py todo           # 아직 문제가 하나도 없는 노트

문제는 사람이 묻듯이 직접 쓴다. 노트 문장을 잘라 빈칸을 만들거나, 설명을 그대로 보여 주고 이름을 고르게 하지 않는다.
쓰는 규칙은 CLAUDE.md의 'Quiz questions'에 있다. new.txt는 문제마다 아래 모양이고, 문제 사이는 한 줄 비운다.

  =basics:살청|뜻|1                             근거가 되는 노트 | 항목 | 난이도 (끝에 |순 을 붙이면 보기를 섞지 않는다)
  ? 찻잎을 솥에 덖거나 찌는 '살청'은 왜 할까요?      질문 한 문장
  + 산화를 멈추려고                              정답
  - 카페인을 없애려고 = 덖거나 쪄도 카페인은 남는다.   틀린 보기 = 왜 아닌지 (노트 이름이면 까닭을 빼도 된다: 그 노트의 한 줄 설명이 나온다)
  ! 열을 가하면 산화를 일으키는 효소가 힘을 잃는다.   풀이 한두 문장

난이도: 1 생각해서 풀 수 있거나 널리 알려진 것 · 2 조금 알아야 푸는 것 · 3 드문 이름과 뒷이야기. 쉬운 것부터 나온다.
번호(id)는 한 번 정하면 바꾸거나 다시 쓰지 않는다. 문제를 빼려면 "closed": true로 남긴다(지난 기록에는 계속 나온다).
"""
import hashlib
import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUIZ = ROOT / "data" / "quiz.json"
NOTES = ROOT / "data" / "notes.json"
KINDS = ("types", "teas", "regions", "basics")
FIELDS = ["id", "level", "note", "item", "text", "options", "answer", "why", "more", "seen"]


def load_notes():
    """노트 이름표(kind:title) -> [(항목, 글)]. 한 줄 설명은 특징(개념은 뜻)"""
    src = json.loads(NOTES.read_text(encoding="utf-8"))
    return {kind + ":" + row[0]: [("뜻" if kind == "basics" else "특징", row[2])] + [tuple(d) for d in src["details"].get(kind, {}).get(row[0], [])]
            for kind in KINDS for row in src[kind]}


def item_text(notes, key, item):
    return next((text for label, text in notes.get(key, []) if label == item), None)


def load_quiz():
    return json.loads(QUIZ.read_text(encoding="utf-8"))


def save_quiz(data):
    """한 줄에 문제 하나"""
    rows = ",\n".join("  " + json.dumps(q, ensure_ascii=False) for q in data["questions"])
    QUIZ.write_text('{\n "questions": [\n' + rows + "\n ]\n}\n", encoding="utf-8")


def stamp(text):
    """질문을 쓸 때 본 노트 글의 도장. 글이 바뀌면 달라진다"""
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:8]


def closed(q):
    return bool(q.get("closed") or q.get("retired"))


def bare(text):
    return re.sub(r"[\s·.,?!'\"()~《》〈〉「」-]", "", str(text).lower())


def check_one(q, notes, titles):
    """지금 내는 문제 하나의 문제점 목록"""
    bad = []
    if list(q) != FIELDS:
        return ["칸이 다르다: %s" % ", ".join(q)]
    text, opts, answer = q["text"], q["options"], q["answer"]
    if not text.endswith("까요?") or text.count("?") != 1:
        bad.append("질문은 '~까요?'로 끝나는 한 문장이어야 한다")
    if not 10 <= len(text) <= 70:
        bad.append("질문은 10~70자 (%d자)" % len(text))
    if "____" in text:
        bad.append("빈칸 문제는 내지 않는다")
    if q["level"] not in (1, 2, 3):
        bad.append("난이도(level)는 1, 2, 3 가운데 하나다")
    if len(opts) != 4 or len({bare(o) for o in opts}) != 4:
        bad.append("보기는 서로 다른 4개여야 한다")
    if answer not in opts:
        bad.append("답이 보기 안에 없다")
    for o in opts:
        if len(o) > 26:
            bad.append("보기가 길다(26자까지): %s" % o)
        if bare(o) in bare(text):
            bad.append("질문에 보기가 그대로 들어 있다: %s" % o)
        if o != answer and not q["more"].get(o) and o not in titles:
            bad.append("왜 아닌지 적지 않은 보기: %s" % o)
    if not q["why"].endswith("다.") or not 12 <= len(q["why"]) <= 150:
        bad.append("풀이는 '~다.'로 끝나는 12~150자 글이어야 한다 (%d자)" % len(q["why"]))
    for o, t in q["more"].items():
        if o not in opts or o == answer:
            bad.append("까닭을 단 보기가 틀린 보기가 아니다: %s" % o)
        if not t.endswith("다."):
            bad.append("보기의 까닭은 '~다.'로 끝나야 한다: %s" % t)
    now = item_text(notes, q["note"], q["item"])
    if now is None:
        bad.append("근거 노트가 없다 (%s · %s)" % (q["note"], q["item"]))
    elif stamp(now) != q["seen"]:
        bad.append("근거 노트의 글이 바뀌었다. 문제가 아직 맞는지 읽고 'python3 tools/quiz.py seen %s' (%s · %s)" % (q["id"], q["note"], q["item"]))
    return bad


def check(verbose=True):
    notes, data = load_notes(), load_quiz()
    titles = {key.split(":", 1)[1] for key in notes}
    problems, ids, texts = [], set(), {}
    for q in data["questions"]:
        tag = "퀴즈 %s번" % q.get("id")
        if not isinstance(q.get("id"), int) or q["id"] < 1:
            problems.append("%s: 번호는 1 이상의 정수여야 한다" % tag)
        elif q["id"] in ids:
            problems.append("%s: 번호가 겹친다" % tag)
        ids.add(q.get("id"))
        if closed(q):
            continue
        problems += ["%s: %s" % (tag, p) for p in check_one(q, notes, titles)]
        key = bare(q.get("text"))
        if key in texts:
            problems.append("%s: %s번과 질문이 같다" % (tag, texts[key]))
        texts[key] = q.get("id")
    if verbose:
        live = [q for q in data["questions"] if not closed(q)]
        print("\n".join(problems) if problems else "quiz ok: 내는 문제 %d개 (난이도 1·2·3: %s), 더 내지 않는 문제 %d개, 다음 번호 %d" % (
            len(live), " · ".join(str(sum(q["level"] == n for q in live)) for n in (1, 2, 3)), len(data["questions"]) - len(live), max(ids, default=0) + 1))
    return problems


def read_new(path):
    """직접 쓴 글(new.txt) -> 문제 목록"""
    out = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        mark, rest = line[:1], line[1:].strip()
        if mark == "=":
            note, item, level, *keep = rest.split("|")
            out.append(dict(note=note, item=item, level=int(level), keep=bool(keep), text="", options=[], answer="", why="", more={}))
        elif mark == "?":
            out[-1]["text"] = rest
        elif mark == "+":
            out[-1]["options"].append(rest)
            out[-1]["answer"] = rest
        elif mark == "-":
            option, _, reason = rest.partition(" = ")
            out[-1]["options"].append(option)
            if reason:
                out[-1]["more"][option] = reason
        elif mark == "!":
            out[-1]["why"] = rest
        elif line.strip():
            sys.exit("알 수 없는 줄: %s" % line)
    return out


def add(path):
    notes, data = load_notes(), load_quiz()
    titles = {key.split(":", 1)[1] for key in notes}
    next_id = max([q["id"] for q in data["questions"]], default=0) + 1
    new, bad = [], []
    for x in read_new(path):
        n = next_id + len(new)
        if not x["keep"]:
            random.Random("ask:%d" % n).shuffle(x["options"])
        q = dict(x, id=n, seen=stamp(item_text(notes, x["note"], x["item"]) or ""))
        q = {k: q[k] for k in FIELDS}
        bad += ["'%s': %s" % (q["text"], p) for p in check_one(q, notes, titles)]
        new.append(q)
    if bad:
        print("\n".join(bad))
        sys.exit("넣지 않았다: 문제점 %d개" % len(bad))
    data["questions"] += new
    save_quiz(data)
    print("새 문제 %d개 (%d~%d번)" % (len(new), next_id, next_id + len(new) - 1))


def seen(ids):
    notes, data = load_notes(), load_quiz()
    for q in data["questions"]:
        if q["id"] in ids and not closed(q):
            q["seen"] = stamp(item_text(notes, q["note"], q["item"]) or "")
    save_quiz(data)


def show(q, notes):
    print("퀴즈 %d번%s · %s · %s" % (q["id"], " (더 내지 않음)" if closed(q) else " · 난이도 %d" % q["level"], q["note"], q["item"]))
    print("  " + (q.get("text") or q.get("ask", "")))
    for o in q["options"]:
        print("   %s %s%s" % ("✓" if o == q["answer"] else "·", o, " — " + q["more"][o] if o in q.get("more", {}) else ""))
    if q.get("why"):
        print("  풀이: " + q["why"])
    print("  노트: " + (item_text(notes, q["note"], q["item"]) or "없음"))


def main():
    args = sys.argv[1:]
    what = args[0] if args else "check"
    if what == "add" and len(args) == 2:
        add(args[1])
    elif what == "seen" and len(args) > 1:
        seen({int(n) for n in args[1:]})
    elif what == "show" and len(args) in (2, 3):
        notes, first, last = load_notes(), int(args[1]), int(args[-1])
        for q in load_quiz()["questions"]:
            if first <= q["id"] <= last:
                show(q, notes)
        return
    elif what == "todo":
        used = {q["note"] for q in load_quiz()["questions"] if not closed(q)}
        print("\n".join(k for k in load_notes() if k not in used) or "모든 노트에 문제가 있다")
        return
    elif what != "check":
        sys.exit(__doc__)
    if check():
        sys.exit(1)


if __name__ == "__main__":
    main()
