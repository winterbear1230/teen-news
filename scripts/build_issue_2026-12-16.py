# -*- coding: utf-8 -*-
"""2026-12-16 호(제1호) 데이터를 생성한다. (2026-12-15~16 실제 기사 기준, 중3·고1 수준)
실행: python3 scripts/build_issue_2026-12-16.py
"""
import json
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
os.makedirs(DATA, exist_ok=True)

issue = {
    "issue": {
        "id": "2026-12-16",
        "date": "2026-12-16",
        "weekday": "수요일",
        "edition": 1,
        "masthead": "아침의 시선",
        "englishName": "THE TEEN TIMES",
        "slogan": "매일 아침 7시, 세상을 읽는 청소년의 시선",
        "tagline": "수능·논술 청소년 신문 — 아침 7시, 오늘의 시사를 읽고 듣습니다",
        "publishedAt": "2026-12-16T07:00:00+09:00",
        "updatedAt": "2026-12-16T18:00:00+09:00",
        "note": "이 호의 모든 기사는 2026년 12월 15~16일 보도된 실제 기사를 바탕으로 중3·고1 눈높이에 맞게 정리했습니다. 원문 출처 링크를 함께 확인하세요.",
    },
    # ─────────────────────────────── 주요 뉴스 ───────────────────────────────
    "news": [
        {
            "id": "news-1",
            "category": "과학·IT",
            "catKey": "tech",
            "title": "전화·카톡으로 기차표 예매까지…‘모두의 AI’ 서비스 시작",
            "source": "연합뉴스",
            "date": "2026-12-15",
            "time": "06:01",
            "url": "https://www.yna.co.kr/view/AKR20261214157600017",
            "sourceTitle": "전화·예약·민원까지 척척…'모두의 AI' 오늘 서비스 개시",
            "related": [
                {
                    "source": "뉴스1",
                    "title": "전화·KTX 예매는 척척, 검색·답변은 삐걱…'모두의AI' 첫날(종합)",
                    "url": "https://www.news1.kr/it-science/internet-platform/6387906",
                },
                {
                    "source": "연합뉴스",
                    "title": "[써보니] 대신 전화걸고 예매하는 모두의AI…제각각 서비스에 노인 불편도",
                    "url": "https://www.yna.co.kr/view/AKR20261215124500017",
                },
                {
                    "source": "조선일보",
                    "title": "전화 걸어 시황 묻고 카톡으로 등본 발급…‘모두의 AI’ 써보니",
                    "url": "https://www.chosun.com/economy/tech_it/2026/12/15/LQ6JNXDI6VGSNPFN6KCIEEKEZE/",
                },
                {
                    "source": "연합뉴스",
                    "title": "'모두의 AI'에 맡긴 내 정보·예약…권리와 책임은 어디까지?",
                    "url": "https://www.yna.co.kr/view/AKR20261215160800017",
                },
            ],
            "summary": "정부가 지원하고 SK텔레콤·KT·카카오가 함께 만든 국민 AI 서비스 ‘모두의 AI’가 12월 15일 오전 10시 문을 열었다. 전화·문자·카카오톡처럼 익숙한 방법으로 AI에 말을 걸어 기차표 예매, 증명서 발급, 식당에 대신 전화 걸기 같은 일을 맡길 수 있다.",
            "keyPoints": [
                "SKT ‘에이닷올’·KT ‘이음큐브’·카카오 ‘톡톡박사’ 3종 출시…기본 기능은 무료",
                "전화 대신 걸기, KTX 승차권 예매, 공공 증명서 79종 발급 등 실제 ‘일’을 대신 처리",
                "정부 내년 2,500억 원 투입…출시 첫날 접속 몰려 일부 오류와 불편도",
            ],
            "mainSentences": [
                "정부가 지원하고 SK텔레콤·KT·카카오가 각각 컨소시엄을 이뤄 만든 대국민 AI 서비스 ‘모두의 AI’가 12월 15일 오전 10시부터 정식 서비스를 시작했다.",
                "기존 AI 챗봇이 질문에 답만 했다면, ‘모두의 AI’는 실제 업무를 대신 처리하는 ‘에이전트’를 내세운다.",
            ],
            "body": [
                "인공지능(AI)에게 부탁해서 전화를 걸고 기차표를 예매하는 ‘국민 AI 비서’ 시대가 열렸다. 정부가 지원하고 SK텔레콤·KT·카카오가 각각 컨소시엄을 이뤄 만든 대국민 AI 서비스 ‘모두의 AI’가 12월 15일 오전 10시부터 정식 서비스를 시작했다. 민간 기업이 서비스를 개발하고 정부가 예산과 인프라를 지원하는 방식이다.",
                "서비스는 세 가지다. SK텔레콤의 ‘에이닷올’은 앱에서 대상과 용건을 확인한 뒤 이용자 본인의 전화번호로 대신 전화를 걸어 약속을 조율한다. KTX 승차권을 예매하거나 주민등록등본 같은 공공 증명서 79종을 발급받을 수도 있다. 앱을 설치하기 어렵다면 1532-1000번으로 전화해 질문할 수 있다. KT의 ‘이음큐브’는 부동산·금융·교육·복지·공공행정 등 7개 생활 영역의 AI 비서를 연결하고, 전화(100번)나 TV로도 쓸 수 있다. 카카오의 ‘톡톡박사’는 카카오톡에서 바로 대화하며 기차표 예매, 증명서 발급, 한글 문서 편집 등을 돕는다.",
                "기존 AI 챗봇이 질문에 답만 했다면, ‘모두의 AI’는 실제 업무를 대신 처리하는 ‘에이전트’를 내세운다. 세 회사는 자체 평가에서 해외 무료 AI 서비스의 90% 안팎 또는 그 이상의 성능을 냈다고 밝혔다. 전화·문자·메신저·TV처럼 누구나 익숙한 방법으로 쓸 수 있다는 점도 장점으로 꼽힌다. 그러나 출시 첫날 기대와 우려가 함께 나왔다. 접속이 몰리면서 일부 서비스에서 오류가 생겼고, 어르신들은 작은 글씨와 긴 설명이 불편하다고 지적했다.",
                "정부는 범용 챗봇과 공공서비스를 이용량 제한 없이 무료로 제공하고, 2030년까지 지원하겠다고 밝혔다. 내년 예산은 2,500억 원이다. 다만 AI가 대신 예약하고 결제하는 만큼 개인정보 보호, 잘못된 예약에 대한 책임, 다른 기업과의 공정한 경쟁 같은 과제도 남아 있다. AI가 일상의 ‘비서’가 될수록 기술의 편리함만큼 신뢰와 안전을 어떻게 지킬지도 함께 따져 봐야 한다.",
            ],
            "quote": {
                "text": "AI가 실제 행동하는 만큼 이용자의 확인과 승인, 신뢰와 안전을 중요한 원칙으로 두고 서비스를 발전시켜 나가겠습니다.",
                "who": "정재헌 SK텔레콤 대표 (머니투데이, 2026.12.14.)",
            },
            "background": [
                {
                    "term": "에이전트 AI",
                    "desc": "질문에 답하는 챗봇을 넘어, 이용자가 맡긴 일을 대신 실행하는 AI다. 예약·결제·전화처럼 실제 행동이 따라오므로 이용자의 확인과 승인 절차가 중요하다.",
                },
                {
                    "term": "왜 전화·카톡일까",
                    "desc": "앱 설치나 복잡한 명령어가 어려운 어르신과 디지털 취약계층도 평소 쓰는 전화·문자·TV·카카오톡으로 AI를 쓸 수 있게 하자는 취지다. ‘디지털 격차’를 줄이는 것이 목표다.",
                },
                {
                    "term": "API와 MCP",
                    "desc": "서로 다른 앱과 시스템이 데이터를 주고받기로 약속한 연결 통로다. AI가 공공서비스나 예매 시스템에 연결되려면 이런 약속이 필요하며, 연결된 범위 안에서만 일을 처리할 수 있다.",
                },
                {
                    "term": "데이터 주권",
                    "desc": "국민의 행정·개인 정보가 해외 서비스로 흘러가지 않도록 국내 기술로 처리하자는 개념이다. 공공서비스를 어느 AI에 열어 줄지도 이와 연결된 논쟁거리다.",
                },
            ],
            "discussion": [
                "AI가 나를 대신해 예약·전화를 한다면, 어느 단계까지 자동으로 맡기고 어느 단계에서 사람이 확인해야 할까?",
                "AI 비서가 편리함을 주는 만큼 개인정보 침해나 잘못된 예약 같은 위험도 커진다. 피해가 생겼을 때 책임은 이용자·기업·정부 중 누구에게 어떻게 나눠야 할까?",
                "‘모두의 AI’가 대기업 3곳에 집중 지원한다는 비판과, 국산 AI를 키워야 한다는 주장이 맞선다. 공정한 경쟁과 산업 육성을 함께 이루려면 어떤 조건이 필요할까?",
                "어르신도 쉽게 쓸 수 있도록 전화·TV로 AI를 연결하는 정책은 어떤 점에서 의미가 있을까? 반대로 새로운 소외가 생기지 않으려면 무엇을 보완해야 할까?",
            ],
            "keywords": ["모두의 AI", "에이전트 AI", "에이닷올", "톡톡박사", "이음큐브", "디지털 격차", "API"],
        },
        {
            "id": "news-2",
            "category": "과학·환경",
            "catKey": "science",
            "title": "낮엔 줄고 밤엔 늘어난 열대 구름…지구온난화를 더 키운다",
            "source": "연합뉴스",
            "date": "2026-12-16",
            "time": "00:00",
            "url": "https://www.yna.co.kr/view/AKR20261215153500009",
            "sourceTitle": "[사이테크+] \"열대 두꺼운 구름, 낮에 줄고 밤에 늘어…지구온난화 증폭\"",
            "related": [
                {
                    "source": "Phys.org",
                    "title": "More clouds after dark, fewer by day: How a tropical shift adds to global warming",
                    "url": "https://phys.org/news/2026-12-clouds-dark-day-tropical-shift.html",
                },
                {
                    "source": "Nature Geoscience",
                    "title": "Surface Warming Amplified by Observed Diurnal Cycle Change of Tropical Deep Convection (논문)",
                    "url": "https://www.nature.com/articles/s41561-026-02153-4",
                },
                {
                    "source": "SBS",
                    "title": "역대 가장 따뜻한 12월…두 배 무거운 ‘습설’ 주의",
                    "url": "https://news.sbs.co.kr/news/endPage.do?news_id=N1008894487",
                },
            ],
            "summary": "열대 지방에서 두꺼운 구름이 낮에는 줄고 밤에는 늘어나는 변화가 관측됐다. 독일 함부르크대 연구팀은 이 변화가 지구온난화를 더 키우는 ‘양의 피드백’으로 작용한다는 분석을 내놨다.",
            "keyPoints": [
                "2000~2024년 위성 관측 분석…지표면 온도가 오를수록 열대 심층 대류 구름이 낮에 줄고 밤에 늘어",
                "낮에 반사되던 태양 빛이 줄어 지구가 열을 더 흡수…1℃ 상승 때 1㎡당 약 0.12W 추가",
                "기후 모델이 놓쳤던 ‘구름이 나타나는 시각’ 변화…장기 추세 확인은 더 필요",
            ],
            "mainSentences": [
                "그런데 지구온난화로 열대 지방의 두꺼운 구름이 낮보다 밤에 더 많이 생기는 방향으로 바뀌고 있다는 연구 결과가 나왔다.",
                "이 변화는 지구온난화를 더욱 증폭시키는 ‘양의 피드백’으로 작용할 수 있다.",
            ],
            "body": [
                "구름은 지구의 온도를 조절하는 ‘이불’과 ‘우산’ 같은 역할을 한다. 두꺼운 구름은 낮에는 햇빛을 우주로 반사해 지표면을 식히지만, 밤에는 땅에서 빠져나가는 열을 붙잡아 둔다. 그런데 지구온난화로 열대 지방의 두꺼운 구름이 낮보다 밤에 더 많이 생기는 방향으로 바뀌고 있다는 연구 결과가 나왔다.",
                "독일 함부르크대 야코프 도이틀로프 박사팀은 12월 16일(한국 시각) 국제 학술지 ‘네이처 지오사이언스’에 이 연구 결과를 발표했다. 연구팀은 2000년부터 2024년까지 25년간의 위성 관측 자료를 기계학습으로 분석해 열대 지역 구름의 양과 높이뿐 아니라 하루 중 언제 나타나는지까지 살폈다. 그 결과 지표면 온도가 오를수록 두껍게 발달하는 대류 구름의 ‘일변화 주기’, 즉 하루 동안의 변화가 낮에 줄고 밤에 늘어나는 쪽으로 달라진 것으로 나타났다.",
                "이 변화는 지구온난화를 더욱 증폭시키는 ‘양의 피드백’으로 작용할 수 있다. 낮에 두꺼운 구름이 줄면 태양 빛을 우주로 반사하는 양이 줄고, 그만큼 지표면에 흡수되는 태양 에너지가 늘어나기 때문이다. 연구팀은 지구 평균기온이 1℃ 오를 때마다 지구 표면 1㎡당 약 0.12와트(W)의 태양복사 에너지가 추가로 흡수되는 것과 같은 효과라고 추산했다. 이는 이미 알려진 구름의 온난화 효과와 비슷한 규모다.",
                "연구팀은 그동안 기후 연구가 구름의 평균 양이나 높이에만 주로 주목해, 구름이 하루 중 언제 나타나는지의 영향은 놓쳤을 수 있다고 지적했다. 다만 이번 연구는 관측 자료에 나타난 자연적인 기온 변동을 분석한 것이라, 장기적인 지구온난화 추세에서도 같은 효과가 나타나는지는 추가로 확인해야 할 과제로 남았다. 우리나라에서도 올해 12월 초 이상 고온과 잦은 겨울비로 기후 변화가 체감되는 가운데, 구름 하나의 변화가 지구의 에너지 균형을 어떻게 바꾸는지 주목된다.",
            ],
            "quote": {
                "text": "이 연구는 지금까지 발견되지 않았던 열대지역 구름의 일변화 주기 변화가 지구온난화에 알려진 것보다 큰 영향을 미칠 수 있음을 시사한다.",
                "who": "야코프 도이틀로프 함부르크대 박사 (연합뉴스, 2026.12.16.)",
            },
            "background": [
                {
                    "term": "구름의 두 얼굴",
                    "desc": "구름은 햇빛을 반사해 지구를 식히는 동시에, 지표가 내보내는 열을 흡수해 덥게도 한다. 어느 쪽 효과가 클지는 구름의 두께·높이·계절·시간대에 따라 달라진다.",
                },
                {
                    "term": "양의 피드백",
                    "desc": "지구가 따뜻해질수록 구름 변화처럼 온난화를 더 키우는 방향으로 작용하는 과정이다. 반대로 온난화를 약화시키는 과정은 ‘음의 피드백’이라고 한다.",
                },
                {
                    "term": "심층 대류 구름",
                    "desc": "적도 부근에서 강한 상승기류를 타고 10km 이상 높이 솟는 두꺼운 구름이다. 열대 지역은 지구 표면의 약 절반을 차지해 이 구름이 기후에 미치는 영향이 크다.",
                },
                {
                    "term": "와트(W)로 비교하기",
                    "desc": "연구팀은 기온이 1℃ 오를 때 1㎡당 약 0.12W가 추가로 흡수된다고 했다. 작은 숫자처럼 보이지만 지구 전체 면적에 곱하면 매우 큰 에너지가 된다.",
                },
            ],
            "discussion": [
                "구름은 지구를 식히는가, 덥게 하는가? 낮과 밤으로 나누어 그 이유를 설명해 보자.",
                "‘지구 평균기온 1℃ 상승’이 우리 일상의 날씨와 농업·에너지 사용에 어떤 변화를 가져올지 구체적인 예를 들어 보자.",
                "이번 연구는 ‘자연적인 기온 변동’을 분석한 것이라 한계를 인정했다. 과학 연구에서 ‘상관관계’와 ‘원인’을 구분하는 것이 왜 중요할까?",
                "과학적 발견이 기후 정책을 뒷받침하려면 어떤 추가 증거가 필요할까? 불확실성을 인정하는 과학적 태도의 장점은 무엇일까?",
            ],
            "keywords": ["기후위기", "지구온난화", "구름", "기후 피드백", "네이처 지오사이언스", "위성 관측", "이상 고온"],
        },
        {
            "id": "news-3",
            "category": "교육·진로",
            "catKey": "society",
            "title": "진로 고민, 현직 교사가 1대1로 답한다…상담 신청 1년 새 4배",
            "source": "조선에듀",
            "date": "2026-12-15",
            "time": "10:47",
            "url": "https://edu.chosun.com/site/data/html_dir/2026/12/15/2026121580054.html",
            "sourceTitle": "교육부-EBS, 진로·학업설계 컨설팅 성과공유회 개최",
            "related": [
                {
                    "source": "뉴스핌",
                    "title": "AI 진로상담부터 반도체 체험까지…교육부, 전국 진로교육 성과공유회 개최",
                    "url": "https://newspim.com/news/view/20261216000112",
                },
                {
                    "source": "파이낸셜뉴스",
                    "title": "AI·반도체 체험부터 창업체험까지… 미래 인재 키우는 진로교육 한자리에",
                    "url": "https://www.fnnews.com/news/202612161333377816",
                },
            ],
            "summary": "교육부와 EBS가 운영하는 ‘진로·학업 설계 컨설팅’ 신청 건수가 올해 약 8,000건으로 지난해 같은 기간의 4배가량 늘었다. 현직 교사가 학생의 적성과 흥미를 살펴 과목 선택과 학습 계획을 1대1로 돕는 공교육 기반 상담 서비스다.",
            "keyPoints": [
                "교육부·EBS ‘진로·학업 설계 컨설팅’ 올해 신청 약 8,000건…전년 동기 대비 4배",
                "현직 교사가 1차 온라인 상담, 필요하면 채팅·화상으로 2차 심화 상담",
                "17~18일 일산 킨텍스 ‘성과공유회’…AI 진로 상담·창업 체험 사례도 공개",
            ],
            "mainSentences": [
                "교육부와 EBS가 함께 운영하는 이 서비스의 신청 건수는 지난해 같은 기간보다 4배가량 늘었다.",
                "AI로 진로를 찾는 시대일수록 학생이 자기 강점과 관심을 분명히 알고, 정보를 스스로 비교·판단하는 힘이 중요해지고 있다.",
            ],
            "body": [
                "중학교에서 고등학교로 올라가며 과목을 고르고 진로를 정하는 일은 학생과 학부모 모두에게 큰 고민이다. 이런 고민을 무료로 상담할 수 있는 ‘진로·학업 설계 컨설팅’에 올해 약 8,000건의 신청이 몰렸다. 교육부와 EBS가 함께 운영하는 이 서비스의 신청 건수는 지난해 같은 기간보다 4배가량 늘었다.",
                "컨설팅은 전국 중·고등학생을 대상으로 한다. 현직 교사가 학생의 적성과 흥미, 희망 진로를 고려해 진로 탐색부터 과목 선택, 교육과정 설계, 학습 방법까지 1대1로 상담한다. 학생과 학부모는 ‘함께학교’ 누리집에서 1차 온라인 상담을 신청할 수 있고, 추가 상담이 필요하면 채팅이나 화상으로 2차 심화 상담을 받을 수 있다. 신청 후 답변을 받기까지 걸리는 시간은 평균 약 4일이었다.",
                "교육부와 EBS는 12월 17~18일 경기 고양시 일산 킨텍스에서 ‘2026년 진로·학업 설계 컨설팅 성과공유회’를 연다. 행사장에서는 우수 상담 사례와 선택과목 안내 영상, 학생과 학부모가 참여할 수 있는 홍보·체험 부스를 만날 수 있다. 같은 행사에서 교육청·학교 담당자를 대상으로 AI 진로교육 모델, AI 진로진학 상담 보조 서비스 ‘진로쌤’, 청소년 진로심리검사 등 디지털 기술을 활용한 진로 지원 프로그램도 소개된다.",
                "올해는 상담 대상과 접근성을 넓히고 현직 교사 중심의 상담 지원체계를 강화한 것이 신청 증가의 바탕이 됐다. 또 2022 개정 교육과정에서는 학생이 상급 학교로 진학하기 전에 학교생활 적응과 진로 탐색을 돕는 ‘진로연계교육’이 강조된다. 전문가들은 진로 상담이 ‘정답을 정해 주는 것’이 아니라 스스로 선택의 근거를 찾도록 돕는 과정이라고 말한다. AI로 진로를 찾는 시대일수록 학생이 자기 강점과 관심을 분명히 알고, 정보를 스스로 비교·판단하는 힘이 중요해지고 있다.",
            ],
            "quote": {
                "text": "진로교육을 통해 모든 학생이 자신의 가능성을 발견하고 각자의 꿈을 실현할 수 있도록 지원해 나가겠다.",
                "who": "유지완 교육부 학교지원관 (뉴스핌, 2026.12.16.)",
            },
            "background": [
                {
                    "term": "고교학점제",
                    "desc": "고등학생이 진로와 적성에 따라 과목을 직접 골라 듣고, 졸업에 필요한 학점을 채우는 제도다. 중학교 때부터 진로 탐색이 중요해진 이유다.",
                },
                {
                    "term": "진로연계교육",
                    "desc": "초등에서 중등, 중등에서 고등처럼 상급 학교로 진학하기 전에 학교생활 적응과 진로 탐색을 돕는 2022 개정 교육과정의 프로그램이다.",
                },
                {
                    "term": "공교육 기반 상담",
                    "desc": "학원이나 사설 컨설팅 대신 교육부·EBS·교육청이 무료로 제공하는 상담이다. 학생·학부모는 ‘함께학교’ 누리집에서 온라인으로 신청한다.",
                },
                {
                    "term": "AI 진로 상담 ‘진로쌤’",
                    "desc": "학생의 학업 설계를 돕는 AI 상담 보조 서비스다. AI가 제시한 정보는 참고자료일 뿐, 최종 선택은 학생과 교사가 함께 판단해야 한다는 지적이 있다.",
                },
            ],
            "discussion": [
                "진로를 정할 때 ‘내가 잘하는 것’, ‘내가 좋아하는 것’, ‘사회에서 필요한 것’ 중 무엇을 가장 먼저 고려해야 할까? 우선순위와 근거를 말해 보자.",
                "고교학점제처럼 과목을 직접 고르는 제도는 학생에게 어떤 기회와 책임을 줄까?",
                "AI 진로 상담을 믿고 중요한 선택을 맡길 수 있을까? AI가 줄 수 있는 도움과 한계는 각각 무엇일까?",
                "진로 정보를 무료로 얻는 공적 상담이 더 많은 학생에게 닿으려면 무엇이 필요할까? 정보 격차가 진로 격차로 이어지지 않으려면 어떻게 해야 할까?",
            ],
            "keywords": ["진로교육", "고교학점제", "진로·학업 설계 컨설팅", "EBS", "과목 선택", "AI 진로상담", "진로연계교육"],
        },
        {
            "id": "news-4",
            "category": "경제·사회",
            "catKey": "economy",
            "title": "배달앱 수수료 15% 상한제, 올해 국회 문턱 못 넘었다…왜?",
            "source": "조선비즈",
            "date": "2026-12-15",
            "time": "14:56",
            "url": "https://www.chosun.com/economy/smb-venture/2026/12/15/GFRTGZLBMNRGCZDFMEYGENJUMU/",
            "sourceTitle": "배달앱 수수료 상한제 제동…점주·라이더도 반발",
            "related": [
                {
                    "source": "한국경제",
                    "title": "2만원 팔아도 3000원은 수수료?…배달앱 규제 결국 무산",
                    "url": "https://www.hankyung.com/article/202612147620g",
                },
                {
                    "source": "연합뉴스",
                    "title": "배달앱 수수료 규제법 연내 입법 무산…'15% 상한제' 이해 충돌",
                    "url": "https://www.yna.co.kr/view/AKR20261212026100030",
                },
                {
                    "source": "파이낸셜뉴스",
                    "title": "배달앱 수수료 상한제…자영업자도 반발 \"무료배달 사라지면 주문 끊겨\"",
                    "url": "https://www.fnnews.com/news/202612161716240313",
                },
            ],
            "summary": "배달앱이 음식점 주인에게 받는 수수료에 상한(15%)을 두려던 법안이 올해 국회에서 처리되지 못했다. 점주 부담을 줄이자는 취지였지만, 자영업자와 배달 라이더, 소비자 모두에게 부담이 옮겨갈 수 있다는 우려가 커진 것이다.",
            "keyPoints": [
                "‘배달앱 수수료 상한제’ 법안 3건, 12월 9일 정무위 소위 안건에서 제외…연내 처리 무산",
                "주문 2만 원의 15%는 3,000원…배달비를 포함할지가 핵심 쟁점",
                "점주·라이더·소비자 모두 우려…무료배달 축소와 배달 단가 하락 우려",
            ],
            "mainSentences": [
                "이 가게 주인의 부담을 줄이기 위해 ‘배달앱 수수료 상한제’ 법안이 추진됐지만, 올해 안에 국회를 통과하기 어려워졌다.",
                "어느 한쪽의 부담을 줄이려면 그 비용이 어디로 옮아가는지, 그리고 가장 약한 위치에 있는 사람에게 불이익이 가지 않는지를 함께 따져 봐야 한다.",
            ],
            "body": [
                "배달 앱으로 음식을 주문하면 소비자는 음식값과 배달비를 내고, 가게 주인은 배달 앱에 중개수수료와 광고비를 낸다. 이 가게 주인의 부담을 줄이기 위해 ‘배달앱 수수료 상한제’ 법안이 추진됐지만, 올해 안에 국회를 통과하기 어려워졌다. 12월 9일 정기국회 마지막 날 열린 국회 정무위원회 법안심사소위에서 관련 법안 3건이 논의 안건에 오르지 못한 것이다.",
                "법안들은 모두 ‘주문 매출액의 15%’를 기준으로 삼지만 내용은 조금씩 다르다. 이강일 의원안은 중개·결제 수수료와 광고비를 합쳐 15%로 제한하고 배달비는 따로 정하자는 것이다. 박정훈 의원안은 점주가 부담하는 배달비까지 합친 총액을 15% 안에 묶는다. 김남근 의원안은 일률적인 상한 대신 수입이 적은 영세 가게에 낮은 수수료율을 적용한다. 주문 금액이 2만 원이면 15%는 3,000원이다. 이 돈 안에 배달비까지 포함하면 실제 배달 비용을 감당하기 어려울 수 있다.",
                "쟁점은 ‘누가 그 비용을 부담하느냐’다. 배달 매출이 많은 점주들은 수수료가 줄어도 무료배달 혜택이 사라지면 주문이 더 줄 수 있다고 우려한다. 배달 라이더들은 수수료를 낮추라는 압박이 배달 단가 인하로 이어질 수 있다며 반대했다. 라이더 400여 명은 청와대 앞에서 집회를 열고 지역에서도 생계에 미칠 영향을 호소했다. 소비자도 무료배달이나 배달비 혜택이 줄어들 수 있다. 학계와 업계에서는 가격을 일률적으로 묶기보다 이해관계자 사이의 자율 협의와 거래 조건 공개를 먼저 해야 한다는 신중론도 나온다.",
                "이번 논의는 ‘좋은 제도’가 의도만으로 완성되지 않는다는 점을 보여 준다. 가게 주인을 돕겠다는 목표가 오히려 라이더와 소비자, 나아가 가게의 매출까지 해칠 수 있기 때문이다. 플랫폼, 점주, 라이더, 소비자는 서로 다른 위치에서 같은 시장을 이용한다. 어느 한쪽의 부담을 줄이려면 그 비용이 어디로 옮아가는지, 그리고 가장 약한 위치에 있는 사람에게 불이익이 가지 않는지를 함께 따져 봐야 한다.",
            ],
            "quote": {
                "text": "수수료 몇백 원 아끼려다 주문의 20~30%를 잃는다면 이 법은 자영업자를 살리는 법이 아니라 죽이는 법입니다.",
                "who": "서울에서 배달 전문점을 운영하는 B씨 (조선비즈, 2026.12.15.)",
            },
            "background": [
                {
                    "term": "수수료 상한제",
                    "desc": "플랫폼이 가게에 받을 수 있는 수수료의 최댓값을 법으로 정하는 제도다. 가격 규제에 해당해 시장의 자율성을 해칠 수 있다는 논란이 있다.",
                },
                {
                    "term": "중개수수료·배달비·광고비",
                    "desc": "주문을 연결해 주는 대가(중개수수료), 라이더에게 가는 배달비, 가게를 더 잘 보이게 하는 광고비다. 실제 가게 부담은 이 셋을 합친 ‘총비용’으로 봐야 한다는 지적이 있다.",
                },
                {
                    "term": "풍선효과",
                    "desc": "수수료를 누르면 플랫폼이 무료배달 축소, 최소주문금액 인상처럼 다른 곳에서 비용을 메우는 현상이다.",
                },
                {
                    "term": "이해관계자",
                    "desc": "같은 문제에 서로 다른 입장을 가진 사람이나 집단이다. 이 문제에서는 플랫폼, 음식점 점주, 배달 라이더, 소비자가 각각 다른 이익을 갖는다.",
                },
            ],
            "discussion": [
                "수수료를 법으로 제한하는 것이 ‘공정한 시장’을 만드는 일일까, 기업의 자유를 지나치게 제약하는 일일까? 근거를 들어 찬반을 말해 보자.",
                "점주를 돕는 정책이 라이더나 소비자에게 부담을 옮긴다면, 정책을 설계할 때 누구의 이익을 우선해야 할까?",
                "‘풍선효과’를 막으려면 수수료뿐 아니라 어떤 정보를 공개하게 해야 할까?",
                "플랫폼 시장에서 소상공인과 소비자를 보호하는 다른 방법(예: 공동구매, 포장 할인, 투명한 정산)에는 무엇이 있을까?",
            ],
            "keywords": ["배달앱", "수수료 상한제", "플랫폼 기업", "자영업자", "배달 라이더", "풍선효과", "공정거래"],
        },
    ],
    # ─────────────────────────────── 오늘의 사설 ───────────────────────────────
    "editorial": {
        "id": "editorial-1",
        "kicker": "오늘의 사설",
        "title": "‘모두의 AI’ 안방용에 그치지 말고 세계로 나가야",
        "source": "아시아경제",
        "date": "2026-12-15",
        "time": "11:00",
        "url": "https://www.asiae.co.kr/article/opinion-editorial/2026121509305164163",
        "sourceTitle": "[사설]'모두의 AI' 안방용에 그치지 말고 세계로 나가야",
        "summary": "아시아경제는 정부와 통신·플랫폼 3사가 선보인 ‘모두의 AI’가 국민의 AI 접근성을 높이는 데서 나아가, 해외에서도 선택받는 서비스로 성장해야 한다고 주장했다. 국산·무료라는 이유만으로는 경쟁력이 없으며, 지속 투자와 공정한 공공서비스 연계가 함께 필요하다고 짚었다.",
        "mainSentences": [
            "그러려면 지속적인 투자가 필요하고, 내년에 투입되는 2,500억 원의 혈세가 국내 서비스 운영비를 보전하는 데 그쳐서는 안 되며 기술 고도화와 해외 진출을 위한 ‘마중물’이 돼야 한다고 주장했다.",
            "자동 접속과 공식 연계는 구분하되 보안과 개인정보 보호 기준을 충족하는 국내외 기업에는 공공서비스 연계 기회를 공정하게 줘야 한다고 촉구했다.",
        ],
        "summaryParas": [
            "사설은 정부와 SK텔레콤·카카오·KT가 15일 전화·문자·카카오톡으로 쓸 수 있는 무료 AI 비서 서비스를 내놓은 것을 두고, 이를 국내 AI 산업의 글로벌 경쟁력을 높이는 계기로 삼아야 한다고 봤다. 이미 오픈AI의 ‘닷츠’, 미국 한인 스타트업의 ‘피클’, 메타의 ‘뮤즈’ 등이 국내에서 경쟁하는 상황에서 ‘국산이거나 무료’라는 이유만으로 선택받을 수 없고, 결국 중요한 것은 사용자 만족이라고 강조했다.",
            "사설은 기차표 예매를 부탁했는데 매진이라는 답만 돌아온다면 AI 비서를 쓸 이유가 없으며, 고속버스나 항공편까지 함께 살펴 목적지에 갈 방법을 찾아 줘야 한다고 예를 들었다. 그러려면 지속적인 투자가 필요하고, 내년에 투입되는 2,500억 원의 혈세가 국내 서비스 운영비를 보전하는 데 그쳐서는 안 되며 기술 고도화와 해외 진출을 위한 ‘마중물’이 돼야 한다고 주장했다.",
            "또한 정부의 지원이 국내 기업의 보호막이 돼서도 안 된다고 짚었다. 코레일이 ‘피클’의 승차권 예매 시스템 자동 접속을 차단한 반면 ‘모두의 AI’ 참여 기업과는 공식 연계에 나서 형평성 논란이 일었는데, 사설은 자동 접속과 공식 연계는 구분하되 보안과 개인정보 보호 기준을 충족하는 국내외 기업에는 공공서비스 연계 기회를 공정하게 줘야 한다고 촉구했다. 안방에서 경쟁을 피하다가는 ‘갈라파고스화’를 자초할 수 있다며, 미국인이 항공권 예매를 우리 AI 비서에 맡기는 날이 와야 한다고 마무리했다.",
        ],
        "claims": [
            "‘모두의 AI’는 국민의 AI 혜택을 넓히는 동시에 해외에서도 선택받는 서비스로 키워야 한다.",
            "국산·무료라는 이유만으로는 국민의 선택을 받을 수 없으며, 사용자 만족을 높이는 지속 투자가 필요하다.",
            "정부 지원은 기업의 보호막이 아니라 기술 고도화와 해외 진출을 위한 마중물이 돼야 하며, 공공서비스 연계 기회는 공정하게 주어야 한다.",
        ],
        "evidence": [
            "이미 오픈AI ‘닷츠’, ‘피클’, 메타 ‘뮤즈’ 등 국내외 AI 비서가 국내에서 경쟁하고 있어 ‘국산·무료’만으로는 선택받기 어렵다.",
            "정부는 내년 ‘모두의 AI’ 사업에 2,500억 원을 투입한다. 사설은 이 돈이 운영비 보전에 그치지 않고 기술 고도화·해외 진출의 마중물이 돼야 한다고 봤다.",
            "코레일이 ‘피클’의 승차권 예매 자동 접속은 막으면서 ‘모두의 AI’ 참여 기업과는 공식 연계를 추진해 형평성 논란이 일었다.",
            "사설은 “기차표 예매를 부탁했는데 매진이라는 답만 돌아온다면 AI 비서를 쓸 이유가 있겠는가”라며 실제 편의성이 중요하다고 꼬집었다.",
        ],
        "counterpoints": [
            "정부가 지원하는 ‘모두의 AI’와 외산·민간 AI를 같은 기준으로 비교하기는 이르다는 반론이 있다. 출시 초기 오류는 서비스 완성도 문제이지 국산 AI 기술의 한계로 단정하기 어렵다는 지적도 있다.",
            "‘보안과 개인정보 보호 기준’을 충족한 기업에만 공공서비스를 열자는 주장은 합리적이지만, 그 기준을 누가 어떻게 정하느냐에 따라 대기업 편중이 오히려 굳어질 수 있다는 우려도 있다.",
            "해외 진출을 강조하는 만큼, 먼저 국내에서 어르신·디지털 취약계층이 실제로 쓸 수 있게 만드는 것이 우선이라는 반론도 가능하다.",
        ],
        "issues": [
            "‘국산 AI’를 정부가 지원해야 하는 이유는 무엇일까? 산업 육성과 시장 경쟁 중 무엇을 우선해야 할까?",
            "공공서비스(코레일 예매 등)를 민간 AI에 어느 범위까지 열어 줘야 할까? ‘공정한 연계 기준’은 누가 정해야 할까?",
            "세금 2,500억 원을 넣어 AI를 지원하는 것이 정당화되려면 어떤 성과를 어떻게 측정해야 할까?",
            "기술 기업이 해외에서 경쟁력을 갖추려면 ‘안방 시장 보호’와 ‘글로벌 경쟁’ 중 어느 전략이 더 효과적일까?",
        ],
        "keywords": ["모두의 AI", "글로벌 경쟁력", "공공서비스 연계", "형평성", "갈라파고스화", "혈세", "AI 산업"],
    },
    # ─────────────────────────────── 영자 타임즈 ───────────────────────────────
    "english": [
        {
            "id": "en-1",
            "source": "The Korea Times",
            "date": "2026-12-15",
            "time": "16:44 KST",
            "byline": "By Lee Gyu-lee and Hyun Jin-hyeok",
            "title": "Korea's gov't-backed AI services off to a rocky start",
            "url": "https://www.koreatimes.co.kr/business/tech-science/20261215/koreas-govt-backed-ai-services-off-to-rocky-start",
            "summary": "The government's three AI agent services — SK Telecom's A.ll, KT's EeumCube and Kakao's Dr. TalkTalk — launched Tuesday, but users quickly reported technical glitches and limited functions, raising questions about their readiness.",
            "paragraphs": [
                "South Korea's government-backed AI services are off to a rocky start. Three services — SK Telecom's A.ll, KT's EeumCube and Kakao's Dr. TalkTalk — launched on Tuesday under the \"AI for All\" initiative. They are designed to help people use AI through familiar tools such as phone calls, text messages, TV and KakaoTalk.",
                "However, users soon reported technical glitches. Some had trouble signing up, while others waited a long time on loading screens or received error messages on A.ll. There were also gaps between the advertised features and what users could actually do. KT's EeumCube sent users to the state railroad operator's website when they asked about train schedules, and Kakao's Dr. TalkTalk was not available through the Friends tab.",
                "A.ll lets users make calls on their behalf, but the feature is only available to SK Telecom subscribers for now. In a test, the AI successfully called a person and asked about lunch plans. Yet after the person answered, the service did not relay the response even after about two minutes. Dr. TalkTalk handled KTX train searches and bookings well, but its English-language support was limited.",
                "The services work differently from foreign AI agents. Overseas agents often use virtual computers to move through websites and apps much as a human would. The Korean services rely mainly on direct connections with partner companies, called APIs and MCP. This approach lets the agents retrieve information and perform specific tasks through integrated services, but their actions are limited to the functions already arranged with partners.",
                "The Ministry of Science and ICT has set aside 250 billion won for the project next year. Choi Byung-ho, a research professor at Korea University, said it is too early to compare the new services with those of U.S. tech giants. \"Because this is a public service funded by taxpayers, even a 0.1 percent failure rate can be critical,\" he said. He added that the project's real potential lies in linking more public services in the future.",
            ],
            "translation": [
                "한국 정부가 지원하는 AI 서비스가 순조롭지 못한 출발을 하고 있다. SK텔레콤의 ‘에이닷올’, KT의 ‘이음큐브’, 카카오의 ‘톡톡박사’ 세 서비스가 화요일 ‘모두의 AI’ 사업으로 출시됐다. 이 서비스들은 전화, 문자, TV, 카카오톡처럼 익숙한 도구로 AI를 쓸 수 있게 돕도록 설계됐다.",
                "그러나 이용자들은 곧 기술적 오류를 신고했다. 일부는 가입 단계에서 어려움을 겪었고, 다른 이들은 A.ll에서 긴 로딩 화면을 기다리거나 오류 메시지를 받았다. 광고된 기능과 실제로 할 수 있는 일 사이의 차이도 있었다. KT의 이음큐브는 열차 시간표를 묻자 국영 철도 사업자의 웹사이트로 이용자를 보냈고, 카카오의 톡톡박사는 친구 탭에서 이용할 수 없었다.",
                "에이닷올은 이용자를 대신해 전화를 걸 수 있지만, 현재는 SK텔레콤 가입자에게만 이 기능이 제공된다. 한 시험에서 이 AI는 한 사람에게 성공적으로 전화를 걸어 점심 약속을 물었다. 그러나 상대방이 답한 뒤에도 서비스는 약 2분이 지나도록 그 응답을 전달하지 않았다. 톡톡박사는 KTX 열차 검색과 예매는 잘 처리했지만, 영어 지원은 제한적이었다.",
                "이 서비스들은 해외 AI 에이전트와 다르게 작동한다. 해외 에이전트는 흔히 가상 컴퓨터로 사람처럼 웹사이트와 앱을 옮겨 다닌다. 한국 서비스는 주로 API와 MCP라 불리는 협력사와의 직접 연결에 의존한다. 이 방식은 연결된 서비스를 통해 정보를 얻고 특정 업무를 처리할 수 있게 해 주지만, 미리 협력사와 약속한 기능 안에서만 행동할 수 있다.",
                "과학기술정보통신부는 내년 이 사업에 2,500억 원을 배정했다. 최병호 고려대 연구교수는 새 서비스를 미국 빅테크 기업의 서비스와 비교하기에는 아직 이르다고 말했다. 그는 \"이것은 납세자가 재원을 대는 공공 서비스이기 때문에 0.1%의 실패율조차 치명적일 수 있다\"고 말했다. 그는 또 이 사업의 진짜 잠재력은 앞으로 더 많은 공공서비스를 연결하는 데 있다고 덧붙였다.",
            ],
            "vocab": [
                {"id": "en-1-v1", "word": "rocky", "forms": ["rocky"], "pos": "형용사", "meaning": "순탄치 않은, 어려움을 겪는", "note": "rocky start: 순조롭지 못한 출발", "style": "yellow"},
                {"id": "en-1-v2", "word": "initiative", "forms": ["initiative"], "pos": "명사", "meaning": "사업, 계획; 주도", "note": "the \"AI for All\" initiative: ‘모두의 AI’ 사업", "style": "mint"},
                {"id": "en-1-v3", "word": "glitches", "forms": ["glitches"], "pos": "명사 (복수)", "meaning": "일시적 오류, 결함", "note": "technical glitches: 기술적 오류", "style": "yellow"},
                {"id": "en-1-v4", "word": "advertised", "forms": ["advertised"], "pos": "형용사", "meaning": "광고된, 알려진", "note": "advertise(광고하다)의 과거분사", "style": "mint"},
                {"id": "en-1-v5", "word": "subscribers", "forms": ["subscribers"], "pos": "명사 (복수)", "meaning": "가입자", "note": "subscribe(가입하다)의 명사형", "style": "yellow"},
                {"id": "en-1-v6", "word": "relay", "forms": ["relay"], "pos": "동사", "meaning": "전달하다", "note": "relay a response: 응답을 전달하다", "style": "mint"},
                {"id": "en-1-v7", "word": "rely", "forms": ["rely"], "pos": "동사", "meaning": "의존하다", "note": "rely on: ~에 의존하다", "style": "yellow"},
                {"id": "en-1-v8", "word": "connections", "forms": ["connections"], "pos": "명사 (복수)", "meaning": "연결", "note": "direct connections: 직접 연결", "style": "mint"},
                {"id": "en-1-v9", "word": "critical", "forms": ["critical"], "pos": "형용사", "meaning": "중대한, 치명적인", "note": "critical to safety: 안전에 치명적인", "style": "yellow"},
                {"id": "en-1-v10", "word": "potential", "forms": ["potential"], "pos": "명사", "meaning": "잠재력, 가능성", "note": "real potential: 진정한 잠재력", "style": "mint"},
            ],
        },
        {
            "id": "en-2",
            "source": "The Korea Times",
            "date": "2026-12-15",
            "time": "15:26 KST",
            "byline": "By Hankookilbo",
            "title": "CSAT perfect scorer says his mom's only advice was 'never give up'",
            "url": "https://www.koreatimes.co.kr/southkorea/education/20261215/csat-perfect-scorer-says-his-moms-only-advice-was-never-give-up",
            "summary": "Choi Min-seo, a graduate of Seoul's Youngdongil High School, earned a perfect score on the 2027 CSAT on his third attempt. His academic turnaround began in middle school, after his grades fell to the bottom 12 percent of his class.",
            "paragraphs": [
                "Choi Min-seo, 20, a graduate of Seoul's Youngdongil High School, is one of the four students who earned a perfect score on the 2027 College Scholastic Ability Test (CSAT). It was his third attempt. His success came after a long struggle: in the second year of middle school, his grades had fallen to the bottom 12 percent of his class.",
                "Choi moved to a new neighborhood in sixth grade, where many classmates had already studied far ahead. He felt looked down on and lost interest in studying. He started spending time at internet cafes and karaoke rooms instead of at his desk. What changed him was a friend's cutting remark: \"You haven't achieved anything.\" He cried all the way home, and then he threw away his workbooks and began again.",
                "He set his own rules for studying, including limits on bedtimes and YouTube. He also refused to attend private academies. In his first year of high school, his grandfather was diagnosed with Parkinson's disease. That became his reason to aim for medical school and to study the disease as a doctor.",
                "Choi entered medical school on his first CSAT attempt but did not feel satisfied. On his second attempt, he became overconfident and received lower grades in science subjects. He took the exam a third time while working as a tutor and an assistant to an online instructor to earn his own study money. \"I just kept going,\" he said when asked how he overcame his slump.",
                "Just before the CSAT, news broke that the top scorer on the certified tax accountant exam had admitted to using AI to cheat. Choi worried that years of hard work could become meaningless. Still, he decided to study hard so that his future self could forgive him. \"I thought I would hate myself if I wasted those final hours,\" he said.",
                "His mother's advice stayed with him: \"You must never give up.\" Choi now hopes to release a hip-hop album about his experiences.",
            ],
            "translation": [
                "최민서(20) 군은 서울 영동일고를 졸업한 2027학년도 대학수학능력시험(수능) 만점자 네 명 중 한 명이다. 이번이 세 번째 도전이었다. 그의 성공은 긴 고군분투 끝에 이뤄졌다. 중학교 2학년 때 그의 성적은 반에서 하위 12%까지 떨어져 있었다.",
                "최 군은 초등학교 6학년 때 많은 반 친구들이 이미 훨씬 앞서 공부해 둔 동네로 이사했다. 그는 무시당한다고 느꼈고 공부에 흥미를 잃었다. 책상 대신 PC방과 노래방에서 시간을 보내기 시작했다. 그를 바꾼 것은 친구의 따끔한 한마디였다. \"너는 이룬 게 아무것도 없잖아.\" 그는 학교에서 집까지 울면서 걸어갔고, 그다음 책을 모두 버리고 다시 시작했다.",
                "그는 잠자는 시간과 유튜브 이용 시간을 제한하는 등 자기만의 공부 규칙을 만들었다. 학원에도 다니지 않았다. 고등학교 1학년 때 할아버지가 파킨슨병 진단을 받았다. 그것이 그가 의대를 목표로 삼고 의사가 되어 그 병을 연구하겠다고 마음먹은 계기가 됐다.",
                "최 군은 첫 수능으로 의대에 합격했지만 만족하지 못했다. 두 번째 도전에서는 자신만만해져 과학 과목에서 낮은 등급을 받았다. 그는 세 번째 도전을 하며 과외 교사와 온라인 강사의 조교로 일해 스스로 공부 비용을 벌었다. 어떻게 슬럼프를 극복했느냐는 질문에 그는 \"그냥 계속 나아갔다\"고 말했다.",
                "수능을 나흘 앞두고 세무사 시험 최고 득점자가 AI로 부정행위를 했다고 인정했다는 소식이 전해졌다. 최 군은 애써 온 세월이 무의미해질까 봐 걱정했다. 그래도 그는 나중의 자신이 자신을 용서할 수 있도록 열심히 하기로 마음먹었다. 그는 \"마지막 몇 시간을 허비하고 시험을 망치면 스스로를 미워할 것 같았다\"고 말했다.",
                "어머니의 충고가 그에게 남아 있었다. \"절대로 포기하면 안 된다.\" 최 군은 이제 자신의 경험을 담은 힙합 앨범을 내고 싶어 한다.",
            ],
            "vocab": [
                {"id": "en-2-v1", "word": "attempt", "forms": ["attempt"], "pos": "명사", "meaning": "도전, 응시", "note": "on his third attempt: 세 번째 도전에서", "style": "yellow"},
                {"id": "en-2-v2", "word": "struggle", "forms": ["struggle"], "pos": "명사", "meaning": "고군분투, 어려움", "note": "after a long struggle: 긴 고군분투 끝에", "style": "mint"},
                {"id": "en-2-v3", "word": "remark", "forms": ["remark"], "pos": "명사", "meaning": "발언, 한마디", "note": "a cutting remark: 따끔한 한마디", "style": "yellow"},
                {"id": "en-2-v4", "word": "diagnosed", "forms": ["diagnosed"], "pos": "동사 (diagnose의 과거분사)", "meaning": "진단받은", "note": "be diagnosed with: ~로 진단받다", "style": "mint"},
                {"id": "en-2-v5", "word": "satisfied", "forms": ["satisfied"], "pos": "형용사", "meaning": "만족한", "note": "feel satisfied: 만족감을 느끼다", "style": "yellow"},
                {"id": "en-2-v6", "word": "overconfident", "forms": ["overconfident"], "pos": "형용사", "meaning": "지나치게 자신만 있는", "note": "over(지나치게) + confident(자신 있는)", "style": "mint"},
                {"id": "en-2-v7", "word": "slump", "forms": ["slump"], "pos": "명사", "meaning": "슬럼프, 부진", "note": "overcome a slump: 슬럼프를 극복하다", "style": "yellow"},
                {"id": "en-2-v8", "word": "cheat", "forms": ["cheat", "cheating"], "pos": "동사", "meaning": "부정행위를 하다", "note": "use AI to cheat: AI로 부정행위를 하다", "style": "mint"},
                {"id": "en-2-v9", "word": "meaningless", "forms": ["meaningless"], "pos": "형용사", "meaning": "무의미한", "note": "mean(의미하다) + -ing + -less(없는)", "style": "yellow"},
                {"id": "en-2-v10", "word": "release", "forms": ["release"], "pos": "동사", "meaning": "발표하다, 내놓다", "note": "release an album: 앨범을 내다", "style": "mint"},
            ],
        },
    ],
    # ─────────────────────────────── 한 줄 뉴스 ───────────────────────────────
    "briefs": [
        {
            "text": "서울대 연구진이 구글 딥마인드와 대등한 성능의 AI 기상 예측 모델 ‘아스트라 웨더’를 개발했다. 학습에 드는 연산 자원은 약 10분의 1 수준으로 줄였다.",
            "source": "전자신문",
            "date": "2026-12-16",
            "url": "https://www.etnews.com/20261216000196",
        },
        {
            "text": "교육부가 17~18일 경기 고양 킨텍스에서 ‘2026년 전국 진로교육 성과공유회’를 연다. SK하이닉스의 ‘AI 반도체 드림 버스’ 체험과 AI 진로 상담 사례 발표가 열린다.",
            "source": "뉴스핌",
            "date": "2026-12-16",
            "url": "https://newspim.com/news/view/20261216000112",
        },
        {
            "text": "그린피스 분석 결과, 강한 엘니뇨가 온 겨울에는 하루 10㎜ 이상 비가 온 날이 평년보다 최대 1.7배 많았다. 폭우와 폭설이 함께 늘어 복합 기후 재난이 커지고 있다.",
            "source": "연합뉴스",
            "date": "2026-12-16",
            "url": "https://www.yna.co.kr/view/AKR20261216136600004",
        },
        {
            "text": "서울시가 외국인 가정의 초등학교 입학 안내를 32개 언어로 제공한다. 입학 절차부터 한국어 수업, 다국어 강사 지원까지 안내한다.",
            "source": "The Korea Times",
            "date": "2026-12-15",
            "url": "https://www.koreatimes.co.kr/southkorea/globalcommunity/20261215/seoul-to-offer-elementary-school-enrollment-guidance-in-32-languages",
        },
    ],
}

date_path = os.path.join(DATA, "2026-12-16.json")
with open(date_path, "w", encoding="utf-8") as f:
    json.dump(issue, f, ensure_ascii=False, indent=2)

shutil.copyfile(date_path, os.path.join(DATA, "latest.json"))

index = {
    "name": "아침의 시선 — THE TEEN TIMES",
    "latest": "2026-12-16",
    "issues": [
        {
            "date": "2026-12-16",
            "label": "2026년 12월 16일 (수) · 제1호",
            "file": "data/2026-12-16.json",
        }
    ],
}
with open(os.path.join(DATA, "index.json"), "w", encoding="utf-8") as f:
    json.dump(index, f, ensure_ascii=False, indent=2)

print("wrote", date_path)
