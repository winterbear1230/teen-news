# 📰 아침의 시선 · THE TEEN TIMES

**수능·논술 청소년 신문 「아침의 시선」**(영문 제호 `THE TEEN TIMES`)은 수능·논술을 준비하는 청소년이 매일 아침 7시 전에 읽는 **정적 디지털 신문 웹앱**입니다. 슬로건은 “매일 아침 7시, 세상을 읽는 청소년의 시선”. 서버·API 키가 필요 없고, GitHub Pages에 그대로 올려 쓸 수 있습니다.

- **배포 예정 주소**: `https://winterbear1230.github.io/teen-news/` (저장소 `winterbear1230/teen-news`, 아직 푸시 전)
- **운영 계정**: `@winterbear1230`
- **2026-12-16 제1호**: 실제 언론사 기사 4편 + 사설 1편 + 영자 타임즈 2편 + 한 줄 뉴스 4건

## 폴더 구조

```
teen-news/
├── index.html            화면 뼈대(머리글·섹션 탭·전체 이어듣기·본문 그릇)
├── styles.css            신문지 톤 라이트/다크 테마, 반응형(PC·태블릿·휴대전화)
├── app.js                데이터 불러오기·렌더링·음성 낭독·형광펜·해석 토글
├── data/
│   ├── index.json        호수 목록(날짜·라벨·파일 경로, latest)
│   ├── latest.json       가장 최근 호(지금은 2026-12-16.json과 동일)
│   └── 2026-12-16.json   제1호 전체 기사 데이터
├── scripts/
│   └── build_issue_2026-12-16.py    제1호 JSON 생성 스크립트(재현용)
├── .nojekyll             GitHub Pages에서 `_`로 시작하는 파일도 그대로 제공
├── README.md
├── preview_desktop.png   검증 스크린샷(데스크톱 1440px)
└── preview_mobile.png    검증 스크린샷(모바일 390px)
```

## 매일 아침 7시 전 새 호 올리는 방법

`data/` 폴더만 바꾸고 커밋·푸시하면 됩니다. HTML·CSS·JS는 건드리지 않습니다.

1. `data/2026-12-17.json` 같은 이름으로 새 호 JSON을 만듭니다. (제1호 `data/2026-12-16.json`을 복사해 제목·본문·출처를 교체)
2. `data/latest.json`을 새 호 파일과 **똑같이** 덮어씁니다.
3. `data/index.json`의 `latest`를 새 날짜로 바꾸고, `issues` 맨 앞에 새 항목을 추가합니다.

```json
{
  "name": "아침의 시선 — THE TEEN TIMES",
  "latest": "2026-12-17",
  "issues": [
    { "date": "2026-12-17", "label": "2026년 12월 17일 (목) · 제2호", "file": "data/2026-12-17.json" },
    { "date": "2026-12-16", "label": "2026년 12월 16일 (수) · 제1호", "file": "data/2026-12-16.json" }
  ]
}
```

4. `git add data && git commit -m "2026-12-17 호" && git push`

앱은 `data/index.json`을 먼저 읽어 `latest` 호를 보여 주고, 상단 **호수 선택** 드롭다운으로 지난 호를 다시 볼 수 있습니다. (`?date=2026-12-16` 쿼리로 바로 열 수도 있습니다.)

## 기사 JSON 형식

```jsonc
{
  "issue": { "id": "2026-12-16", "date": "2026-12-16", "weekday": "수요일", "edition": 1,
             "masthead": "아침의 시선", "englishName": "THE TEEN TIMES", "slogan": "매일 아침 7시, 세상을 읽는 청소년의 시선", "publishedAt": "…", "updatedAt": "…" },
  "news": [{
    "id": "news-1", "category": "정치", "catKey": "politics",     // politics·international·economy·tech·society
    "title": "…", "source": "뉴시스", "date": "2026-12-16", "time": "10:57",
    "url": "https://…",                     // 원문 기사(필수)
    "sourceTitle": "…", "related": [{ "source": "…", "title": "…", "url": "…" }],
    "summary": "한 줄 요약", "keyPoints": ["…"], "body": ["문단1", "…"],
    "quote": { "text": "…", "who": "…" },
    "background": [{ "term": "…", "desc": "…" }],   // 중·고등 눈높이 배경지식
    "discussion": ["논술 생각거리 질문…"], "keywords": ["…"]
  }],
  "editorial": { "id": "editorial-1", "title": "…", "source": "한국일보", "date": "…", "time": "…",
                 "url": "https://…", "sourceTitle": "…", "summary": "…", "summaryParas": ["…"],
                 "claims": ["핵심 주장…"], "evidence": ["근거…"], "counterpoints": ["반론…"],
                 "issues": ["생각할 쟁점…"], "keywords": ["…"] },
  "english": [{
    "id": "en-1", "source": "The Korea Times", "date": "2026-12-16", "time": "10:27 KST", "byline": "By …",
    "title": "…", "url": "https://…", "summary": "…",
    "paragraphs": ["English paragraph…"], "translation": ["한국어 해석…"],
    "vocab": [{ "id": "en-1-v1", "word": "deliberations", "forms": ["deliberations"],
                "pos": "명사 (복수)", "meaning": "심의, 평의", "note": "…", "style": "yellow" }]  // yellow | mint
  }],
  "briefs": [{ "text": "…", "source": "…", "date": "…", "url": "https://…" }]
}
```

- `news`는 3~4편, `editorial`은 1편, `english`는 1~2편, `briefs`는 자유롭게 넣습니다.
- 모든 카드에 **언론사명 · 발행일(시각) · 클릭 가능한 원문 링크**(제목 줄과 카드 하단 ‘출처’)가 자동 표시됩니다.
- `english[].vocab[].forms`에 본문에 실제로 나오는 표현(대소문자 무관)을 넣으면 본문에서 자동으로 형광펜 `<mark>` 처리됩니다.

## 핵심 기능

### 🔊 음성 듣기 (Web Speech API)

- **모든 기사 카드**(주요 뉴스 4편·사설 1편·영자 타임즈 2편)에 `🔊 듣기` / `⏸ 일시정지` / `⏹ 정지` 버튼이 들어 있습니다.
- 상단 툴바에 **`🔊 전체 기사 이어듣기`** 버튼과 `⏹ 정지`, 배속 `0.8x / 1.0x / 1.2x`가 있습니다. ‘전체’ 탭에서는 7편 전체를, 다른 탭에서는 그 탭의 기사를 차례로 읽습니다.
- 한국어 기사·사설은 `ko-KR`, 영자 타임즈는 `en-US`로 낭독합니다.
- 읽는 동안 해당 기사 카드에 빨간 테두리와 **`🔊 지금 읽는 중`** 배지가 붙고, 툴바 아래 ‘지금 읽는 중’ 바에서 제목·상태와 일시정지/정지를 조작할 수 있습니다.
- 긴 글은 문장 단위로 잘라 끊김 없이 이어 읽고, 읽는 도중 배속을 바꾸면 현재 문단부터 새 속도로 다시 읽습니다.
- Web Speech API를 지원하지 않는 브라우저에서는 상단에 안내 배너를 띄우고 음성 버튼을 비활성화합니다(글 읽기·형광펜·해석은 그대로 동작).

### 영자 타임즈: 형광펜 + 해석 토글 + 단어장

- 영어 본문의 핵심 어휘 10개가 노란색/민트색 형광펜(`<mark class="hl">`)으로 표시됩니다.
- 형광펜 단어를 클릭(또는 키보드 Enter/Space)하면 아래 단어장 카드가 강조·스크롤되고 뜻이 토스트로 표시됩니다. 단어장 카드를 누르면 본문의 해당 단어가 다시 강조됩니다.
- `📖 한국어 해석 보기` 버튼으로 문단별 한국어 해석을 접고 펼칩니다.

### 그 밖에

- 섹션 탭 `전체 / 주요뉴스 / 사설 / 영자타임즈`, 날짜별 호수 선택, 라이트(오프화이트 신문지 톤)/다크 모드(🌙 버튼, 설정 기억).
- 반응형: 데스크톱 1440px, 태블릿, 모바일 390px.
- 접근성: 건너뛰기 링크, 탭 `role=tablist/aria-selected` + 좌우 방향키, 버튼 `aria-pressed/aria-expanded`, 상태 `aria-live`.

## 오늘의 내용 출처 (2026-12-16 제1호)

| 구분 | 제목 | 언론사 | 발행 | 원문 |
| --- | --- | --- | --- | --- |
| 주요뉴스 1 | 헌재, 국회·曺에 변론준비기일 통지…22일까지 증거·입증계획 제출 요구 | 뉴시스 | 2026.12.16 10:57 | https://www.newsis.com/view/NISX20261216_0003911087 |
| 참고 | 조희대 탄핵심판 29일 첫 준비기일…‘증거목록 22일까지’ 절차 본격화 | 이데일리 | 2026.12.16 10:40 | https://www.edaily.co.kr/News/Read?mediaCodeNo=257&newsId=02637126645679176 |
| 참고 | 헌재, 양측에 29일 준비기일 통지…내일 전원재판부 평의 | 연합뉴스TV | 2026.12.16 13:30 | https://www.yna.co.kr/view/MYH20261216006000038 |
| 주요뉴스 2 | 미중러 입맛 맞춘 G20 도럴선언…AI 규제·우크라 빠졌다(종합) | 연합뉴스 | 2026.12.16 08:45 | https://www.yna.co.kr/view/AKR20261216010551071 |
| 참고 | AI 규제 각국 자율에 맡기고 우크라 전쟁 언급 없이 끝난 G20 | 한국일보 | 2026.12.16 06:44 | https://www.hankookilbo.com/news/article/A2026121606210003132 |
| 참고 | G20 공동선언문 “AI 거버넌스는 각국 주권” | 디지털데일리 | 2026.12.16 07:07 | https://www.ddaily.co.kr/page/view/2026121607070655470 |
| 주요뉴스 3 | 한은 총재 “정부 이전지출, 선별적이고 표적화된 지원 바람직” | 연합뉴스 | 2026.12.15 15:00 | https://www.yna.co.kr/view/AKR20261215129500002 |
| 참고 | ‘전국민 보너스’ 구상에 신현송 “재정은 일시적·표적화·맞춤형이어야” | 이데일리 | 2026.12.15 15:39 | https://www.edaily.co.kr/News/Read?newsId=03722806645678848 |
| 참고 | “인플레 막는 게 책무” 한은 총재…확장 재정 지출에 제동(?) | 노컷뉴스 | 2026.12.16 05:00 | https://www.nocutnews.co.kr/news/6622324 |
| 주요뉴스 4 | “식당 전화는 SKT, 기차표는 카카오”…토종·빅테크 ‘AI 비서’ 격돌(종합) | 뉴시스 | 2026.12.15 13:14 | https://www.newsis.com/view/NISX20261215_0003909481 |
| 참고 | 전화·문자·메신저·TV로 AI 쓴다…‘모두의 AI’ 15일 첫 선 | 정책브리핑 | 2026.12.14 | https://www.korea.kr/news/policyNewsView.do?newsId=148977912 |
| 참고 | 전화부터 예매까지…‘모두의 AI’ 오늘 정식 출시 | SBS 뉴스 | 2026.12.15 12:19 | https://news.sbs.co.kr/news/endPage.do?news_id=N1008893641 |
| 사설 | [사설] 정치 중립성 확고히 해야 할 헌재의 대법원장 탄핵심판 | 한국일보 | 2026.12.16 00:10 | https://www.hankookilbo.com/news/article/A2026121515350002834 |
| 영자 1 | Constitutional Court to hold 1st full-bench deliberations this week over chief justice's impeachment trial | The Korea Times | 2026.12.16 10:27 KST | https://www.koreatimes.co.kr/southkorea/law-crime/20261216/constitutional-court-to-hold-1st-full-bench-deliberations-this-week-over-chief-justices-impeachment-trial |
| 영자 2 | New culture minister focuses on artist, athlete rights in first site visits | The Korea Times | 2026.12.16 11:36 KST | https://www.koreatimes.co.kr/southkorea/20261216/new-culture-minister-focuses-on-artist-athlete-rights-in-first-site-visits |
| 한 줄 1 | Lee, Trump to hold 4th bilateral summit at Mar-a-Lago Friday | The Korea Times | 2026.12.16 09:47 KST | https://www.koreatimes.co.kr/foreignaffairs/20261216/lee-trump-to-hold-bilateral-summit-friday |
| 한 줄 2 | [이시각헤드라인] 12월 16일 뉴스센터 | 연합뉴스 | 2026.12.16 11:38 | https://www.yna.co.kr/view/MYH20261216005400038 |
| 한 줄 3 | [뉴스광장 2부 헤드라인] | KBS 뉴스 | 2026.12.16 06:59 | https://news.kbs.co.kr/news/pc/view/view.do?ncd=8739908 |
| 한 줄 4 | [이시각헤드라인] 12월 16일 뉴스현장 | 연합뉴스 | 2026.12.16 13:31 | https://www.yna.co.kr/view/MYH20261216006200038 |

> 기사 본문은 원문을 그대로 전재하지 않고, 핵심 사실을 충실히 정리한 요약·해설과 짧은 직접 인용으로 새로 썼습니다. 원문의 저작권은 각 언론사에 있습니다.

## 로컬에서 열기

```bash
cd teen-news
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 열기
```

`index.html`을 파일로 직접 더블클릭하면(`file://`) 브라우저가 JSON 불러오기를 막으므로 위처럼 간단한 HTTP 서버로 엽니다.

## GitHub Pages 배포 (아직 안 함)

저장소는 `@winterbear1230` 계정의 `teen-news`로 만들 예정입니다. 준비되면 아래를 실행합니다.

```bash
cd teen-news
git init -b main
git add .
git commit -m "수능·논술 청소년 신문 제1호 (2026-12-16)"
gh auth switch --user winterbear1230     # 또는 winterbear1230 계정으로 gh 로그인
gh repo create winterbear1230/teen-news --public --source=. --remote=origin --push
# GitHub 웹 → Settings → Pages → Deploy from a branch → main / (root) → Save
```

배포 후 주소: `https://winterbear1230.github.io/teen-news/`

## 제호(마스트헤드)

- 한글 제호 **아침의 시선** (Noto Serif KR 계열 명조 900, ‘시선’은 먹빛 주홍 강조), 영문 제호 **THE TEEN TIMES**, 붉은 낙관 **讀**, 슬로건 **“매일 아침 7시, 세상을 읽는 청소년의 시선”**, 상단 괘선에 **제1호 · 발행일(2026년 12월 16일 수요일)**을 함께 배치했습니다.
- 호수를 바꾸면 제호 아래 날짜·호수 표기가 자동으로 바뀝니다.

## 검증 기록 (`/workspace/teen-news-verification/report.json`)

- 로컬 HTTP 서버에서 Chromium(Playwright)으로 렌더링 검증: **64개 항목 모두 통과**, 콘솔 오류 0건, 페이지 오류 0건, 실패 요청 0건
- 섹션 탭 4개 전환, 호수 선택, `?date=2026-12-16` 직접 접근, 다크/라이트 모드 전환
- 기사 카드 7개 모두 `🔊 듣기 / ⏸ 일시정지 / ⏹ 정지` 버튼과 언론사명·날짜·클릭 가능한 원문 링크(제목 줄 + 카드 하단 출처) 확인
- 모의 `speechSynthesis`로 기사별 듣기·일시정지/계속·정지, 1.2x 배속 적용, `전체 기사 이어듣기`가 7편 큐를 한국어(`ko-KR`) → 영어(`en-US`) 순서로 실제 진행하는지 확인
- Web Speech API 미지원 환경에서 안내 배너 표시 + 음성 버튼 비활성화 확인
- 형광펜 `<mark>` 개수(영자 1: 15개, 영자 2: 14개)·클릭 시 단어장 카드 강조·`한국어 해석 보기/숨기기` 토글 확인
- 데스크톱(1440×1000)·모바일(390×844) 스크린샷: `preview_desktop.png`, `preview_mobile.png` (추가 캡처는 `/workspace/teen-news-verification/`)
