#!/usr/bin/env python3
"""아침의 시선 호수 JSON 검증기.

사용법: python3 scripts/validate_issue.py data/2026-12-17.json
검사 항목
  1) JSON 문법과 최상위 스키마(issue/news/editorial/english/briefs)
  2) 주요 뉴스·사설의 mainSentences가 본문 문단 안에 글자 그대로 존재하는지
  3) 영자 기사의 paragraphs/translation 문단 수 일치, vocab 단어가 본문에 실제 등장하는지
  4) 필수 필드·URL·id 중복 여부
"""
import json
import os
import re
import sys

CAT_KEYS = {"politics", "international", "economy", "tech", "society", "science"}
REQUIRED_NEWS = [
    "id", "category", "catKey", "title", "source", "date", "time", "url",
    "summary", "keyPoints", "body", "mainSentences", "quote", "background",
    "discussion", "keywords", "related",
]


def fail(msg, errors):
    errors.append(msg)


def check_url(url, label, errors):
    if not isinstance(url, str) or not re.match(r"^https?://", url):
        fail(f"{label}: URL 형식이 아님 ({url!r})", errors)


def main(path):
    errors = []
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    for key in ("issue", "news", "editorial", "english", "briefs"):
        if key not in data:
            fail(f"최상위 키 누락: {key}", errors)
    if errors:
        return errors, data

    issue = data["issue"]
    for key in ("id", "date", "weekday", "edition", "masthead", "englishName",
                "slogan", "tagline", "publishedAt", "updatedAt", "note"):
        if not issue.get(key):
            fail(f"issue.{key} 누락", errors)
    if not isinstance(issue.get("edition"), int) or issue.get("edition") < 1:
        fail(f"issue.edition이 올바른 호수가 아님: {issue.get('edition')}", errors)
    stem = os.path.splitext(os.path.basename(path))[0]
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", stem) and issue.get("date") != stem:
        fail(f"issue.date가 파일명과 불일치: {issue.get('date')} vs {stem}", errors)
    if issue.get("id") != issue.get("date"):
        fail(f"issue.id와 date 불일치: {issue.get('id')} vs {issue.get('date')}", errors)
    index_path = os.path.join(os.path.dirname(os.path.abspath(path)), "index.json")
    if os.path.exists(index_path):
        with open(index_path, encoding="utf-8") as f:
            idx = json.load(f)
        entry = next((x for x in idx.get("issues", []) if x.get("date") == issue.get("date")), None)
        if not entry:
            fail(f"index.json issues에 {issue.get('date')} 호가 없음", errors)
        elif f"제{issue.get('edition')}호" not in entry.get("label", ""):
            fail(f"index.json label의 호수 불일치: {entry.get('label')}", errors)

    news = data["news"]
    if len(news) != 4:
        fail(f"주요 뉴스는 4편이어야 함: {len(news)}편", errors)

    seen_ids = set()
    for i, n in enumerate(news, 1):
        label = f"news-{i}({n.get('id')})"
        for key in REQUIRED_NEWS:
            if key not in n:
                fail(f"{label}: 필드 누락 {key}", errors)
        if n.get("catKey") not in CAT_KEYS:
            fail(f"{label}: catKey 값 이상 {n.get('catKey')}", errors)
        check_url(n.get("url"), label, errors)
        if n.get("id") in seen_ids:
            fail(f"{label}: id 중복", errors)
        seen_ids.add(n.get("id"))
        if not (1 <= len(n.get("mainSentences", [])) <= 2):
            fail(f"{label}: mainSentences는 1~2개여야 함", errors)
        for ms in n.get("mainSentences", []):
            if not any(ms in para for para in n.get("body", [])):
                fail(f"{label}: mainSentence가 본문에 그대로 없음 → {ms[:60]}...", errors)
        if len(n.get("keyPoints", [])) != 3:
            fail(f"{label}: keyPoints는 3개여야 함", errors)
        if len(n.get("body", [])) < 3:
            fail(f"{label}: 본문 문단이 3개 미만", errors)
        if not n.get("background"):
            fail(f"{label}: background 비어 있음", errors)
        if not n.get("discussion"):
            fail(f"{label}: discussion 비어 있음", errors)
        if not n.get("quote") or not n["quote"].get("text") or not n["quote"].get("who"):
            fail(f"{label}: quote 누락", errors)
        for r in n.get("related", []):
            check_url(r.get("url"), f"{label}.related", errors)
            if not r.get("source") or not r.get("title"):
                fail(f"{label}.related: source/title 누락", errors)

    ed = data["editorial"]
    for key in ("id", "title", "source", "date", "time", "url", "summary",
                "summaryParas", "mainSentences", "claims", "evidence",
                "counterpoints", "issues", "keywords"):
        if key not in ed:
            fail(f"editorial: 필드 누락 {key}", errors)
    check_url(ed.get("url"), "editorial", errors)
    for ms in ed.get("mainSentences", []):
        if not any(ms in para for para in ed.get("summaryParas", [])):
            fail(f"editorial: mainSentence가 summaryParas에 없음 → {ms[:60]}...", errors)
    if len(ed.get("claims", [])) != 3:
        fail(f"editorial: claims는 3개여야 함 ({len(ed.get('claims', []))})", errors)
    if len(ed.get("summaryParas", [])) < 2:
        fail("editorial: summaryParas가 2개 미만", errors)

    english = data["english"]
    if len(english) != 2:
        fail(f"영자 기사는 2편이어야 함: {len(english)}편", errors)
    for i, e in enumerate(english, 1):
        label = f"english-{i}({e.get('id')})"
        for key in ("id", "source", "date", "time", "byline", "title", "url",
                    "summary", "paragraphs", "translation", "vocab"):
            if key not in e:
                fail(f"{label}: 필드 누락 {key}", errors)
        check_url(e.get("url"), label, errors)
        if len(e.get("paragraphs", [])) != len(e.get("translation", [])):
            fail(f"{label}: 문단 수 불일치 {len(e.get('paragraphs', []))} vs {len(e.get('translation', []))}", errors)
        joined = " ".join(e.get("paragraphs", [])).lower()
        if len(e.get("vocab", [])) < 8:
            fail(f"{label}: vocab이 8개 미만 ({len(e.get('vocab', []))})", errors)
        vids = set()
        for v in e.get("vocab", []):
            forms = v.get("forms") or [v.get("word", "")]
            if not any(f.lower() in joined for f in forms):
                fail(f"{label}: vocab '{v.get('word')}'이 본문에 없음 (forms={forms})", errors)
            if v.get("id") in vids:
                fail(f"{label}: vocab id 중복 {v.get('id')}", errors)
            vids.add(v.get("id"))
            if v.get("style") not in ("yellow", "mint"):
                fail(f"{label}: vocab style 이상 {v.get('style')}", errors)
            for key in ("pos", "meaning"):
                if not v.get(key):
                    fail(f"{label}: vocab '{v.get('word')}' {key} 누락", errors)

    briefs = data["briefs"]
    if len(briefs) != 4:
        fail(f"한 줄 뉴스는 4건이어야 함: {len(briefs)}건", errors)
    for i, b in enumerate(briefs, 1):
        for key in ("text", "source", "date", "url"):
            if not b.get(key):
                fail(f"brief-{i}: 필드 누락 {key}", errors)
        check_url(b.get("url"), f"brief-{i}", errors)

    return errors, data


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "data/2026-12-17.json"
    errs, d = main(target)
    if errs:
        print(f"❌ {len(errs)}개 문제")
        for e in errs:
            print(" -", e)
        sys.exit(1)
    print("✅ 검증 통과")
    print(f"  호수: {d['issue']['date']} 제{d['issue']['edition']}호 ({d['issue']['weekday']})")
    print(f"  주요 뉴스 {len(d['news'])}편 / 사설 1편 / 영자 {len(d['english'])}편 / 한 줄 {len(d['briefs'])}건")
    print(f"  중심문장 {sum(len(n['mainSentences']) for n in d['news']) + len(d['editorial']['mainSentences'])}개 확인")
    print(f"  영자 어휘 {sum(len(e['vocab']) for e in d['english'])}개 확인")
