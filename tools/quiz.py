#!/usr/bin/env python3
"""오늘의 퀴즈 문제(data/quiz.json)를 검사하고, 새 노트에서 문제를 만든다.

usage:
  python3 tools/quiz.py check        # 문제마다 노트가 있는지, 답이 하나로 정해지는지, 번호가 겹치지 않는지
  python3 tools/quiz.py add          # 아직 문제로 쓰지 않은 노트 글에서 새 문제를 만들어 다음 번호로 붙인다
  python3 tools/quiz.py show N [M]   # N번(부터 M번까지) 문제를 사람이 읽기 좋게 보여 준다
  python3 tools/quiz.py seen N [M]   # 노트 글이 바뀐 뒤 질문을 다시 읽고 맞다고 확인한 문제를 표시한다

문제 하나는 {id, type, note, item, ask, seen, kind, answer, options}:
- ask: 화면에 나오는 질문. 사람이 직접 쓴다(add는 비워 둔다). 어떤 대상인지 한두 문장으로 설명하고, 무엇을 고르는지 마지막 문장에서 묻는다.
- seen: ask를 쓸 때 읽은 노트 글의 표시. 노트 글이 바뀌면 check가 알려 주고, 질문이 아직 맞는지 읽은 뒤 seen으로 새로 찍는다.
노트의 원래 글은 quiz.json에 베껴 두지 않는다. 답을 고른 뒤의 풀이에 나오며, 화면과 이 파일이 notes.json에서 그때그때 읽는다.
- which(어느 노트): note의 item 글이 어느 다류 · 차 이름 · 산지 · 개념의 이야기인지 4개 중에서 고른다.
- blank(빈칸): note의 item 글에 나오는 다른 노트의 이름(answer) 하나를 4개 중에서 고른다.
  틀린 보기는 답과 같은 갈래 · 같은 묶음의 노트이고, 문제를 낸 노트의 글에 한 번도 나오지 않는 이름만 쓴다.
  뒤에 조사가 붙으면 네 보기의 받침이 같아야 한다.
- kind는 보기들의 갈래. 답과 뜻이 겹치는 이름(SAME, INSIDE)은 틀린 보기로 쓰지 않는다.
번호(id)는 한 번 정하면 바꾸거나 다시 쓰지 않는다. 문제를 빼려면 지우지 말고 "retired": true로 남긴다.
"skip"은 읽어 보고 문제를 내지 않기로 한 노트다. add는 문제가 하나도 없고 skip에도 없는 노트에서만 새 문제를 만든다.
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
BLANK = "____"
KIND_LABEL = {"types": "다류", "teas": "차 이름", "regions": "산지", "basics": "개념"}
FIELDS = ["id", "type", "note", "item", "ask", "seen", "kind", "answer", "options"]
ASK_LEN = (50, 180)  # 질문의 길이. 짧으면 무엇을 묻는지 모르고, 길면 읽기 힘들다
ANSWER_MAX = 4  # add가 한 낱말을 빈칸의 답으로 쓰는 횟수. 다류는 열 개뿐이라 조금 더 쓴다
ANSWER_MAX_TYPES = 14

# 서로 뜻이 겹치거나 같은 설명이 통하는 이름: 하나가 답이면 나머지는 보기로 쓰지 않는다
SAME = [
    {"이무", "의방", "망지", "혁등", "만전"}, {"복정", "정화"}, {"복정", "하포"}, {"대우령", "리산"}, {"우지", "와즈카"},
    {"교쿠로", "말차", "가부세차"}, {"반차", "호지차", "구키차"}, {"수미", "공미"}, {"동방미인", "귀비 우롱"},
    {"동정 우롱", "귀비 우롱"}, {"동정 우롱", "고산차"}, {"정산소종", "금준미"},
    {"소엽종", "재래종"}, {"고수차", "단주"}, {"대엽종", "고수차"}, {"청심오룡", "청심대유"},
    {"살청", "쇄청과 홍청"}, {"위조", "산화와 발효"}, {"악퇴", "산화와 발효"}, {"홍배", "쇄청과 홍청"},
    {"채엽", "개면채"}, {"채엽", "명전과 우전"}, {"유념", "포유"},
    {"후운", "회감"}, {"후운", "암운"}, {"후운", "관음운"}, {"카테킨", "테아플라빈과 테아루비긴"},
    {"백자", "본차이나"}, {"백자", "마이센"}, {"백자", "경덕진"}, {"거름망", "표일배"}, {"명전과 우전", "플러시"},
    {"가마이리차", "다마료쿠차"}, {"센차", "일본 신차"}, {"청태전", "뇌원차"}, {"잭살차", "한국 발효차"}, {"곽산황아", "황대차"},
    {"철관음", "본산과 모해"}, {"황금계", "본산과 모해"}, {"천량차", "흑전차와 화전차"}, {"복전차", "흑전차와 화전차"}, {"카화", "눈 차이"}, {"국화차", "캐모마일"},
    {"보리차", "옥수수차", "메밀차", "둥굴레차"}, {"공도배", "숙우"}, {"차반", "호승"}, {"다관", "자사호"}, {"다관", "티포트"}, {"다관", "규스"},
    {"고간", "고수차", "국유림차"}, {"고간", "단주"}, {"88청병", "숫자차"}, {"진향", "장향"},
]
# 큰 이름: 그 안에 드는 이름들. 큰 이름과 그 안의 이름은 답과 보기로 같이 쓰지 않는다
INSIDE = {
    "흑차": ["숙차"],
    "무이암차": ["대홍포", "육계", "수선", "철라한", "백계관", "수금귀"],
    "봉황단총": ["밀란향", "압시향"],
    "밀크티": ["홍콩식 밀크티", "버블티", "차옌", "테 타릭", "마살라 짜이", "수테차이", "동프리슬란트 차", "눈 차이"],
    "서쌍판납": ["맹해", "노반장", "노만아", "포랑산", "남나산", "하개", "이무", "의방", "망지", "혁등", "만전", "유락",
              "대칠수", "마흑", "낙수동", "괄풍채", "정가채", "박하당", "맹송", "파달"],
    "맹해": ["노반장", "노만아", "포랑산", "남나산", "하개", "맹송", "파달"],
    "이무": ["대칠수", "마흑", "낙수동", "괄풍채", "정가채", "박하당"],
    "포랑산": ["노반장", "노만아"],
    "임창": ["빙도", "석귀", "봉경", "맹고"],
    "맹고": ["빙도"],
    "보이시": ["경매산", "경곡", "곤록산", "천가채"],
    "한국 떡차": ["청태전", "뇌원차"],
    "무이산": ["동목관"],
    "아안": ["몽정산"],
    "스리랑카": ["누와라엘리야", "우바", "딤불라", "캔디", "루후나", "우다 푸셀라와", "사바라가무와"],
    "차나무": ["소엽종", "대엽종", "재래종", "대백차", "청심오룡", "청심대유", "사계춘", "금훤", "취옥", "홍옥", "야부키타", "베니후키", "용정 43호", "사에미도리와 오쿠미도리"],
    "우림 방법": ["조주 공부차", "상투법", "냉침", "끓여 마시기", "점다"],
    "다완": ["이도다완", "라쿠야키", "흑유 찻잔"],
    "찻잔": ["문향배", "흑유 찻잔"],
}
# 같은 묶음 안에서도 서로 견줄 만한 것끼리: add가 보기를 여기서 먼저 고른다
CLOSE = [
    {"소엽종", "대엽종", "재래종", "대백차"}, {"청심오룡", "청심대유", "사계춘", "금훤", "취옥", "홍옥"},
    {"위조", "주청", "살청", "유념", "포유", "민황", "악퇴", "긴압", "홍배", "병배", "음화", "훈연"},
    {"야부키타", "베니후키", "사에미도리와 오쿠미도리"}, {"재래종", "대백차", "용정 43호"},
    {"CTC", "정통 제법", "홍차 등급", "플러시"}, {"가바차", "디카페인", "음화", "차광 재배"},
    {"회감", "생진", "후운", "삽미", "감칠맛", "바디감", "내포성", "차기"},
    {"암운", "관음운", "진향", "호향", "몰트 향", "머스캣 향", "청향과 농향", "밀향", "조향", "장향"},
    {"카테킨", "테아닌", "카페인", "테아플라빈과 테아루비긴"}, {"수색", "엽저", "크림 다운", "골든 링"},
    {"세차", "상투법", "냉침", "끓여 마시기", "점다", "조주 공부차"},
    {"자사호", "규스", "티포트", "사모바르", "철병", "개완", "표일배", "다관"},
    {"다완", "이도다완", "라쿠야키", "흑유 찻잔", "문향배", "찻잔"},
    {"청자", "백자", "청화백자", "분청사기", "본차이나", "마이센", "경덕진"},
    {"차반", "차총", "거름망", "공도배", "티캐디", "티코지", "차선", "보이차 칼", "차 도구", "숙우", "퇴수기", "호승", "차하"},
    {"호급차", "인급차", "숫자차", "88청병"}, {"타차", "전차", "칠자병차", "황편", "용주", "노차두"}, {"차마고도", "공차와 보이부", "보이차 열풍", "만리차로"},
    {"고간", "국유림차", "등조차", "고수차", "단주"},
    {"신농", "에이사이", "센노 리큐", "다산 정약용", "캐서린 브라간자", "로버트 포춘", "제임스 테일러", "토머스 립턴"},
    {"육우와 다경", "이목과 다부", "초의와 동다송", "칠완다가"}, {"투다", "다례", "얌차", "일본 다도", "애프터눈 티", "튀르키예 차 문화", "러시아 차 문화"},
    {"보스턴 차 사건", "아편 전쟁", "잎차의 시대"}, {"끽다거", "이치고이치에", "다례", "투다"}, {"세계중요농업유산", "세계 차의 날", "중국 10대 명차", "세계 3대 홍차"},
    {"위타드", "트와이닝스", "포트넘 앤 메이슨", "요크셔티"}, {"다만 프레르", "마리아주 프레르", "쿠스미"}, {"중차", "장일원", "오설록", "루피시아"},
    {"유자차", "대추차", "생강차", "쌍화차", "국화차"}, {"루이보스", "마테", "캐모마일", "페퍼민트", "히비스커스"},
    {"대칠수", "마흑", "낙수동", "괄풍채", "정가채", "박하당"}, {"맹송", "파달", "하개", "남나산", "포랑산"}, {"경곡", "곤록산", "천가채", "경매산"},
]
# 묶음이 작아 보기가 모자라면 이 묶음에서 채운다
NEXT_GROUP = {
    "황차": ["백차", "중국 녹차"], "한국 차": ["일본 차"], "백차": ["중국 녹차"], "흑차": ["중국 녹차"],
    "대용차": ["세계의 차"], "한국": ["일본"], "인도": ["스리랑카", "그 밖의 나라"], "스리랑카": ["인도"], "보관": ["보이차"],
    "중국 복건 · 광동": ["중국 절강 · 강소 · 안휘"], "중국 절강 · 강소 · 안휘": ["중국 내륙"], "중국 내륙": ["중국 절강 · 강소 · 안휘"],
}
# 차 종류를 이르는 흔한 말은 이름에 들어 있어도 답을 알려 주지 않는다
PLAIN = {"녹차", "백차", "황차", "우롱", "홍차", "흑차", "생차", "숙차", "밀크", "크티", "차산", "대만", "중국", "일본"}

# 빈칸 뒤의 조사. 앞 글자의 받침에 따라 달라지는 것과 아닌 것
JONG_YES = ["이라고도", "이라고", "이라는", "이라", "이란", "이나", "이며", "이고", "이다", "이었다", "이자", "은", "이", "을", "과"]
JONG_NO = ["라고도", "라고", "라는", "라", "란", "나", "며", "고", "다", "였다", "자", "는", "가", "를", "와"]
JONG_ANY = ["에서는", "에서도", "에서", "에는", "에도", "에", "의", "도", "만", "부터", "까지", "처럼", "보다", "마다", "인", "뿐", "만큼"]
RO = ["으로는", "으로도", "으로", "로는", "로도", "로"]
LETTER = re.compile(r"[가-힣A-Za-z0-9]")


def load_notes():
    src = json.loads(NOTES.read_text(encoding="utf-8"))
    notes = {}
    for kind in KIND_LABEL:
        for title, sub, summary, aliases, group in src[kind]:
            items = [("뜻" if kind == "basics" else "특징", summary)] if summary else []
            items += [(label, text) for label, text in src.get("details", {}).get(kind, {}).get(title, [])]
            notes[kind + ":" + title] = dict(key=kind + ":" + title, kind=kind, title=title, sub=sub, summary=summary, aliases=list(aliases), group=group, items=items)
    return notes


def item_text(notes, key, item):
    note = notes.get(key)
    return next((text for label, text in note["items"] if label == item), None) if note else None


def stamp(text):
    """질문을 쓸 때 읽은 노트 글의 표시. 글이 한 글자라도 바뀌면 달라진다"""
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:8]


def names(note):
    out = [note["title"]] + note["aliases"] + [s.strip() for s in note["sub"].split("·")]
    return [n for n in dict.fromkeys(out) if len(n) >= 2]


def full_text(note):
    return " ".join(text for _, text in note["items"])


def overlap(a, b):
    """두 이름이 한 문제에서 답과 틀린 보기로 같이 나오면 안 되는지"""
    return (a in b or b in a or any(a in s and b in s for s in SAME)
            or b in INSIDE.get(a, []) or a in INSIDE.get(b, []))


def jong(name):
    """마지막 글자의 받침: 0 없음, 1 있음, 2 ㄹ. 한글이 아니면 None"""
    code = ord(name[-1]) - 0xAC00
    if code < 0 or code > 11171:
        return None
    return 0 if code % 28 == 0 else 2 if code % 28 == 8 else 1


def particle(after):
    """빈칸 바로 뒤의 조사. (글, 받침 규칙) — 규칙은 yes · no · ro · euro · any, 조사가 없으면 ("", "any"), 낱말이 이어지면 None"""
    if not after or not LETTER.match(after[0]):
        return "", "any"
    rules = [(w, "yes") for w in JONG_YES] + [(w, "no") for w in JONG_NO] + [(w, "any") for w in JONG_ANY]
    rules += [(w, "euro" if w.startswith("으") else "ro") for w in RO]
    for w, rule in sorted(rules, key=lambda r: -len(r[0])):
        if after.startswith(w) and not LETTER.match(after[len(w):len(w) + 1] or " "):
            return w, rule
    return None


def fits(name, rule):
    j = jong(name)
    if rule == "any":
        return True
    if j is None:
        return False
    return {"yes": j > 0, "no": j == 0, "ro": j in (0, 2), "euro": j == 1}[rule]


def places(name, text):
    """글에서 이름이 한 낱말로 나오는 자리"""
    out = []
    for m in re.finditer(re.escape(name), text):
        if m.start() and LETTER.match(text[m.start() - 1]):
            continue
        if particle(text[m.end():]) is not None:
            out.append(m.start())
    return out


def hint(title, text, others):
    """글이 답 이름의 일부를 미리 말해 버리는지 (안길백차 ← '안길에서 나는'). 다른 보기에도 들어 있는 말은 괜찮다"""
    bits = {w[i:i + 2] for w in re.split(r"[\s·]+", title) for i in range(len(w) - 1)}
    return sorted(b for b in bits if b in text and b not in PLAIN and not all(b in o for o in others))


def load_quiz():
    if not QUIZ.exists():
        return {"questions": [], "skip": []}
    return json.loads(QUIZ.read_text(encoding="utf-8"))


def save_quiz(data):
    line = lambda o: json.dumps(o, ensure_ascii=False, separators=(", ", ": "))
    QUIZ.write_text('{\n "questions": [\n  ' + ",\n  ".join(line(q) for q in data["questions"])
                    + '\n ],\n "skip": [\n  ' + ",\n  ".join(line(s) for s in data.get("skip", [])) + "\n ]\n}\n", encoding="utf-8")


# ---------------------------------------------------------------- check
def wrong_with(notes, q):
    """문제 하나가 지금의 노트로 답이 하나인 문제가 되는지. 잘못된 점의 목록"""
    out = []
    if list(q) != [f for f in FIELDS + ["retired"] if f in q] or any(f not in q for f in FIELDS):
        return ["칸은 차례대로 %s" % " · ".join(FIELDS)]
    text = item_text(notes, q["note"], q["item"])
    if text is None:
        return ["문제를 낸 노트 항목이 없다 (%s · %s)" % (q["note"], q["item"])]
    src, opts, answer = notes[q["note"]], q["options"], q["answer"]
    ask = q["ask"]
    if not ask:
        out.append("질문(ask)이 비었다. 대상을 한두 문장으로 설명하고 무엇을 고르는지 묻는다")
    else:
        if not ASK_LEN[0] <= len(ask) <= ASK_LEN[1] or not ask.endswith("?") or ". " not in ask:
            out.append("질문은 설명 한두 문장과 물음표로 끝나는 물음 하나로 쓴다 (%d~%d자)" % ASK_LEN)
        if answer in ask:
            out.append("질문에 답이 들어 있다")
        if q["seen"] != stamp(text):
            out.append("질문을 쓴 뒤 노트 글이 바뀌었다. show로 읽고 질문이 맞으면 seen %s" % q["id"])
    if len(opts) != 4 or len(set(opts)) != 4:
        out.append("보기는 서로 다른 4개여야 한다")
    if answer not in opts:
        out.append("답이 보기 안에 없다")
    missing = [o for o in opts if q["kind"] + ":" + o not in notes]
    if missing:
        return out + ["보기의 노트가 없다: %s" % ", ".join(missing)]
    wrong = [o for o in opts if o != answer]
    for o in wrong:
        if overlap(answer, o):
            out.append("틀린 보기가 답과 뜻이 겹친다: %s" % o)
    if q["type"] == "which":
        if q["note"] != q["kind"] + ":" + answer:
            out.append("답이 문제를 낸 노트가 아니다")
        if answer in text:
            out.append("문제 글에 답이 들어 있다")
        for o in wrong:
            if any(n in text for n in names(notes[q["kind"] + ":" + o])):
                out.append("틀린 보기의 이름이 문제 글에 들어 있다: %s" % o)
    elif q["type"] == "blank":
        spots = places(answer, text)
        if len(spots) != 1 or text.count(answer) != 1:
            return out + ["노트 글에 답이 한 번만 나와야 한다: %s" % answer]
        rule = particle(text[spots[0] + len(answer):])[1]
        if src["title"] in wrong:
            out.append("문제를 낸 노트가 보기에 들어 있다: %s" % src["title"])
        for o in wrong:
            if any(n in full_text(src) for n in names(notes[q["kind"] + ":" + o])):
                out.append("틀린 보기가 문제를 낸 노트 글에 나온다(답이 둘이 될 수 있다): %s" % o)
            if not fits(o, rule):
                out.append("보기 뒤에 조사가 맞지 않는다: %s" % o)
    else:
        out.append("종류(type)는 which 또는 blank")
    return out


def check(verbose=True):
    notes = load_notes()
    data = load_quiz()
    problems, seen, used = [], set(), set()
    problems += ["skip: 노트가 없다 (%s)" % key for key in data.get("skip", []) if key not in notes]
    for q in data.get("questions", []):
        qid = q.get("id")
        tag = "퀴즈 %s번" % qid
        if not isinstance(qid, int) or qid < 1:
            problems.append("%s: 번호는 1 이상의 정수여야 한다" % tag)
        elif qid in seen:
            problems.append("%s: 번호가 겹친다" % tag)
        seen.add(qid)
        if q.get("retired"):
            continue
        problems += ["%s: %s" % (tag, w) for w in wrong_with(notes, q)]
        spot = (q.get("type"), q.get("note"), q.get("item"), q.get("answer"))
        if spot in used:
            problems.append("%s: 같은 글로 만든 문제가 또 있다" % tag)
        used.add(spot)
    if verbose:
        if problems:
            print("\n".join(problems))
        else:
            live = [q for q in data["questions"] if not q.get("retired")]
            print("quiz ok: %d문제 (어느 노트 %d · 빈칸 %d), 다음 번호 %d" % (
                len(live), sum(q["type"] == "which" for q in live), sum(q["type"] == "blank" for q in live), max(seen | {0}) + 1))
    return problems


# ---------------------------------------------------------------- make
def pick_wrong(notes, answer, text, rng, rule="any", src=None):
    """틀린 보기 셋: 견줄 만한 것(CLOSE), 같은 묶음, 이웃 묶음 차례로. 문제를 낸 노트(src)는 보기로 쓰지 않는다"""
    def usable(n):
        return (n["kind"] == answer["kind"] and n["key"] not in (answer["key"], src and src["key"]) and not overlap(answer["title"], n["title"])
                and not any(x in text for x in names(n)) and fits(n["title"], rule))
    near = set().union(*(s for s in CLOSE if answer["title"] in s))
    picked = []
    for group in [None, answer["group"]] + NEXT_GROUP.get(answer["group"], []):
        pool = [n for n in notes.values() if usable(n) and n not in picked and (n["title"] in near if group is None else n["group"] == group)]
        rng.shuffle(pool)
        picked += pool[:3 - len(picked)]
        if len(picked) == 3:
            return [n["title"] for n in picked]
    return None


def question(kind, note, item, answer, wrong, type_, rng):
    options = [answer] + wrong
    rng.shuffle(options)
    text = next(t for label, t in note["items"] if label == item)
    return {"type": type_, "note": note["key"], "item": item, "ask": "", "seen": stamp(text), "kind": kind, "answer": answer, "options": options}


def make_which(notes, note):
    rng = random.Random("which:" + note["key"])
    if not note["items"]:
        return None
    item, text = note["items"][0]
    if note["title"] in text:
        return None
    wrong = pick_wrong(notes, note, text, rng)
    if not wrong or hint(note["title"], text, wrong):
        return None
    return question(note["kind"], note, item, note["title"], wrong, "which", rng)


def make_blank(notes, src, item, text, taken):
    """글에 나오는 다른 노트 이름 가운데 아직 답으로 덜 쓴 것 하나를 비운다"""
    rng = random.Random("blank:" + src["key"] + ":" + item)
    found = []
    for n in notes.values():
        if n["key"] == src["key"] or len(n["title"]) < 2 or n["title"] in src["title"] or text.count(n["title"]) != 1:
            continue
        spots = places(n["title"], text)
        limit = ANSWER_MAX_TYPES if n["kind"] == "types" else ANSWER_MAX
        if len(spots) == 1 and taken.get(n["title"], 0) < limit and not any(a in text for a in n["aliases"] if len(a) >= 2):
            found.append((taken.get(n["title"], 0), n["kind"] == "types", spots[0], n))
    for _, _, spot, n in sorted(found, key=lambda f: f[:3]):
        rule = particle(text[spot + len(n["title"]):])[1]
        wrong = pick_wrong(notes, n, full_text(src), rng, rule, src)
        if wrong:
            return question(n["kind"], src, item, n["title"], wrong, "blank", rng)
    return None


def add():
    notes = load_notes()
    data = load_quiz()
    qs = data["questions"]
    done = {q["note"] for q in qs} | set(data.get("skip", []))
    taken = {}
    for q in qs:
        if q["type"] == "blank":
            taken[q["answer"]] = taken.get(q["answer"], 0) + 1
    which, blank = [], []
    for note in notes.values():
        if note["key"] in done:
            continue
        q = make_which(notes, note)
        if q:
            which.append(q)
        for item, text in note["items"]:
            q = make_blank(notes, note, item, text, taken)
            if q:
                taken[q["answer"]] = taken.get(q["answer"], 0) + 1
                blank.append(q)
    first = len(qs)
    number(qs, which, blank)
    save_quiz(data)
    print("새 문제 %d개. show로 하나씩 읽고 질문(ask)을 써 넣는다. 답이 둘이 될 수 있거나 어색한 것은 보기를 바꾸거나 뺀다."
          " 문제를 모두 뺀 노트는 skip에 적는다" % (len(qs) - first))


def number(qs, which, blank):
    """두 종류와 여러 갈래가 고루 섞이게 번갈아 다음 번호로 붙인다"""
    rng = random.Random("order")
    rng.shuffle(which)
    rng.shuffle(blank)
    next_id = max([q["id"] for q in qs] + [0]) + 1
    while which or blank:
        for pile in (which, blank):
            if pile:
                qs.append({"id": next_id, **pile.pop()})
                next_id += 1


def show(first, last):
    notes = load_notes()
    for q in load_quiz()["questions"]:
        if first <= q["id"] <= last:
            text = item_text(notes, q["note"], q["item"]) or ""
            print("퀴즈 %d번 (%s) %s · %s%s" % (q["id"], q["type"], q["note"], q["item"], " · 뺀 문제" if q.get("retired") else ""))
            print("  질문: " + (q.get("ask") or "(없음)"))
            bits = hint(q["answer"], q.get("ask") or "", [o for o in q["options"] if o != q["answer"]])
            if bits:
                print("  ! 질문에 답의 글자가 비친다: " + ", ".join(bits))
            print("  노트: " + (text.replace(q["answer"], BLANK, 1) if q["type"] == "blank" else text))
            for o in q["options"]:
                note = notes.get(q["kind"] + ":" + o, {})
                print("  %s %s — %s" % ("✓" if o == q["answer"] else "✗", o, note.get("summary", "노트 없음")))


def seen(first, last):
    notes = load_notes()
    data = load_quiz()
    for q in data["questions"]:
        text = item_text(notes, q["note"], q["item"])
        if first <= q["id"] <= last and text:
            q["seen"] = stamp(text)
    save_quiz(data)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "check":
        sys.exit(1 if check() else 0)
    elif cmd == "add":
        add()
        sys.exit(1 if check() else 0)
    elif cmd == "show" and len(sys.argv) > 2:
        show(int(sys.argv[2]), int(sys.argv[-1]))
    elif cmd == "seen" and len(sys.argv) > 2:
        seen(int(sys.argv[2]), int(sys.argv[-1]))
        sys.exit(1 if check() else 0)
    else:
        sys.exit(__doc__.strip())
