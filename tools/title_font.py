#!/usr/bin/env python3
"""제목 글꼴 다시 만들기.

화면 제목 · 날짜 · 묶음 이름은 고운바탕(Gowun Batang Bold, SIL OFL 1.1)으로 쓴다.
글꼴 전체는 무거우니 화면에 나오는 글자만 골라 index.html의 <style id="title-font"> 안에 넣는다.
사전에 새 묶음 이름이 생기거나 제목 글이 바뀌어 tools/check.py가 빠진 글자를 알려 주면 다시 돌린다.

  pip install fonttools brotli
  python3 tools/title_font.py
"""
import base64
import json
import re
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# 초록 바탕 위에 바로 놓이는 제목들. 묶음 이름(차 이름 · 산지)은 data/notes.json에서 읽는다
HEADINGS = (
    "나의 찻장 다 마신 차 기록 다류 차 이름 산지 개념 개종곳 년월일 "
    "오늘의 퀴즈 퀴즈 기록 정답률 분야별 정답률 많이 틀린 단원 지난 퀴즈 틀린 문제 문제 중 정답 불러오지 못했습니다 "
    "0123456789 ·,./%()"
)


def letters():
    notes = json.loads((ROOT / "data/notes.json").read_text(encoding="utf-8"))
    groups = "".join(row[4] for kind in ("teas", "regions") for row in notes[kind])
    return "".join(sorted(set(HEADINGS + groups)))


def main():
    from fontTools import subset
    from fontTools.merge import Merger

    text = letters()
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["npm", "pack", "--silent", "@fontsource/gowun-batang"], cwd=tmp, check=True, stdout=subprocess.DEVNULL)
        with tarfile.open(next(Path(tmp).glob("*.tgz"))) as tar:
            for part in ("korean", "latin"):
                name = f"gowun-batang-{part}-700-normal.woff2"
                (Path(tmp) / name).write_bytes(tar.extractfile("package/files/" + name).read())
        parts = []
        # 한글은 korean 파일, 숫자와 부호는 latin 파일에 있다
        for part, chosen in (("korean", [c for c in text if "가" <= c <= "힣"]), ("latin", [c for c in text if not "가" <= c <= "힣"])):
            out = Path(tmp) / f"{part}.ttf"
            subset.main([str(Path(tmp) / f"gowun-batang-{part}-700-normal.woff2"), "--text=" + "".join(chosen),
                         "--layout-features=", "--no-hinting", "--desubroutinize", f"--output-file={out}"])
            parts.append(str(out))
        font = Merger().merge(parts)
        font.flavor = "woff2"
        path = Path(tmp) / "title.woff2"
        font.save(path)
        missing = [c for c in text if ord(c) not in font.getBestCmap()]
        if missing:
            sys.exit("글꼴에 없는 글자: " + "".join(missing))
        data = base64.b64encode(path.read_bytes()).decode()
    page = ROOT / "index.html"
    html = page.read_text(encoding="utf-8")
    style = (
        '<style id="title-font">\n'
        "/* 제목 글꼴: 고운바탕(Gowun Batang Bold, SIL OFL 1.1). 아래 글자만 들어 있다. 다시 만들기: python3 tools/title_font.py */\n"
        "/* 글자:" + text + " */\n"
        '@font-face { font-family: "Tearoom Title"; font-weight: 700; src: url(data:font/woff2;base64,' + data + ') format("woff2"); }\n'
        "    </style>"
    )
    html, n = re.subn(r'<style id="title-font">.*?</style>', lambda _: style, html, flags=re.S)
    if n != 1:
        sys.exit('index.html에 <style id="title-font">가 없습니다')
    page.write_text(html, encoding="utf-8")
    print(f"글자 {len(text)}개, {len(data) // 1024}KB")


if __name__ == "__main__":
    main()
