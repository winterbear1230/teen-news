# 📰 아침의 시선 · THE TEEN TIMES

**수능·논술 청소년 신문 「아침의 시선」**(영문 제호 `THE TEEN TIMES`)은 수능·논술을 준비하는 청소년이 매일 아침 7시 전에 읽는 **정적 디지털 신문 웹앱**입니다. 슬로건은 “매일 아침 7시, 세상을 읽는 청소년의 시선”. 서버·API 키가 필요 없고, GitHub Pages에 그대로 올려 쓸 수 있습니다.

- **배포 주소**: `https://winterbear1230.github.io/teen-news/` (저장소 `winterbear1230/teen-news`, GitHub Pages)
- **운영 계정**: `@winterbear1230`
- **2026-12-20 제5호**: AI 파쇄문서 복원·손동작만으로 스마트폰 비번 추측, 3℃ 오르면 한반도 ‘폭염 뒤 폭우’ 10.6년에 한 번꼴(포스텍), 이 대통령 ‘한은 독립성, 지방 이전 예외 근거 아냐’·한은 반발, 트럼프 ‘무역적자 900억달러’ 압박·한미 정상회담 + 매일경제 사설(EU 틱톡 중독적 설계 과징금) + Korea Times 영자 2편 + 한 줄 뉴스 4건
- **2026-12-19 제4호**: 앤트로픽 AI 생물학 가설 270개, 슈퍼 엘니뇨·한·페루 기상협력, 소비자물가 5년 만의 개편(AI 구독료·마라탕), 일본 안보 3문서·핵추진 잠수함 검토 + 한겨레 사설(판사회의·헌재) + Korea Times 영자 2편 + 한 줄 뉴스 4건
- **2026-12-18 제3호**: AI 해킹 4대 은행 개인정보 유출, 태화강 연어 회귀 0마리, 통합 대한항공 출범, 수능 스마트기기 부정 10년 제재 + 한겨레 사설(원전 공론화) + Korea Times 영자 2편 + 한 줄 뉴스 4건
- **2026-12-17 제2호**: 2040 탈석탄 로드맵, KAIST 초미세 메모리, 글항아리 ‘AI 가짜 번역가’ 사태, 11월 고용동향 + 한겨레 사설 + Korea Times 영자 2편 + 한 줄 뉴스 4건
- **2026-12-16 제1호**: 실제 언론사 기사 4편 + 사설 1편 + 영자 타임즈 2편 + 한 줄 뉴스 4건

## 폴더 구조

```
teen-news/
├── index.html            화면 뼈대(머리글·섹션 탭·전체 이어듣기·본문 그릇)
├── styles.css            신문지 톤 라이트/다크 테마, 반응형(PC·태블릿·휴대전화)
├── app.js                데이터 불러오기·렌더링·음성 낭독·형광펜·중심문장 토글·단어 발음·해석 토글
├── data/
│   ├── index.json        호수 목록(날짜·라벨·파일 경로, latest)
│   ├── latest.json       가장 최근 호(지금은 2026-12-20.json과 동일)
│   ├── 2026-12-20.json   제5호 전체 기사 데이터
│   ├── 2026-12-19.json   제4호 전체 기사 데이터
│   ├── 2026-12-18.json   제3호 전체 기사 데이터
│   ├── 2026-12-17.json   제2호 전체 기사 데이터
│   └── 2026-12-16.json   제1호 전체 기사 데이터
├── scripts/
│   ├── build_issue_2026-12-16.py    제1호 JSON 생성 스크립트(재현용)
│   └── validate_issue.py            호수 JSON 검증기(중심문장·어휘·스키마)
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
  "latest": "2026-12-18",
  "issues": [
    { "date": "2026-12-18", "label": "2026년 12월 18일 (금) · 제3호", "file": "data/2026-12-18.json" },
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
    "id": "news-1", "category": "정치", "catKey": "politics",     // politics·international·economy·tech·society·science
    "title": "…", "source": "뉴시스", "date": "2026-12-16", "time": "10:57",
    "url": "https://…",                     // 원문 기사(필수)
    "sourceTitle": "…", "related": [{ "source": "…", "title": "…", "url": "…" }],
    "summary": "한 줄 요약", "keyPoints": ["…"], "body": ["문단1", "…"],
    "mainSentences": ["본문 문단 안의 실제 중심문장 1~2개"],   // 🖍️ 중심문장 형광펜
    "quote": { "text": "…", "who": "…" },
    "background": [{ "term": "…", "desc": "…" }],   // 중·고등 눈높이 배경지식
    "discussion": ["논술 생각거리 질문…"], "keywords": ["…"]
  }],
  "editorial": { "id": "editorial-1", "title": "…", "source": "한국일보", "date": "…", "time": "…",
                 "url": "https://…", "sourceTitle": "…", "summary": "…", "summaryParas": ["…"],
                 "mainSentences": ["summaryParas 안의 실제 중심문장 1~2개"],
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
- `news[].mainSentences`·`editorial.mainSentences`에는 **본문 문단(사설은 `summaryParas`) 안에 그대로 들어 있는 문장**을 넣습니다. 카드의 `🖍️ 중심문장` 버튼을 누르면 해당 문장이 `<mark class="main-hl">` 형광펜으로 칠해지고, 다시 누르면 해제됩니다.

## 핵심 기능

### 🔊 음성 듣기 (Web Speech API)

- **모든 기사 카드**(주요 뉴스 4편·사설 1편·영자 타임즈 2편)에 `🔊 듣기` / `⏸ 일시정지` / `⏹ 정지` 버튼이 들어 있습니다.
- 상단 툴바에 **`🔊 전체 기사 이어듣기`** 버튼과 `⏹ 정지`, 배속 `0.8x / 1.0x / 1.2x`가 있습니다. ‘전체’ 탭에서는 7편 전체를, 다른 탭에서는 그 탭의 기사를 차례로 읽습니다.
- 한국어 기사·사설은 `ko-KR`, 영자 타임즈는 `en-US`로 낭독합니다.
- 읽는 동안 해당 기사 카드에 빨간 테두리와 **`🔊 지금 읽는 중`** 배지가 붙고, 툴바 아래 ‘지금 읽는 중’ 바에서 제목·상태와 일시정지/정지를 조작할 수 있습니다.
- 음성은 `speechSynthesis.getVoices()`에서 품질 표시와 이름을 기준으로 점수를 매겨 **자연스러운 고품질 음성**(`Natural`·`Neural`·`Online`·`Google`, `SunHi`·`Yuna`, `Samantha`·`Daniel` 등)을 우선 선택합니다. 같은 언어(`ko-KR`/`en-US`) 음성을 먼저 고르고, `Compact`·`eSpeak` 같은 저품질 음성은 뒤로 밉니다.
- 긴 문단은 **문장 단위로 잘라** 한 문장씩 읽고, 문장 사이에 짧은 호흡 쉼(약 0.14초)을 넣어 자연스럽게 이어 읽습니다. 한 문장이 너무 길면 쉼표·대시·띄어쓰기 지점에서 다시 나눕니다. 읽는 도중 배속을 바꾸면 현재 문장부터 새 속도로 다시 읽습니다.
- Web Speech API를 지원하지 않는 브라우저에서는 상단에 안내 배너를 띄우고 음성 버튼을 비활성화합니다(글 읽기·형광펜·해석은 그대로 동작).

### 영자 타임즈: 형광펜 + 해석 토글 + 단어장

- 영어 본문의 핵심 어휘 10개가 노란색/민트색 형광펜(`<mark class="hl">`)으로 표시됩니다.
- 형광펜 단어를 클릭(또는 키보드 Enter/Space)하면 아래 단어장 카드가 강조·스크롤되고 뜻이 토스트로 표시됩니다. 단어장 카드를 누르면 본문의 해당 단어가 다시 강조됩니다.
- `📖 한국어 해석 보기` 버튼으로 문단별 한국어 해석을 접고 펼칩니다.

### 🖍️ 중심문장 형광펜 토글 (주요 뉴스·사설)

- 주요 뉴스 4편과 사설 1편의 제어 줄에 `🖍️ 중심문장` 버튼이 있습니다.
- 버튼을 누르면 데이터의 `mainSentences`에 담긴 실제 중심문장이 본문에서 `<mark class="main-hl">` 노란 형광펜으로 표시되고, 버튼이 활성 상태(`aria-pressed="true"`)로 바뀝니다. 다시 누르면 형광펜이 해제되고 본문은 원래 상태로 돌아옵니다.
- 중심문장은 본문 문단 안의 실제 문장과 글자까지 똑같이 맞춰 두었으며, 기사당 1~2문장입니다.

### 🔊 영어 단어장 발음 듣기 (영자 타임즈)

- 핵심 어휘 카드마다 `🔊` 발음 버튼이 붙어 있습니다. 누르면 `window.speechSynthesis`로 해당 영어 단어를 `en-US` 음성으로 또박또박(`rate 0.85`) 읽어 줍니다.
- 기사 낭독 중에 발음 버튼을 누르면 낭독을 멈추고 단어 발음을 들려줍니다. 음성 미지원 브라우저에서는 버튼이 비활성화됩니다.

### 그 밖에

- 섹션 탭 `전체 / 주요뉴스 / 사설 / 영자타임즈`, 날짜별 호수 선택, 라이트(오프화이트 신문지 톤)/다크 모드(🌙 버튼, 설정 기억).
- 반응형: 데스크톱 1440px, 태블릿, 모바일 390px.
- 화면 정리: 상단 괘선의 ‘아침 7시 신문 · 수능·논술 대비’, 제호 아래 긴 안내 문구, 툴바 아래 요약 안내 줄, 각 섹션 제목 아래 부연 설명을 넣지 않아 기사에 바로 집중할 수 있습니다.
- 접근성: 건너뛰기 링크, 탭 `role=tablist/aria-selected` + 좌우 방향키, 버튼 `aria-pressed/aria-expanded`, 상태 `aria-live`.

## 오늘의 내용 출처 (2026-12-20 제5호)

| 구분 | 제목 | 언론사 | 발행 | 원문 |
| --- | --- | --- | --- | --- |
| 주요뉴스 1 | AI로 파쇄문서 복원, 손동작만으로 스마트폰 비번 파악까지 | 연합뉴스 | 2026.12.19 17:05 | https://www.yna.co.kr/view/AKR20261219051800009 |
| 참고 | 스마트폰 화면 안 보여도 뚫렸다?… AI, 손가락 움직임만으로 비밀번호 추측 | 전자신문 | 2026.12.19 06:00(발행) | https://www.etnews.com/20261218000413 |
| 참고 | 파쇄기 문서 맞추고, 엄지 움직임으로 비번 뚫어… AI가 무너뜨린 보안 상식 | 디지털타임스 | 2026.12.19 | https://www.dt.co.kr/article/12101427 |
| 참고 | 손짓만 보고 폰 비번 맞추다니…AI에 사생활 다 털릴 판 | 한국경제TV | 2026.12.19 | https://m.wowtv.co.kr/NewsCenter/News/Read?articleId=A202612190045 |
| 참고 | GPT-6.3 Astra 입 모양과 비밀번호 추측, 검증된 것과 아닌 것 | nextfor.ai | 2026.12.18 | https://www.nextfor.ai/ko/news/gpt-6-3-astra-surveillance-pin-guessing |
| 주요뉴스 2 | 산업화 이전보다 3℃ 오르면? 한반도 폭염 뒤 폭우 10.6년에 한 번꼴 | 이미디어(환경미디어) | 2026.12.19 22:42 | https://ecomedia.co.kr/news/newsview.php?ncode=1065606160687824 |
| 참고 | Once in centuries, now once in decades: Heatwaves followed by heavy rain are on the rise across East Asia | EurekAlert! | 2026.12.17 | https://www.eurekalert.org/news-releases/1156578 |
| 참고 | Once in centuries, now once in decades: Back-to-back heatwaves and floods are rising in frequency | Open Access Government | 2026.12.18 | https://www.openaccessgovernment.org/once-in-centuries-now-once-in-decades-back-to-back-heatwaves-and-floods-are-rising-in-frequency/217627/ |
| 참고 | Summers that swing from extreme heat to weeks of heavy rain are becoming more likely in East Asia | Earth.com | 2026.12.18 | https://www.earth.com/climate/summers-that-swing-from-extreme-heat-to-weeks-of-heavy-rain-are-becoming-more-likely-in-east-asia/ |
| 주요뉴스 3 | 이 대통령 “한은 독립성, 지방 이전 예외 근거 아냐” | 한겨레 | 2026.12.19 01:11(수정 10:57) | https://www.hani.co.kr/arti/politics/politics_general/1292725.html |
| 참고 | 李대통령,한은에 "지방이전 협조해야…정책독립, 예외근거 아냐" | 연합뉴스 | 2026.12.19 05:47 | https://www.yna.co.kr/view/AKR20261219005200001 |
| 참고 | 한은 노조, 지방 이전 반대 집회…정부·여당에 ‘공개 토론’ 제안 | 한겨레 | 2026.12.19 08:07 | https://www.hani.co.kr/arti/economy/economy_general/1292748.html |
| 참고 | 李대통령 “한은도 예외 없다”…지방 이전 반발에 “국가 정책 협조를” | 시사저널 | 2026.12.19 11:31 | https://www.sisajournal.com/news/articleView.html?idxno=398150 |
| 참고 | 이 대통령 "지방이전 협조"…한은 노조 "전면전" | 연합뉴스TV | 2026.12.19 18:15 | https://www.yna.co.kr/view/MYH20261219011000038 |
| 주요뉴스 4 | 李대통령, 전작권 "스스로 방어"…트럼프 "적자지속되면 미군철수"(종합2보) | 연합뉴스 | 2026.12.19 08:53 | https://www.yna.co.kr/view/AKR20261219012252001 |
| 참고 | [한미정상회담] 트럼프가 콕집은 대미 무역흑자…관세·대미투자에 영향 미치나 | 연합뉴스 | 2026.12.19 09:43 | https://www.yna.co.kr/view/AKR20261219023900003 |
| 참고 | 트럼프 이번엔 ‘무역적자 해소’ 압박…전문가 “결과 없이 각자 할 얘기만” | 한겨레 | 2026.12.19 16:59(수정 17:20) | https://www.hani.co.kr/arti/politics/politics_general/1292747.html |
| 참고 | 李, 핵잠-원자력 협의 가속 당부…트럼프는 무역적자 부각 | 동아일보 | 2026.12.19 13:45 | https://www.donga.com/news/Politics/article/all/20261219/135230101/1 |
| 참고 | Trump urges Korea to expand chip investment to narrow $90 bil. trade deficit: Seoul official | The Korea Times | 2026.12.19 15:35 KST | https://www.koreatimes.co.kr/foreignaffairs/20261219/trump-urges-korea-to-expand-chip-investment-to-narrow-90-bil-trade-deficit-seoul-official |
| 사설 | 중독 부르는 SNS 무한 스크롤·자동 재생에 철퇴 내린 EU | 매일경제 | 2026.12.18 17:07 (12.19 조간) | https://www.mk.co.kr/news/editorial/12237918 |
| 영자 1 | 'No motorcycle' rule at luxury apartment complex sparks dispute with delivery riders | The Korea Times | 2026.12.19 12:00 KST | https://www.koreatimes.co.kr/southkorea/society/20261219/no-motorcycle-rule-at-luxury-apartment-complex-sparks-dispute-with-delivery-riders |
| 영자 2 | Seoul museum to display ancient Baekje gilt-bronze cap, shoes | The Korea Times | 2026.12.19 12:00 KST | https://www.koreatimes.co.kr/lifestyle/koreanheritage/20261219/seoul-museum-to-display-ancient-baekje-gilt-bronze-cap-shoes |
| 한 줄 1 | 실업급여 수급자 3명 중 1명이 60세 이상…17년 새 7배 육박 | 연합뉴스 | 2026.12.20 05:43 | https://www.yna.co.kr/view/AKR20261219052600002 |
| 한 줄 2 | 주유소 기름값 31주째 하락…서울 1,800원대 | 연합뉴스 | 2026.12.19 13:08 | https://www.yna.co.kr/view/MYH20261219005200038 |
| 한 줄 3 | “강남 아닙니다”…사라진 전세 자리, 월세 400만원 고가 계약 속출 | 매일경제 | 2026.12.19 13:36 | https://www.mk.co.kr/news/economy/12238348 |
| 한 줄 4 | 시국선언 넘어 광장으로 나오는 학생들…與 우려가 현실로 | 동아일보 | 2026.12.19 19:10 | https://www.donga.com/news/Politics/article/all/20261219/135230355/2 |

## 오늘의 내용 출처 (2026-12-19 제4호)

| 구분 | 제목 | 언론사 | 발행 | 원문 |
| --- | --- | --- | --- | --- |
| 주요뉴스 1 | AI가 던진 생물학 가설 270개…앤트로픽, 검증에 1억 달러 지원 | 연합뉴스 | 2026.12.18 18:13 | https://www.yna.co.kr/view/AKR20261218159500017 |
| 참고 | Introducing Claude Conjectures | Anthropic | 2026.12.17 | https://www.anthropic.com/conjectures |
| 참고 | 상어의 뛰어난 후각 비밀, AI가 풀까…앤트로픽, 검증에 1340억원 지원 | 뉴시스 | 2026.12.18 | https://www.newsis.com/view/NISX20261218_0003914824 |
| 참고 | Anthropic releases hundreds of AI biology 'conjectures' — and offers $100 million for testing them | Nature | 2026.12.17 | https://www.nature.com/articles/d41586-026-04156-y |
| 참고 | 앤트로픽, 생물학 가설 270건에 최대 1억 달러 지원…자체 실험실 검증은 4건 | 위키트리 | 2026.12.18 22:31 | https://www.wikitree.co.kr/articles/1184534 |
| 주요뉴스 2 | 한반도 데운 ‘슈퍼 엘니뇨’ 정점 향한다…한·페루, 기상·기후 협력 맞손 | 연합뉴스 | 2026.12.18 10:32 | https://www.yna.co.kr/view/AKR20261218055200530 |
| 참고 | 엘니뇨 정점에 한-페루 손잡았다 | 기상청 | 2026.12.18 | https://www.weather.go.kr/kma/news/press_01.jsp?mode=view&num=1194786 |
| 참고 | 한·페루 기상·기후 협력 강화...엘니뇨 공동 대응 | YTN | 2026.12.18 10:37 | https://www.ytn.co.kr/_ln/0108_202612181037087655 |
| 참고 | 강한 엘니뇨에 한·페루 손잡았다…기상·기후 협력 강화 | 국민일보 | 2026.12.18 14:52 | https://www.kmib.co.kr/article/20261218500277 |
| 참고 | 한-페루, 가장 강한 엘니뇨 공동 대응 | 아이뉴스24 | 2026.12.18 10:02 | https://www.inews24.com/view/2038892 |
| 주요뉴스 3 | 챗GPT 구독료·마라탕도 물가에 들어간다…소비자물가 5년 만에 개편 | 연합뉴스 | 2026.12.18 12:00 | https://www.yna.co.kr/view/AKR20261218059000002 |
| 참고 | 2025년 기준 소비자물가지수 개편결과 | 대한민국 정책브리핑 | 2026.12.18 | https://www.korea.kr/briefing/policyBriefingView.do?newsId=156794529 |
| 참고 | 소비자물가 조사에 AI 구독료·마라탕 포함…USB·고사리는 빠져 | 한겨레 | 2026.12.18 14:21 | https://www.hani.co.kr/arti/economy/economy_general/1292635.html |
| 참고 | 물가에 마라탕·챗GPT 구독료도 반영된다…데이터처, 지수 개편 | 뉴시스 | 2026.12.18 12:05 | https://www.newsis.com/view/NISX20261217_0003913452 |
| 참고 | 마라탕·챗GPT 구독료 넣고 유치원 납입금 뺐다…물가 조사 5년 만에 개편 | 이데일리 | 2026.12.18 12:00 | https://www.edaily.co.kr/News/Read?newsId=02833926645679832 |
| 주요뉴스 4 | 일본, 핵추진 잠수함 도입 검토 공식화…방위비 GDP 3%로, 독도 주장도 되풀이 | 연합뉴스 | 2026.12.18 16:53 | https://www.yna.co.kr/view/AKR20261218108800073 |
| 참고 | 국방부, 日 독도 영유권 억지 주장에 주한 방위주재관 초치 항의(종합) | 연합뉴스 | 2026.12.18 18:36 | https://www.yna.co.kr/view/AKR20261218154451504 |
| 참고 | 독도 영유권 억지 주장 되풀이…日 안보 3문서 살펴보니 | 뉴시스 | 2026.12.18 23:17 | https://www.newsis.com/view/NISX20261218_0003915718 |
| 참고 | 정부, 日 독도 억지 주장에 강력 항의…"역내 평화 기여해야"(종합) | 이데일리 | 2026.12.18 18:51 | https://www.edaily.co.kr/News/Read?newsId=04149206645679832 |
| 참고 | 日, 핵추진잠수함 도입 내년도 결론 ‘명시’…독도 영유권 억지 주장 되풀이도 | 세계일보 | 2026.12.18 19:27 | https://www.segye.com/newsView/20261218514164 |
| 사설 | [사설] 판사회의, ‘조희대 탄핵’ 헌재에 맡기고 차분히 지켜봐야 | 한겨레 | 2026.12.18 19:22 | https://www.hani.co.kr/arti/opinion/editorial/1292687.html |
| 영자 1 | AI-powering data centres deepen water stress in Asia-Pacific, says former Mongolian PM | The Korea Times | 2026.12.18 21:48 KST | https://www.koreatimes.co.kr/world/20261218/ai-powering-data-centres-deepen-water-stress-in-asia-pacific-says-former-mongolian-pm |
| 영자 2 | Korean literature to reach language learners worldwide through new partnership | The Korea Times | 2026.12.18 12:55 KST | https://www.koreatimes.co.kr/lifestyle/books/20261218/korean-literature-to-reach-language-learners-worldwide-through-new-partnership |
| 한 줄 1 | 스마트안경 촬영·녹음 표시 권고…화장실·목욕탕 촬영 금지 | 연합뉴스 | 2026.12.18 16:00 | https://www.yna.co.kr/view/AKR20261218110100530 |
| 한 줄 2 | 작년 일반정부 부채 1천400조원 돌파…GDP 대비 53.3% 역대 최고 | 연합뉴스 | 2026.12.18 10:00 | https://www.yna.co.kr/view/AKR20261218037400002 |
| 한 줄 3 | 서울 전역·경기 12개 지역 토허구역 재지정…6개월 연장(종합) | 연합뉴스 | 2026.12.18 14:27 | https://www.yna.co.kr/view/AKR20261218107100003 |
| 한 줄 4 | 李대통령 "美협조에 韓 경제·안보 안정…트럼프 위대한 리더십" | 연합뉴스 | 2026.12.19 06:37 | https://www.yna.co.kr/view/AKR20261219012200001 |

## 오늘의 내용 출처 (2026-12-18 제3호)

| 구분 | 제목 | 언론사 | 발행 | 원문 |
| --- | --- | --- | --- | --- |
| 주요뉴스 1 | 4대 은행 모두 해킹 피해…AI 공격 진화에 금융권 비상(종합) | 연합뉴스 | 2026.12.17 17:13 | https://www.yna.co.kr/view/AKR20261217145451002 |
| 참고 | 우리은행장 "AI 악용 해킹, 2차 인증까지 우회…원점서 재점검" | 연합뉴스 | 2026.12.17 17:47 | https://www.yna.co.kr/view/AKR20261217172100002 |
| 참고 | 우리은행·SC제일은행도 뚫렸다…개인정보 1만4천건 유출(종합2보) | 연합뉴스 | 2026.12.17 14:13 | https://www.yna.co.kr/view/AKR20261217100152002 |
| 참고 | 우리은행·SC제일은행도 해킹 피해…석달새 4대 시중은행 모두 뚫렸다 | 서울신문 | 2026.12.18 01:21 | https://www.seoul.co.kr/news/economy/finance/2026/12/18/20261218032006 |
| 주요뉴스 2 | 해수온도 상승에 길 잃은 '연어'…태화강 회귀 급감 | 연합뉴스TV | 2026.12.18 05:31 | https://www.yonhapnewstv.co.kr/news/MYH20261218053111dLh |
| 참고 | "대체 어디로" 자취 감춘 태화강 연어들…원인은 | SBS | 2026.11.24 12:35 | https://news.sbs.co.kr/news/endPage.do?news_id=N1008860756 |
| 참고 | 돌아오지 않는 태화강 연어…기후위기 시대, 생태복원의 길 | 울산저널 | 2026.11.19 09:38 | https://www.usjournal.kr/news/newsview.php?ncode=1065573531635260 |
| 참고 | 연어 회귀 급감···울릉 바다서 돌파구 모색 | 대구MBC | 2026.12.16 07:30 | https://dgmbc.com/NewsArticle/879001 |
| 참고 | 이상기후 덮친 농어촌…침수·병해·어획 급감에 농어민 신음 | 연합뉴스 | 2026.12.16 06:00 | https://www.yna.co.kr/view/AKR20261215140200052 |
| 주요뉴스 3 | "색동 날개를 접습니다"…아시아나, '통합 대한항공' 품으로 | SBS | 2026.12.17 20:31 | https://news.sbs.co.kr/news/endPage.do?cooper=SBSNEWSMAIN&news_id=N1008898460&plink=INTEREST |
| 참고 | 아시아나 품은 '통합 대한항공' 오늘 날갯짓…항공산업 새 시대 | 연합뉴스 | 2026.12.17 06:01 | https://www.yna.co.kr/view/AKR20261216154000003 |
| 참고 | 항공기 동체에 수많은 별이 하나로…통합 대한항공 새 출발(종합) | 연합뉴스 | 2026.12.17 12:10 | https://www.yna.co.kr/view/AKR20261217079601003 |
| 참고 | ‘통합 대한항공’, 항공기 232대 갖춘 세계 14위 ‘메가 캐리어’ 첫발 | 동아일보 | 2026.12.17 06:00 | https://www.donga.com/news/Economy/article/all/20261217/135215115/2 |
| 주요뉴스 4 | 수능 스마트기기 활용 부정행위 6명...10년 응시자격 박탈 | YTN | 2026.12.18 06:31 | https://www.ytn.co.kr/_ln/0103_202612180631092044 |
| 참고 | '수능AI커닝' 6명, 10년간 응시자격 박탈…국내 대학입학도 금지(종합) | 연합뉴스 | 2026.12.17 11:31 | https://www.yna.co.kr/view/AKR20261217045651530 |
| 참고 | "수능 커닝 한 번에 10년 날렸다"…2038년에야 대학 간다(종합) | 이데일리 | 2026.12.17 | https://www.edaily.co.kr/News/Read?mediaCodeNo=257&newsId=02830646645679504 |
| 참고 | AI 안경에 화장실서는 수능 문제 찰칵…6명 10년간 응시 못 한다 | 파이낸셜뉴스 | 2026.12.17 | https://www.fnnews.com/news/202612171002342560 |
| 사설 | [사설] 의제·절차·결론 모두 아쉬운 원전 공론화 | 한겨레 | 2026.12.17 19:01 | https://www.hani.co.kr/arti/opinion/editorial/1292523.html |
| 영자 1 | Korea to deploy 3,000 self-driving vehicles for nationwide trials in 2027 | The Korea Times | 2026.12.17 16:50 KST | https://www.koreatimes.co.kr/business/tech-science/20261217/korea-to-deploy-3000-self-driving-vehicles-for-nationwide-trials-in-2027 |
| 영자 2 | Craft Trend Fair opens at Coex celebrating art of collecting | The Korea Times | 2026.12.17 14:31 KST | https://www.koreatimes.co.kr/lifestyle/trends/20261217/craft-trend-fair-opens-at-coex-celebrating-art-of-collecting |
| 한 줄 1 | 201조원 미래기금 출범…여유자금 129조원 굴린다 | 연합뉴스 | 2026.12.17 12:00 | https://www.yna.co.kr/view/AKR20261217092700002 |
| 한 줄 2 | 육아휴직자 28만명 역대 최다…아빠 비중 30% 첫 돌파 | 연합뉴스 | 2026.12.17 12:00 | https://www.yna.co.kr/view/AKR20261217085600002 |
| 한 줄 3 | 고려대 학생총회 2년 만 개최…'曺탄핵 규탄 결의' 새벽 채택(종합) | 연합뉴스 | 2026.12.18 03:15 | https://www.yna.co.kr/view/AKR20261218002151004 |
| 한 줄 4 | 이란 "호르무즈서 유조선 폭발…'지능형 감시' 새 단계" | 연합뉴스TV | 2026.12.18 06:03 | https://www.yonhapnewstv.co.kr/news/AKR20261218060313ufv |

## 오늘의 내용 출처 (2026-12-17 제2호)

| 구분 | 제목 | 언론사 | 발행 | 원문 |
| --- | --- | --- | --- | --- |
| 주요뉴스 1 | 2040년 탈석탄에도 석탄발전 최대9기 남긴다…4∼6기는 LNG 전환 | 연합뉴스 | 2026.12.16 14:00 | https://www.yna.co.kr/view/AKR20261216095700530 |
| 참고 | ‘2040 탈석탄’ 간판은 그대로…1년 새 세 번 바뀐 폐지 일정 | 뉴시스 | 2026.12.16 | https://www.newsis.com/view/NISX20261216_0003911707 |
| 참고 | ‘2040 탈석탄’ 유연하게 차근차근… LNG 대체·안보전원은 논란 | 한국일보 | 2026.12.16 | https://www.hankookilbo.com/news/article/A2026121614550004092 |
| 참고 | 석탄발전 60기, 2040년까지 모두 폐지…전력수급 맞춰 단계적 전환 | 정책브리핑 | 2026.12.16 | https://www.korea.kr/news/policyNewsView.do?newsId=148978145 |
| 주요뉴스 2 | 반도체 ‘결함’ 활용해 정보 4배 저장… 카이스트, 초미세 메모리 소자 개발 | 조선비즈 | 2026.12.16 18:09 | https://biz.chosun.com/science-chosun/science/2026/12/16/6D5AQQIO2NBIRJ4QZCVEE2L75Y/ |
| 참고 | 반도체 ‘불량’의 역발상…미세한 틈으로 4배 정보 담는다 | KAIST | 2026.12.16 | https://kaist.ac.kr/news/html/news/?mng_no=71430&mode=V |
| 참고 | Low-temperature growth of sub-10 nm SnS nanopillars for multilevel memory (논문) | Nature Nanotechnology | 2026.12.14 게재 승인 | https://doi.org/10.1038/s41565-026-02347-2 |
| 주요뉴스 3 | 글항아리 이은혜 공동대표, 'AI 가짜 번역가' 논란에 사임 | 연합뉴스 | 2026.12.16 14:00 | https://www.yna.co.kr/view/AKR20261216112600005 |
| 참고 | [단독] AI로 ‘딸깍 번역’, 김○○ 가짜 번역가…저자도 몰랐다 | 한겨레 | 2026.12.08 | https://www.hani.co.kr/arti/society/labor/1291141.html |
| 참고 | 글항아리, ‘AI 번역 은폐’ 논란 확산…“신간 출고 중지”(종합) | 연합뉴스 | 2026.12.09 | https://www.yna.co.kr/view/AKR20261209049351005 |
| 참고 | 유명 출판사가 내세운 번역가 ‘김주헌’ 가짜였다… AI로 번역 후 저자에도 안 알려 | 한국일보 | 2026.12.09 | https://www.hankookilbo.com/news/article/A2026120913540000513 |
| 주요뉴스 4 | 취업자 5개월 만에 최소폭 증가…청년 고용률 2020년 이후 최저(종합) | 연합뉴스 | 2026.12.16 08:44 | https://www.yna.co.kr/view/AKR20261216020752002 |
| 참고 | 취업자 증가폭 9만명대로 축소…청년 고용률 31개월 연속 하락(종합) | 아시아경제 | 2026.12.16 | https://view.asiae.co.kr/article/2026121609040638432 |
| 참고 | 청년 고용률 43.2%… 정부, 새 일자리 공모 | 디지털타임스 | 2026.12.16 | https://www.dt.co.kr/article/12100865 |
| 참고 | ‘26.11월 취업자수는 9.4만명 증가…청년 쉬었음 10개월 연속 감소 | 고용노동부 | 2026.12.16 | https://moel.go.kr/news/enews/report/enewsView.do?news_seq=20426 |
| 사설 | [사설] 경기 개선에도 일자리는 냉골, 정책 대응 강화해야 | 한겨레 | 2026.12.16 18:27 | https://www.hani.co.kr/arti/opinion/editorial/1292335.html |
| 영자 1 | Why struggle still matters in an age of AI-driven convenience | The Korea Times | 2026.12.16 12:20 KST | https://www.koreatimes.co.kr/opinion/20261216/why-struggle-still-matters-in-an-age-of-ai-driven-convenience |
| 영자 2 | Lee, Trump to hold 4th bilateral summit at Mar-a-Lago Friday | The Korea Times | 2026.12.16 09:47 KST | https://www.koreatimes.co.kr/foreignaffairs/20261216/lee-trump-to-hold-bilateral-summit-friday |
| 한 줄 1 | 미중 정상, 반도체 분야 협력 합의…“중국에 더 많은 반도체 수출 용의” | 연합뉴스 | 2026-12-16 | https://www.yna.co.kr/view/AKR20261216104552083 |
| 한 줄 2 | 겨울에도 고온다습…경남 곶감 40％ 피해·피해액 201억원 추산 | 연합뉴스 | 2026-12-16 | https://www.yna.co.kr/view/AKR20261216093500052 |
| 한 줄 3 | 코스피, 간신히 반등해 5,000선 사수…코스닥 1% 하락 | 연합뉴스 | 2026-12-16 | https://www.yna.co.kr/view/AKR20261216139551008 |
| 한 줄 4 | 인제산지 등 강원 6곳 대설주의보 | 연합뉴스 | 2026-12-16 | https://www.yna.co.kr/view/AKR20261216174600527 |

## 오늘의 내용 출처 (2026-12-16 제1호)

| 구분 | 제목 | 언론사 | 발행 | 원문 |
| --- | --- | --- | --- | --- |
| 주요뉴스 1 | 전화·예약·민원까지 척척…'모두의 AI' 오늘 서비스 개시 | 연합뉴스 | 2026.12.15 06:01 | https://www.yna.co.kr/view/AKR20261214157600017 |
| 참고 | 전화·KTX 예매는 척척, 검색·답변은 삐걱…'모두의AI' 첫날(종합) | 뉴스1 | - | https://www.news1.kr/it-science/internet-platform/6387906 |
| 참고 | [써보니] 대신 전화걸고 예매하는 모두의AI…제각각 서비스에 노인 불편도 | 연합뉴스 | - | https://www.yna.co.kr/view/AKR20261215124500017 |
| 참고 | 전화 걸어 시황 묻고 카톡으로 등본 발급…‘모두의 AI’ 써보니 | 조선일보 | - | https://www.chosun.com/economy/tech_it/2026/12/15/LQ6JNXDI6VGSNPFN6KCIEEKEZE/ |
| 참고 | '모두의 AI'에 맡긴 내 정보·예약…권리와 책임은 어디까지? | 연합뉴스 | - | https://www.yna.co.kr/view/AKR20261215160800017 |
| 주요뉴스 2 | [사이테크+] "열대 두꺼운 구름, 낮에 줄고 밤에 늘어…지구온난화 증폭" | 연합뉴스 | 2026.12.16 00:00 | https://www.yna.co.kr/view/AKR20261215153500009 |
| 참고 | More clouds after dark, fewer by day: How a tropical shift adds to global warming | Phys.org | - | https://phys.org/news/2026-12-clouds-dark-day-tropical-shift.html |
| 참고 | Surface Warming Amplified by Observed Diurnal Cycle Change of Tropical Deep Convection (논문) | Nature Geoscience | - | https://www.nature.com/articles/s41561-026-02153-4 |
| 참고 | 역대 가장 따뜻한 12월…두 배 무거운 ‘습설’ 주의 | SBS | - | https://news.sbs.co.kr/news/endPage.do?news_id=N1008894487 |
| 주요뉴스 3 | 교육부-EBS, 진로·학업설계 컨설팅 성과공유회 개최 | 조선에듀 | 2026.12.15 10:47 | https://edu.chosun.com/site/data/html_dir/2026/12/15/2026121580054.html |
| 참고 | AI 진로상담부터 반도체 체험까지…교육부, 전국 진로교육 성과공유회 개최 | 뉴스핌 | - | https://newspim.com/news/view/20261216000112 |
| 참고 | AI·반도체 체험부터 창업체험까지… 미래 인재 키우는 진로교육 한자리에 | 파이낸셜뉴스 | - | https://www.fnnews.com/news/202612161333377816 |
| 주요뉴스 4 | 배달앱 수수료 상한제 제동…점주·라이더도 반발 | 조선비즈 | 2026.12.15 14:56 | https://www.chosun.com/economy/smb-venture/2026/12/15/GFRTGZLBMNRGCZDFMEYGENJUMU/ |
| 참고 | 2만원 팔아도 3000원은 수수료?…배달앱 규제 결국 무산 | 한국경제 | - | https://www.hankyung.com/article/202612147620g |
| 참고 | 배달앱 수수료 규제법 연내 입법 무산…'15% 상한제' 이해 충돌 | 연합뉴스 | - | https://www.yna.co.kr/view/AKR20261212026100030 |
| 참고 | 배달앱 수수료 상한제…자영업자도 반발 "무료배달 사라지면 주문 끊겨" | 파이낸셜뉴스 | - | https://www.fnnews.com/news/202612161716240313 |
| 사설 | [사설]'모두의 AI' 안방용에 그치지 말고 세계로 나가야 | 아시아경제 | 2026.12.15 11:00 | https://www.asiae.co.kr/article/opinion-editorial/2026121509305164163 |
| 영자 1 | Korea's gov't-backed AI services off to a rocky start | The Korea Times | 2026.12.15 16:44 KST | https://www.koreatimes.co.kr/business/tech-science/20261215/koreas-govt-backed-ai-services-off-to-rocky-start |
| 영자 2 | CSAT perfect scorer says his mom's only advice was 'never give up' | The Korea Times | 2026.12.15 15:26 KST | https://www.koreatimes.co.kr/southkorea/education/20261215/csat-perfect-scorer-says-his-moms-only-advice-was-never-give-up |
| 한 줄 1 | 서울대 연구진이 구글 딥마인드와 대등한 성능의 AI 기상 예측 모델 ‘아스트라 웨더’를 개발했다. 학습에 드는 연산 자원은 약… | 전자신문 | 2026-12-16 | https://www.etnews.com/20261216000196 |
| 한 줄 2 | 교육부가 17~18일 경기 고양 킨텍스에서 ‘2026년 전국 진로교육 성과공유회’를 연다. SK하이닉스의 ‘AI 반도체 드림 … | 뉴스핌 | 2026-12-16 | https://newspim.com/news/view/20261216000112 |
| 한 줄 3 | 그린피스 분석 결과, 강한 엘니뇨가 온 겨울에는 하루 10㎜ 이상 비가 온 날이 평년보다 최대 1.7배 많았다. 폭우와 폭설이… | 연합뉴스 | 2026-12-16 | https://www.yna.co.kr/view/AKR20261216136600004 |
| 한 줄 4 | 서울시가 외국인 가정의 초등학교 입학 안내를 32개 언어로 제공한다. 입학 절차부터 한국어 수업, 다국어 강사 지원까지 안내한… | The Korea Times | 2026-12-15 | https://www.koreatimes.co.kr/southkorea/globalcommunity/20261215/seoul-to-offer-elementary-school-enrollment-guidance-in-32-languages |

> 기사 본문은 원문을 그대로 전재하지 않고, 핵심 사실과 논지를 충실히 정리한 청소년 눈높이 요약·해설과 짧은 직접 인용으로 새로 썼습니다. 원문의 저작권은 각 언론사에 있습니다.

## 로컬에서 열기

```bash
cd teen-news
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/ 열기
```

`index.html`을 파일로 직접 더블클릭하면(`file://`) 브라우저가 JSON 불러오기를 막으므로 위처럼 간단한 HTTP 서버로 엽니다.

## GitHub Pages 배포

이미 `winterbear1230/teen-news` 저장소의 `main` 브랜치로 배포되어 있습니다.

- 주소: `https://winterbear1230.github.io/teen-news/`
- 배포 방식: GitHub Pages `Deploy from a branch` → `main` / `(root)`, `.nojekyll` 포함
- 수정 후 다시 올리기:

```bash
cd teen-news
git add -A
git commit -m "변경 내용"
git push origin main
```

## 제호(마스트헤드)

- 한글 제호 **아침의 시선** (Noto Serif KR 계열 명조 900, ‘시선’은 먹빛 주홍 강조), 영문 제호 **THE TEEN TIMES**, 붉은 낙관 **讀**, 슬로건 **“매일 아침 7시, 세상을 읽는 청소년의 시선”**, 상단 괘선에 **제1호 · 발행일(2026년 12월 16일 수요일)**을 함께 배치했습니다.
- 호수를 바꾸면 제호 아래 날짜·호수 표기가 자동으로 바뀝니다.

## 검증 기록 — 2026-12-20 제5호

- `python3 scripts/validate_issue.py data/2026-12-20.json`: 스키마·필수 필드·id 중복 검사 통과(주요 뉴스 4편·사설 1편·영자 2편·한 줄 4건)
- 주요 뉴스·사설의 `mainSentences` 10개 모두 해당 `body`·`summaryParas` 문단 안에 글자 그대로 포함되는지 확인
- 영자 기사 `vocab` 20개(양쪽 10개씩)의 `forms` 전체가 영어 본문에서 단어 경계로 형광펜 처리되는지 확인(32곳: en-1 13곳·en-2 19곳), `paragraphs`와 `translation` 문단 수 일치(9·9문단)
- 기사·사설·참고 기사·한 줄 뉴스의 원문 링크 26개 모두 HTTP 200 응답(확인 중 봇 차단으로 열리지 않던 phys.org·랑펀미디어 링크는 Open Access Government·Earth.com으로 교체)
- `data/latest.json`이 `data/2026-12-20.json`과 바이트 단위로 동일, `data/index.json`의 `latest`=`2026-12-20` 및 최신순 `issues` 5개 확인
- 라이브(`https://winterbear1230.github.io/teen-news/`): `data/2026-12-20.json`·`data/latest.json`·`data/index.json` 모두 HTTP 200, 제5호·2026년 12월 20일 일요일 표시·섹션 탭 전체 7 / 주요뉴스 4 / 사설 1 / 영자타임즈 2 / 한 줄 4건
- 라이브 상호작용 확인: 주요뉴스 1번·사설의 `🖍️ 중심문장` 클릭 시 `mark.main-hl` 4곳(각 2곳) 표시, 영자 1·2번 `📖 한국어 해석 보기` 클릭 시 문단별 해석 9개씩(합계 18개) 표시, 영자 기사 어휘 형광펜 32곳(고유 어휘 20개)·단어장 카드 20개 표시
- 스크린샷: `/workspace/teen-news-verification/v5/live_2026-12-20.png`, `/workspace/teen-news-verification/v5/live_2026-12-20_top.png`

## 검증 기록 — 2026-12-19 제4호

- `python3 scripts/validate_issue.py data/2026-12-19.json`: 스키마·필수 필드·id 중복 검사 통과(주요 뉴스 4편·사설 1편·영자 2편·한 줄 4건)
- 주요 뉴스·사설의 `mainSentences` 10개 모두 해당 `body`·`summaryParas` 문단 안에 글자 그대로 포함되는지 확인
- 영자 기사 `vocab` 20개(양쪽 10개씩)의 `forms` 전체가 영어 본문에서 단어 경계로 형광펜 처리되는지 확인(23곳), `paragraphs`와 `translation` 문단 수 일치(10·9문단)
- 기사·사설·참고 기사·한 줄 뉴스의 원문 링크 27개 모두 HTTP 200 응답
- `data/latest.json`이 `data/2026-12-19.json`과 바이트 단위로 동일, `data/index.json`의 `latest`=`2026-12-19` 및 최신순 `issues` 4개 확인
- 라이브(`https://winterbear1230.github.io/teen-news/`): `data/2026-12-19.json`·`data/latest.json`·`data/index.json` 모두 HTTP 200, 제4호 표시·섹션 탭 전체 7 / 주요뉴스 4 / 사설 1 / 영자타임즈 2 / 한 줄 4건
- 라이브 상호작용 확인: 주요뉴스 1번 `🖍️ 중심문장` 클릭 시 `mark.main-hl` 2곳 표시, 영자 1번 `📖 한국어 해석 보기` 클릭 시 문단별 해석 10개 표시(버튼이 `한국어 해석 숨기기`로 전환), 영자 기사 어휘 형광펜 23곳(고유 어휘 20개)·단어장 카드 20개 표시
- 스크린샷: `/workspace/teen-news-verification/v4/live_2026-12-19.png`

## 검증 기록 — 2026-12-18 제3호

- `python3 scripts/validate_issue.py data/2026-12-18.json`: 스키마·필수 필드·id 중복 검사 통과(주요 뉴스 4편·사설 1편·영자 2편·한 줄 4건)
- 검증기(`scripts/validate_issue.py`)를 호수 고정값 대신 파일명 날짜·호수·`index.json` 라벨과 대조하도록 일반화(제1~3호 모두 통과 확인)
- 주요 뉴스·사설의 `mainSentences` 10개 모두 해당 `body`·`summaryParas` 문단 안에 글자 그대로 포함되는지 확인
- 영자 기사 `vocab` 20개(양쪽 10개씩)의 `forms` 전체가 영어 본문에서 단어 경계로 형광펜 처리되는지 확인, `paragraphs`와 `translation` 문단 수 일치(6·7문단)
- 기사·사설·참고 기사·한 줄 뉴스의 원문 링크 24개 모두 HTTP 200 응답
- `data/latest.json`이 `data/2026-12-18.json`과 바이트 단위로 동일, `data/index.json`의 `latest`=`2026-12-18` 및 최신순 `issues` 3개 확인
- 라이브(`https://winterbear1230.github.io/teen-news/`) 확인: `data/2026-12-18.json`·`data/latest.json`·`data/index.json` 모두 HTTP 200, 제3호 표시·섹션 탭 전체 7 / 주요뉴스 4 / 사설 1 / 영자타임즈 2 / 한 줄 4건
- 라이브 상호작용 확인: 주요뉴스 1번과 사설의 `🖍️ 중심문장` 클릭 시 `mark.main-hl` 각 2곳(합계 4곳) 표시, 영자 1번 `📖 한국어 해석 보기` 클릭 시 문단별 해석 6개 표시, 영자 기사 어휘 형광펜 22곳(고유 어휘 20개)·단어장 카드 20개 표시
- 스크린샷: `/workspace/teen-news-verification/v4/live_2026-12-18.png`

## 검증 기록 — 2026-12-17 제2호

- `python3 scripts/validate_issue.py data/2026-12-17.json`: 스키마·필수 필드·id 중복 검사 통과(주요 뉴스 4편·사설 1편·영자 2편·한 줄 4건)
- 주요 뉴스·사설의 `mainSentences` 10개 모두 해당 `body`·`summaryParas` 문단 안에 글자 그대로 포함되는지 코드로 확인
- 영자 기사 `vocab` 20개(양쪽 10개씩)의 `forms`가 영어 본문에 실제로 등장하는지 확인, `paragraphs`와 `translation` 문단 수 일치
- 기사·사설·참고 기사·한 줄 뉴스의 원문 링크 22개 모두 HTTP 200 응답
- `data/latest.json`이 `data/2026-12-17.json`과 바이트 단위로 동일, `data/index.json`의 `latest`=`2026-12-17` 및 최신순 `issues` 배열 확인
- 라이브(`https://winterbear1230.github.io/teen-news/`) 확인: 제2호 표시·섹션 탭 전체 7 / 주요뉴스 4 / 사설 1 / 영자타임즈 2, 주요뉴스 1번과 사설의 `🖍️ 중심문장` 클릭 시 `mark.main-hl` 2곳 표시(다시 클릭하면 해제), 영자 1번 `📖 한국어 해석 보기` 클릭 시 문단별 해석 6개 표시, 영자 기사 어휘 형광펜 20개 표시
- 스크린샷: `/workspace/teen-news-verification/v3/live_2026-12-17.png`

## 검증 기록 (`/workspace/teen-news-verification/v2/report.json`)

- 로컬 HTTP 서버에서 Chromium(Playwright)으로 검증: **46개 항목 모두 통과**, 콘솔 오류 0건, 페이지 오류 0건, 실패 요청 0건
- X 표시 문구 삭제 확인: 상단 괘선(`제1호`·날짜만), 제호 아래 긴 안내 문구, 툴바 아래 요약 안내 줄, 섹션 부연 설명 모두 없음
- 중심문장 형광펜: 주요 뉴스 4편·사설 1편에서 `🖍️ 중심문장` 클릭 시 `mark.main-hl` 2개 표시, 다시 클릭 시 0개로 해제 확인
- 단어장 발음: 20개 어휘 카드 모두 `🔊` 버튼, 모의 `speechSynthesis`에서 `en-US`·`rate 0.85`로 단어가 읽히는지 확인
- 새 콘텐츠: ‘모두의 AI’, 열대 구름 온난화, 진로·학업 설계 컨설팅, 배달앱 수수료 상한제, 아시아경제 사설, Korea Times 영자 기사 2편(모두의 AI 첫날, 수능 만점자)
- 음성 품질: 모의 음성 목록에서 한국어는 `Microsoft SunHi Online (Natural)`, 영어는 `Microsoft Aria Online (Natural)`가 우선 선택되는지 확인
- 문장 단위 낭독: 뉴스1을 29개 문장 조각으로 나누고, 조각 간 간격이 약 180ms(40ms 모의 발화 + 140ms 쉼)인지 확인
- 회귀 확인: 기사 듣기(`ko-KR`), 한국어 해석 토글, 어휘 형광펜, 탭 전환, 음성 미지원 환경 안내·비활성화
- 모바일(390×844) 가로 넘침 없음(형광펜·단어장 상태 포함)
- 스크린샷: `preview_desktop.png`, `preview_mobile.png` (추가 캡처는 `/workspace/teen-news-verification/v2/`)
