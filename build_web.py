# -*- coding: utf-8 -*-
"""초2 핵심 어휘 60일 완성 · 복습 퀴즈 — 독립 웹페이지(GitHub Pages) 생성기.

`vocab_book_g2/book_data.py`의 확정 데이터(DAY 60일 · 300개 항목/본문 375개 + 비슷 배지 50개 ·
비슷/반대 배지 · 초2 전용 3지선다(①②③) 2 + O/X 1 = 180문항)를 읽어
`web_vocab_g2/web_src.html` 템플릿에 심고 `web_vocab_g2/index.html`로 내보낸다.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "vocab_book_g2"))

import book_data  # noqa: E402

DAYS = book_data.DAYS

# 홈 하단 2단 링크 주소. KMONG_URL 은 승인 후 주소를 채우면 구매 버튼이 자동으로 표시된다(빈 값이면 숨김).
BLOG_URL = "https://blog.naver.com/narcoticsh"
BLOG_LABEL = "📖 PDF 학습 자료실"
VIDEO_URL = "https://www.youtube.com/@sulsul_hanja"
VIDEO_LABEL = "▶ 영상 보기"
KMONG_URL = "https://kmong.com/@술술풀리는한자"
KMONG_LABEL = "🛒 PDF 교재 구매"

PART_META = {
    1: {"title": "학교 · 집 · 우리 동네", "range": "Day 01–15"},
    2: {"title": "움직임 · 기분 · 꾸밈말", "range": "Day 16–30"},
    3: {"title": "반대말 짝 75쌍", "range": "Day 31–45"},
    4: {"title": "소리 · 모양 흉내 말", "range": "Day 46–60"},
}


def _parts(day):
    """Day 항목의 개별 표기와 항목 인덱스: [(idx, '표기'), ...]
    Part 3의 ‘부드럽다 ↔ 딱딱하다’처럼 두 낱말이 한 항목인 경우도 나눠서 담는다."""
    out = []
    for i, w in enumerate(day["words"]):
        s = w["word"]
        if " ↔ " in s:
            out += [(i, p.strip()) for p in s.split(" ↔ ")]
        elif " / " in s:
            out += [(i, p.strip()) for p in s.split(" / ")]
        else:
            out.append((i, s))
    return out


def _part_index(day, text):
    for i, p in _parts(day):
        if p == text:
            return i
    return -1


def _ox_word_index(day, stem):
    """O/X 문항이 겨냥한 항목: ‘낱말’은 … (O/X) 형태의 인용 낱말로 찾는다."""
    m = re.match(r"^\s*‘(.+?)’", stem)
    if m:
        idx = _part_index(day, m.group(1).strip())
        if idx >= 0:
            return idx
    # 예외 형태가 생기면 지문에 나오는 낱말(긴 표기 우선)로 찾는다.
    hits = []
    for i, p in _parts(day):
        pos = stem.find(p)
        if pos >= 0:
            hits.append((pos, -len(p), i))
    if hits:
        hits.sort()
        return hits[0][2]
    return 0


def slim():
    out = []
    for d in DAYS:
        words = []
        for w in d["words"]:
            item = {"w": w["word"], "m": w["mean"], "e": w["ex"]}
            if w.get("hanja"):
                item["h"] = w["hanja"]
            if w.get("hint"):
                item["n"] = w["hint"]
            if w.get("tag"):
                item["tag"] = [w["tag"]["kind"], w["tag"]["word"]]
            words.append(item)

        quiz = []
        for q in d["quiz"]:
            if q["type"] == "mc":
                key = q["key"]
                wi = _part_index(d, key)
                assert wi >= 0, (d["day"], key)
                assert q["choices"][q["ans"] - 1] == q["ans_text"]
                quiz.append({
                    "k": "mc", "s": q["q"], "o": q["choices"], "a": q["ans"] - 1,
                    "b": key, "wi": wi, "f": q.get("form", "def"),
                })
            else:
                stem = q["q"]
                wi = _ox_word_index(d, stem)
                quiz.append({
                    "k": "ox", "s": stem, "a": 0 if q["ans"] == "O" else 1,
                    "wi": wi, "fx": -1,
                })
        out.append({
            "day": d["day"], "part": d["part"], "theme": d["theme"],
            "words": words, "q": quiz, "tip": d["tip"],
        })
    return out


def check(data):
    assert len(data) == 60
    n_words = n_q = n_tag = 0
    mc = ox = 0
    for i, d in enumerate(data, 1):
        assert d["day"] == i and d["part"] == (1 if i <= 15 else 2 if i <= 30 else 3 if i <= 45 else 4)
        assert d["theme"] == book_data.DAYS[i - 1]["theme"]
        assert len(d["words"]) == 5 and len(d["q"]) == 3
        n_words += len(d["words"])
        for w in d["words"]:
            assert w["w"] and w["m"] and w["e"]
            if "tag" in w:
                n_tag += 1
                assert w["tag"][0] in ("비슷", "반대") and w["tag"][1]
        for q in d["q"]:
            n_q += 1
            assert 0 <= q["wi"] <= 4, (i, q)
            if q["k"] == "mc":
                mc += 1
                # 초2 전용: 3지선다(①②③)만 사용한다.
                assert len(q["o"]) == 3 and len(set(q["o"])) == 3 and 0 <= q["a"] <= 2
                assert q["b"]
                assert q["f"] in ("def", "sent", "slot")
                if q["f"] == "sent":
                    assert q["b"] != q["o"][q["a"]]      # 기본형과 활용형이 다르다
                    assert all(c.endswith("요") for c in q["o"])
                else:
                    assert q["b"] == q["o"][q["a"]]
                assert q["s"]
            else:
                ox += 1
                assert q["a"] in (0, 1) and q["fx"] == -1
                assert q["s"].endswith("(O/X)")
            assert "겨울방학" not in q["s"]
        assert "겨울방학" not in d["tip"] and "겨울방학" not in d["theme"]
        assert "겨울방학" not in d["theme"]
    assert n_words == 300 and n_q == 180 and mc == 120 and ox == 60
    for k, meta in PART_META.items():
        assert meta["title"] == book_data.PART_INFO[k]["title"], (k, meta["title"], book_data.PART_INFO[k]["title"])
    print(f"OK: days=60 items={n_words} quiz={n_q} (mc3={mc}, ox={ox}) tags={n_tag}")
    return n_words, n_q


def main():
    book_data.validate(verbose=False)
    data = slim()
    check(data)

    days_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    parts_json = json.dumps(PART_META, ensure_ascii=False, separators=(",", ":"))
    days_json = days_json.replace("</", "<\\/")

    src_path = os.path.join(HERE, "web_src.html")
    with open(src_path, "r", encoding="utf-8") as f:
        html = f.read()
    assert "__DAYS_JSON__" in html and "__PARTS_JSON__" in html
    assert html.count("__BLOG_URL__") == 1, html.count("__BLOG_URL__")
    assert html.count("__VIDEO_URL__") == 1, html.count("__VIDEO_URL__")
    assert html.count("__KMONG_URL__") == 1, html.count("__KMONG_URL__")
    html = (html.replace("__DAYS_JSON__", days_json).replace("__PARTS_JSON__", parts_json)
                .replace("__BLOG_URL__", BLOG_URL)
                .replace("__VIDEO_URL__", VIDEO_URL)
                .replace("__KMONG_URL__", KMONG_URL))

    assert "겨울방학" not in html
    assert "__BLOG_URL__" not in html and "__VIDEO_URL__" not in html and "__KMONG_URL__" not in html
    # 학년별 localStorage 키 분리 확인
    assert "sulsul_vocab_g2_state_v1" in html
    assert "sulsul_vocab_g5" not in html
    # 외부 링크/리소스는 홈 하단 2단 링크(블로그·유튜브·크몽)만 허용한다.
    ext = re.findall(r'(?:src|href)\s*=\s*["\']((?:https?:)?//[^"\']*)["\']', html)
    bad = [u for u in ext if u not in (BLOG_URL, VIDEO_URL, KMONG_URL)]
    assert not bad, bad
    assert html.count(BLOG_URL) == 1, html.count(BLOG_URL)
    assert html.count(VIDEO_URL) == 1, html.count(VIDEO_URL)
    assert BLOG_LABEL in html and VIDEO_LABEL in html and KMONG_LABEL in html
    assert ("href=\"' + BLOG_URL + '\" target=\"_blank\" rel=\"noopener noreferrer\">" + BLOG_LABEL) in html
    assert ("href=\"' + VIDEO_URL + '\" target=\"_blank\" rel=\"noopener noreferrer\">" + VIDEO_LABEL) in html
    assert ("id=\"kmong-link\"" in html) and ('rel=\"noopener noreferrer\">' + KMONG_LABEL) in html
    assert ("const BLOG_URL = '" + BLOG_URL + "';") in html
    assert ("const VIDEO_URL = '" + VIDEO_URL + "';") in html
    assert ("const KMONG_URL = '" + KMONG_URL + "';") in html

    out_path = os.path.join(HERE, "index.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"wrote {out_path} ({os.path.getsize(out_path) / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
