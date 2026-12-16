# -*- coding: utf-8 -*-
"""2026-12-16 호 데이터를 생성한다. (실제 기사 URL·내용 기준)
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
        "updatedAt": "2026-12-16T16:00:00+09:00",
        "note": "이 호의 모든 기사는 2026년 12월 15~16일 보도된 실제 기사를 바탕으로 청소년 눈높이에 맞게 정리했습니다. 원문 출처 링크를 함께 확인하세요.",
    },
    # ─────────────────────────────── 주요 뉴스 ───────────────────────────────
    "news": [
        {
            "id": "news-1",
            "category": "정치",
            "catKey": "politics",
            "title": "헌재, 대법원장 탄핵심판 시동…29일 첫 변론준비기일",
            "source": "뉴시스",
            "date": "2026-12-16",
            "time": "10:57",
            "url": "https://www.newsis.com/view/NISX20261216_0003911087",
            "sourceTitle": "헌재, 국회·曺에 변론준비기일 통지…22일까지 증거·입증계획 제출 요구",
            "related": [
                {
                    "source": "이데일리",
                    "title": "조희대 탄핵심판 29일 첫 준비기일…‘증거목록 22일까지’ 절차 본격화",
                    "url": "https://www.edaily.co.kr/News/Read?mediaCodeNo=257&newsId=02637126645679176",
                },
                {
                    "source": "연합뉴스TV",
                    "title": "헌재, 양측에 29일 준비기일 통지…내일 전원재판부 평의",
                    "url": "https://www.yna.co.kr/view/MYH20261216006000038",
                },
            ],
            "summary": "헌법재판소가 조희대 대법원장 탄핵심판의 첫 변론준비기일을 29일로 정하고 양측에 증거와 입증계획을 요구했다. 헌정사상 첫 대법원장 탄핵심판이 본궤도에 오르면서 법조계와 정치권의 촉각이 쏠린다.",
            "keyPoints": [
                "헌재, 29일 오후 3시 첫 변론준비기일 통지…22일까지 증거·입증계획 제출 요구",
                "17일 재판관 9명 전원 첫 평의…지난 10일 탄핵소추 가결 이후 처음",
                "소추 사유 6가지, 헌정사 첫 대법원장 탄핵…인용엔 9명 중 6명 이상 찬성 필요",
            ],
            "body": [
                "헌법재판소가 16일 국회 소추위원과 피청구인인 조희대 대법원장 측에 오는 29일 오후 3시 첫 변론준비기일 일정을 통지하고 출석을 요구했다. 헌재는 양측에 22일까지 구체적인 입증계획과 증거 목록을 내라는 준비명령도 전자송달했다. 조 대법원장 측은 하루 전인 21일까지 탄핵소추결정서에 대한 반박 답변서를 제출해야 한다.",
                "헌재는 17일 재판관 9명 전원이 참여하는 전원재판부 평의를 열어 탄핵심판 진행 상황을 논의한다. 이는 지난 10일 국회가 조 대법원장 탄핵소추안을 가결하고 심판 절차가 시작된 뒤 첫 평의다. 국회는 재석 180명 가운데 찬성 169표, 반대 4표, 기권 3표, 무효 4표로 탄핵소추안을 가결했으며 국민의힘은 표결에 참여하지 않았다. 헌정사상 첫 대법원장 탄핵소추다.",
                "소추 사유는 ▲12·3 비상계엄 당시 사법권 수호 조치 미흡 ▲이재명 대통령 공직선거법 위반 사건 재판 절차의 이례적 운영 ▲대법관 제청권 장기 미행사와 재제청 거부 ▲내란 사건 재판 절차상 하자 ▲국회 출석 요구 불응과 증인 선서·증언 거부 ▲위법한 대법관 격려금 지급과 업무추진비 집행 등 6가지다. 조 대법원장은 소추의결서가 송달된 10일 저녁부터 직무가 정지됐고, 천대엽 대법관이 권한을 대행한다. 탄핵이 인용되려면 재판관 9명 중 6명 이상의 찬성이 필요하다.",
                "변론준비절차는 정계선·정형식 재판관이 수명재판관으로 맡아 양측 주장과 증거를 정리한다. 조 대법원장 측은 이종석 전 헌재소장, 이은애 전 재판관 등을 대리인으로 선임하고 ‘소추권 남용’ 여부를 집중 검토하겠다고 밝혔다. 법정 심리 기한은 180일(내년 6월 8일)이지만 강제성 없는 규정이며, 조 대법원장의 정년은 내년 6월 5일이다. 수사기록이 부족해 심리가 길어질 수 있다는 관측도 나온다.",
            ],
            "quote": {
                "text": "탄핵 소추 사유 전체에 대해 검토하고 있고, 무엇보다도 소추권 남용이 되는지에 대해 심도 있게 살펴볼 예정입니다.",
                "who": "조희대 대법원장 측 대리인 이은애 변호사 (연합뉴스TV, 2026.12.16.)",
            },
            "background": [
                {
                    "term": "탄핵소추란?",
                    "desc": "국회가 대통령·대법원장 같은 고위 공직자가 헌법이나 법률을 위반했다고 판단할 때 의결로 직무를 멈추게 하고 헌법재판소의 심판을 청구하는 제도다. 헌법재판소가 인용하면 파면된다.",
                },
                {
                    "term": "삼권분립과 사법 독립",
                    "desc": "입법(국회)·행정(정부)·사법(법원)이 서로 견제하며 권력이 한곳에 쏠리지 않게 하는 원리다. 대법원장 탄핵은 국회가 사법부 수장을 견제하는 일인 동시에, 사법 독립이 훼손될 수 있다는 논쟁을 함께 부른다.",
                },
                {
                    "term": "변론준비기일·수명재판관",
                    "desc": "본격적인 공개 변론 전에 양쪽 주장과 증거를 정리하는 절차가 변론준비기일이다. 수명재판관은 사건의 쟁점을 미리 정리해 전원재판부(재판관 9명)에 보고하는 역할을 한다.",
                },
                {
                    "term": "훈시 규정인 ‘180일’",
                    "desc": "헌법재판소법은 탄핵 사건 접수 후 180일 안에 결정을 선고하도록 했지만, 어기더라도 효력이 없는 권고 성격의 규정이다. 이번 사건의 180일째는 내년 6월 8일이다.",
                },
            ],
            "discussion": [
                "국회가 대법원장을 탄핵하는 것은 ‘사법부 견제’인가, ‘사법 독립 훼손’인가? 두 논리의 헌법적 근거를 각각 찾아 정리해 보자.",
                "재판관의 가족이 탄핵소추에 관여했거나 사건과 이해관계가 있을 때, 재판관은 반드시 물러나야 할까? ‘공정성’과 ‘재판받을 권리’ 사이의 기준을 제안해 보자.",
                "정년(2027년 6월 5일) 전에 결론을 내려야 한다는 요구와 충분한 심리를 보장해야 한다는 요구는 어떻게 조화시킬 수 있을까?",
                "헌재 결정의 정당성은 법적 논리만으로 확보될까? 절차의 투명성과 국민적 설득이 왜 중요한지 사례를 들어 설명해 보자.",
            ],
            "keywords": ["탄핵소추", "헌법재판소", "변론준비기일", "삼권분립", "사법 독립", "수명재판관", "권한대행"],
        },
        {
            "id": "news-2",
            "category": "국제",
            "catKey": "international",
            "title": "G20 막 내린 ‘도럴 선언’…AI 규제 빠지고 각국 주권만",
            "source": "연합뉴스",
            "date": "2026-12-16",
            "time": "08:45",
            "url": "https://www.yna.co.kr/view/AKR20261216010551071",
            "sourceTitle": "미중러 입맛 맞춘 G20 도럴선언…AI 규제·우크라 빠졌다(종합)",
            "related": [
                {
                    "source": "한국일보",
                    "title": "AI 규제 각국 자율에 맡기고 우크라 전쟁 언급 없이 끝난 G20",
                    "url": "https://www.hankookilbo.com/news/article/A2026121606210003132",
                },
                {
                    "source": "디지털데일리",
                    "title": "G20 공동선언문 “AI 거버넌스는 각국 주권”…사이버보안 위험 대응·공공 도입 강조",
                    "url": "https://www.ddaily.co.kr/page/view/2026121607070655470",
                },
            ],
            "summary": "주요 20개국(G20) 정상회의가 미국 마이애미에서 폐막하고 ‘도럴 선언’을 냈다. 인공지능 규제는 각국 주권에 맡기고, 우크라이나 전쟁과 기후변화 언급은 빠졌다.",
            "keyPoints": [
                "G20 마이애미 회의 폐막…백악관이 공동선언문 ‘도럴 선언’ 공개",
                "AI는 각국 주권에 맡기고 자발적 협력만 명시…우크라·기후 언급 없어",
                "브라질 불참으로 만장일치 관행 깨져…트럼프 “과도한 규제 전면 거부”",
            ],
            "body": [
                "주요 20개국(G20) 정상회의가 14~15일(현지시간) 미국 플로리다주 마이애미에서 열려 이틀 일정을 마쳤다. 의장국인 미국 백악관은 15일 회의 결과를 담은 공동선언문 ‘도럴 선언’을 공개했다. ‘도럴’은 회의가 열린 마이애미의 트럼프 내셔널 도럴 리조트에서 따온 이름이다.",
                "선언문은 인공지능(AI) 등 신기술에 대해 “우리는 국제적 논의에 참여하면서도 신기술 거버넌스에 있어 각국의 주권을 유지하고 독자적인 정책을 수립할 것”이라고 밝혔다. 유럽 등 회원국이 강조한 AI 국제 규제 방안은 빠졌고, 국제협력도 모범 사례 공유 등 ‘자발적’ 수준으로 낮아졌다. 도널드 트럼프 미국 대통령은 회의에서 AI를 제한하거나 과도하게 규제하는 글로벌 체제 구축 시도를 “전면 거부한다”고 했으며, 선언문에는 AI 대신 그가 즐겨 쓰는 ‘초지능(SI)’이라는 용어가 담겼다.",
                "우크라이나·이란 전쟁과 기후변화에 대한 직접 언급도 빠졌다. 미국은 이번 회의에 볼로디미르 젤렌스키 우크라이나 대통령을 초청하지 않았고, 블라디미르 푸틴 러시아 대통령은 화상으로 참석해 유럽 정상들의 반발을 샀다. 브라질은 기후 대응과 에너지 전환이 충분히 반영되지 않았다며 선언을 지지하지 않아, G20이 전체 회원국 합의로 공동선언을 내놓는 관행도 깨졌다. 에마뉘엘 마크롱 프랑스 대통령은 우크라이나가 언급되지 않은 것을 유감스럽게 생각한다고 말했다.",
                "한편 영국·핀란드 정상 등 일부 참석자는 AI 위험을 강하게 경고했다. 차기 의장국인 영국의 앤디 버넘 총리는 내년 G20에서 AI 안전 국제협약 체결을 최우선 과제로 삼겠다고 했고, 알렉산데르 스투브 핀란드 대통령은 “6개월 안에 어떤 형태로든 AI 재앙이 닥칠 수 있다”고 했다. 시진핑 중국 국가주석은 “인공지능이든 초지능이든 사람 중심과 선한 방향으로 발전해야 한다”며 미국과 AI 대화 채널을 구축했다고 밝혔다. 이재명 대통령은 회의장에서 시 주석과 약 16분간 별도 회동해 한반도 평화를 위한 중국의 건설적 역할을 당부했다.",
            ],
            "quote": {
                "text": "우리는 국제적 논의에 참여하면서도 신기술 거버넌스에 있어 각국의 주권을 유지하고 독자적인 정책을 수립할 것이다.",
                "who": "G20 공동선언문 ‘도럴 선언’ (백악관, 2026.12.15. 현지시간)",
            },
            "background": [
                {
                    "term": "G20",
                    "desc": "세계 국내총생산(GDP)의 80% 이상을 차지하는 주요 20개국 모임이다. 세계 경제·금융·기후 같은 큰 의제를 논의하며, 의장국이 매년 돌아가며 회의를 주최하고 결과 문서를 낸다. 2027년 영국, 2028년 한국이 의장국을 맡는다.",
                },
                {
                    "term": "공동선언문과 의장성명",
                    "desc": "원래 G20은 회원국 전원의 합의가 있을 때만 공동선언문을 발표한다. 합의가 깨지면 의장국 이름으로 ‘의장성명’만 낸다. 이번에는 브라질이 빠진 채 미국이 선언문을 발표해 논란이 됐다.",
                },
                {
                    "term": "AI 규제, 왜 나라마다 다를까",
                    "desc": "유럽연합(EU)은 위험도에 따라 AI를 규제하는 법으로 ‘안전’을 강조한다. 미국은 자국 기업의 기술 우위를 지키려 규제를 최소화하고 주권·자율을 강조한다. 중국은 개발도상국 지원과 ‘사람 중심’을 내세운다.",
                },
                {
                    "term": "‘초지능(SI)’이라는 용어",
                    "desc": "인간을 뛰어넘는 지능을 뜻하는 말로, 트럼프 대통령이 ‘AI’ 대신 즐겨 쓴다. 선언문은 의장국을 존중해 SI로 표기했지만, 회의에 참석한 다수 정상은 여전히 ‘AI’라고 불렀다.",
                },
            ],
            "discussion": [
                "AI 규제를 모든 나라가 같은 기준으로 해야 할까, 나라별 상황에 맞게 정해야 할까? ‘혁신 촉진’과 ‘안전·기본권’을 함께 세우는 기준을 제안해 보자.",
                "이번 G20 선언에서 우크라이나 전쟁과 기후변화가 빠진 이유는 무엇일까? 국제 공동선언이 강대국의 이해관계에 맞춰지는 현상을 어떻게 평가할까?",
                "미국과 중국의 무역·기술 경쟁(관세, 반도체 수출 통제, 희토류) 속에서 한국이 취할 외교·산업 전략은 무엇일까?",
                "브라질이 빠진 ‘합의 없는 선언’은 G20의 신뢰를 어떻게 바꿀까? 다자기구에서 만장일치 원칙은 무엇을 위해 필요한가?",
            ],
            "keywords": ["G20", "도럴 선언", "초지능(SI)", "AI 주권", "자발적 협력", "공동선언문", "다자주의"],
        },
        {
            "id": "news-3",
            "category": "경제",
            "catKey": "economy",
            "title": "한은 총재가 던진 ‘3T’…‘국민배당’에 신중론",
            "source": "연합뉴스",
            "date": "2026-12-15",
            "time": "15:00",
            "url": "https://www.yna.co.kr/view/AKR20261215129500002",
            "sourceTitle": "한은 총재 “정부 이전지출, 선별적이고 표적화된 지원 바람직”",
            "related": [
                {
                    "source": "이데일리",
                    "title": "‘전국민 보너스’ 구상에 신현송 “재정은 일시적·표적화·맞춤형이어야”",
                    "url": "https://www.edaily.co.kr/News/Read?newsId=03722806645678848",
                },
                {
                    "source": "노컷뉴스",
                    "title": "“인플레 막는 게 책무” 한은 총재…확장 재정 지출에 제동(?)",
                    "url": "https://www.nocutnews.co.kr/news/6622324",
                },
            ],
            "summary": "신현송 한국은행 총재가 여당의 ‘국민배당’ 구상에 신중한 입장을 보이며 재정정책의 ‘3T 원칙’을 강조했다. 반도체 호황이 국민 전체의 수요로 이어지지 않는 ‘K자형 경제’에서는 선별 지원이 바람직하다는 것이다.",
            "keyPoints": [
                "한은 총재, ‘국민배당’에 신중론…재정 3T(일시적·표적화·맞춤형) 강조",
                "“한국은 K자형 경제의 뚜렷한 예”…광범위한 지급보다 선별·표적 지원",
                "내년 예산 825조 원, 3분의 2가 이전지출…물가 상승률 0.06%p 끌어올려",
            ],
            "body": [
                "신현송 한국은행 총재는 15일 서울 중구 한은에서 열린 ‘2026년 하반기 물가안정목표 운영상황 점검 기자설명회’에서 최근 정치권이 띄운 ‘국민배당’(K-보너스) 논의와 관련해 재정정책의 ‘3T 원칙’을 강조했다. 3T는 일시적(Temporary), 표적화(Targeted), 맞춤형(Tailored)의 줄임말로, 재정 지출이 한 번 시작되면 되돌리기 어렵기 때문에 신중하게 설계해야 한다는 뜻이다. 신 총재는 “정치적인 제약도 있고 한 번 지출을 시작하면 되돌리기 어렵다”고 말했다.",
                "그는 “한국은 K자형 양극화 경제의 뚜렷한 예”라며 “반도체 호황이 전반적으로 수요로 환원되지 않고 있는 상황에서 이런 문제를 조금이나마 줄일 수 있는 지원이 바람직하다”고 밝혔다. ‘K자형 경제’는 반도체·수출 대기업은 위로 치솟지만 내수와 취약계층은 아래로 처지는 불균형 성장을 뜻한다. 신 총재는 “광범위한 이전지출보다 선별적이고 표적화된 지원이 바람직하다”며 사실상 여당 구상에 신중론을 폈다.",
                "앞서 더불어민주당 김민석 대표는 지난달 30일 반도체 호황으로 늘어난 세수를 ‘국민배당’이나 ‘K-보너스’ 형태로 나눠주자고 제안했고, 14일 최고위원회의에서도 “국민 배당이든 민생 지원이든 … 반도체 호황에 따른 초과 세수 일부를 활용해 국민 소득을 증대시키고 … 소비와 고용으로 이어지게 할 수 있는 특단의 대책이 필요하다”고 재차 강조했다.",
                "한은은 물가에 대해서도 경계감을 드러냈다. 신 총재는 “물가 상승률이 목표 수준(2%)에 안정적으로 수렴한다는 확신이 들 때까지 대응해 나가겠다”고 밝혔다. 한은은 7·8·11월 세 차례 기준금리를 올려 연 3.25%로 끌어올린 상태다. 내년 예산은 올해 본예산보다 13.3% 늘어난 역대 최대 825조 원 규모로, 신 총재는 “약 3분의 2가 이전지출 성격”이라며 가계에 돈이 풀려 수요 측 물가 압력을 키울 수 있다고 지적했다. 한은은 예산안이 내년 소비자물가 상승률을 0.06%포인트 끌어올릴 것으로 봤고, 내년 1분기 삼성전자·SK하이닉스의 대규모 성과급도 근원물가를 밀어올릴 요인으로 꼽았다.",
            ],
            "quote": {
                "text": "한국은 K자형 양극화 경제의 뚜렷한 예입니다. 반도체 호황이 전반적으로 수요로 환원되지 않고 있는 상황에서 이런 문제를 조금이나마 줄일 수 있는 지원이 바람직합니다.",
                "who": "신현송 한국은행 총재 (2026.12.15. 기자설명회)",
            },
            "background": [
                {
                    "term": "기준금리와 물가",
                    "desc": "기준금리는 한국은행이 정하는 정책금리로 시중 금리의 기준이 된다. 물가가 오르면 금리를 올려 소비·투자를 줄여 물가를 잡고, 경기가 나쁘면 금리를 내려 돈을 풀어 경기를 살린다.",
                },
                {
                    "term": "이전지출",
                    "desc": "정부가 대가 없이 가계·기업에 주는 지출(연금, 보조금, 현금 지원 등)이다. 도로·철도를 짓는 투자보다 즉시 소비로 이어지기 쉬워 물가를 밀어올릴 수 있다.",
                },
                {
                    "term": "‘K자형 경제’",
                    "desc": "경기 회복이 알파벳 K 모양처럼 갈라지는 현상이다. 반도체·수출·대기업은 호황으로 올라가지만 내수·소상공인·취약계층은 제자리이거나 더 나빠진다.",
                },
                {
                    "term": "국민배당·K-보너스",
                    "desc": "반도체 호황으로 예상보다 많이 걷힌 세수(초과세수)를 국민에게 나눠주자는 구상이다. 소비를 늘려 내수 회복을 돕자는 취지지만, 재정 지출이 굳어지고 물가를 자극할 수 있다는 반론도 있다.",
                },
            ],
            "discussion": [
                "반도체 호황으로 생긴 초과세수는 ‘국민 모두에게 나눠주기’와 ‘취약계층·미래 투자에 선별적으로 쓰기’ 중 어느 방식이 더 공정하고 효과적일까?",
                "물가를 잡으려는 한은(긴축)과 소비를 살리려는 정치권(확장 재정)은 왜 부딪힐까? 두 정책의 목표를 조율할 방법은 무엇일까?",
                "‘K자형 경제’에서 반도체의 호황이 임금·일자리·물가 같은 우리 일상으로 이어지게 하려면 어떤 정책이 필요할까?",
                "정부가 ‘일시적’이라고 약속한 지원이 되돌리기 어려워지는 이유는 무엇일까? 재정 건전성을 지키는 장치를 제안해 보자.",
            ],
            "keywords": ["3T 원칙", "K자형 경제", "국민배당", "이전지출", "기준금리", "초과세수", "물가안정목표"],
        },
        {
            "id": "news-4",
            "category": "과학·IT",
            "catKey": "tech",
            "title": "‘모두의 AI’ 문 열다…전화·카톡으로 기차표 예매·증명서 발급",
            "source": "뉴시스",
            "date": "2026-12-15",
            "time": "13:14",
            "url": "https://www.newsis.com/view/NISX20261215_0003909481",
            "sourceTitle": "“식당 전화는 SKT, 기차표는 카카오”…토종·빅테크 ‘AI 비서’ 격돌(종합)",
            "related": [
                {
                    "source": "정책브리핑",
                    "title": "전화·문자·메신저·TV로 AI 쓴다…‘모두의 AI’ 15일 첫 선",
                    "url": "https://www.korea.kr/news/policyNewsView.do?newsId=148977912",
                },
                {
                    "source": "SBS 뉴스",
                    "title": "전화부터 예매까지…‘모두의 AI’ 오늘 정식 출시",
                    "url": "https://news.sbs.co.kr/news/endPage.do?news_id=N1008893641",
                },
            ],
            "summary": "정부가 지원하고 민간 기업이 만든 대국민 AI 서비스 ‘모두의 AI’가 15일 출시됐다. SK텔레콤·KT·카카오 세 가지 서비스로 전화·문자·카카오톡·TV에서 증명서 발급과 기차표 예매까지 도와준다.",
            "keyPoints": [
                "15일 오전 10시 ‘모두의 AI’ 출시…SKT·카카오·KT 3종 무료 제공",
                "전화·문자·카톡·TV로 공공 증명서 79종 발급, KTX 예매, 문서 편집까지",
                "첫날 접속 지연…외산 AI 공공서비스 개방·데이터 주권 논쟁도",
            ],
            "body": [
                "과학기술정보통신부는 15일 오전 10시부터 국민 누구나 무료로 쓸 수 있는 대국민 AI 서비스 ‘모두의 AI’(약칭 ‘모두아이’)를 정식 출시했다. 민간 기업이 주도하고 정부가 지원하는 공동 브랜드로, SK텔레콤 ‘에이닷올’, KT ‘이음큐브’, 카카오 ‘톡톡박사’ 세 가지 서비스가 문을 열었다. 정부는 범용 챗봇과 공공서비스를 이용량 제한 없이 무료로 제공한다는 방침이며, 각 사 특화 서비스도 당분간 무료지만 향후 일부는 유료로 바뀔 수 있다.",
                "SK텔레콤 ‘에이닷올’은 앱 설치나 회원가입 없이 전화·문자(1532-1000)로 쓸 수 있고, 통신사와 관계없이 이용할 수 있다. 이용자 승인과 본인 인증을 거쳐 전화 대신 걸기, KTX 예매, 주민등록등본 등 공공 증명서 79종 발급을 대신 처리한다. 카카오 ‘톡톡박사’는 카카오톡에서 별도 앱 없이 KTX 조회·예매·결제, 한글 문서 편집, 증명서 발급, 공공시설 예약, 놓치기 쉬운 혜택 알림을 지원한다. KT ‘이음큐브’는 전화(100)·모바일 앱·인터넷TV(지니TV)에서 부동산·금융·교육·복지·공공행정 등 7대 생활영역의 전문 AI 에이전트를 연결한다.",
                "출시 첫날인 15일 오전에는 이용자가 몰리면서 일부 접속 지연과 안내 혼선이 빚어졌다. 시장에서는 토종 AI 비서와 글로벌 빅테크의 경쟁도 거세지고 있다. 같은 날 구글은 한국·미국·캐나다·호주에서 무료 ‘제미나이 에이전트’를 순차 제공한다고 밝혔고, 오픈AI ‘닷츠’, 메타 ‘뮤즈’, 앤트로픽 ‘클로드 듀엣’, 국내 스타트업의 ‘피클’ 등이 잇따라 시장에 들어왔다.",
                "향후 관건은 공공서비스를 얼마나 개방하느냐다. 정부 지원 컨소시엄의 ‘에이닷올’과 ‘톡톡박사’는 한국철도공사(코레일)와 정식 제휴해 KTX 예매를 지원하지만, 코레일은 지난달 ‘피클’ 등 외부 자동화 프로그램의 예매 시스템 접근을 차단했다. 과기정통부는 외산 AI에 공공서비스를 개방하는 문제와 관련해 “데이터 주권 문제와도 관련이 있다”며 “신뢰성과 안전성을 종합적으로 고려해 단계적으로 접근해야 한다”고 밝혔다. 정부는 15~30일 ‘모두의 AI 국민체험단’을 운영해 개선 의견을 받는다.",
            ],
            "quote": {
                "text": "AI는 가까이, 기회는 모두에게.",
                "who": "‘모두의 AI’ 비전 (과학기술정보통신부, 2026.12.15.)",
            },
            "background": [
                {
                    "term": "‘모두의 AI’는 무엇을 하나",
                    "desc": "질문에 답하는 챗봇을 넘어 AI가 대신 ‘행동’하는 에이전트 서비스다. 증명서 발급, 기차표 예매, 공공시설 예약처럼 앱을 여러 개 오가야 했던 일을 전화·문자·카카오톡·TV 같은 익숙한 통로에서 처리해 준다.",
                },
                {
                    "term": "AI 에이전트와 데이터 주권",
                    "desc": "에이전트는 목표를 주면 스스로 계획을 세워 여러 단계를 실행하는 AI다. 데이터 주권은 개인정보와 공공 데이터가 어느 나라·기업의 서버에서 어떻게 쓰이는지 국민이 통제할 권리다. 외국 AI에 공공서비스를 연결할 때 쟁점이 된다.",
                },
                {
                    "term": "디지털 격차",
                    "desc": "스마트폰 앱 사용이 어려운 어르신·장애인도 전화나 TV로 AI 혜택을 누리도록 하려는 것이 ‘모두의 AI’의 출발점이다. 정부는 생활권 시설에 ‘AI 국민교실’도 열 계획이다.",
                },
                {
                    "term": "무료 AI의 지속 가능성",
                    "desc": "정부는 내년에만 2500억 원가량을 투입한다. 무료 서비스가 국민 세금으로 유지되는 만큼 편의성뿐 아니라 보안과 비용 대비 효과도 함께 따져야 한다는 지적이 나온다.",
                },
            ],
            "discussion": [
                "AI 비서가 대신 증명서를 발급하고 결제까지 처리할 때, 실수가 생기면 책임은 이용자·AI 기업·정부 중 누구에게 있을까?",
                "공공서비스(KTX 예매·증명서 발급 등)를 민간 AI 기업에 어디까지 개방해야 할까? ‘편리함’과 ‘데이터 주권·공정 경쟁’을 어떻게 균형 잡을까?",
                "‘모두의 AI’가 외국 빅테크 서비스와 경쟁하려면 무엇을 차별화해야 할까? 무료 서비스는 계속 유지될 수 있을까?",
                "디지털 기기를 어려워하는 사람도 AI 혜택을 누리게 하려면 어떤 지원이 필요할까? ‘디지털 격차’가 커지면 사회에 어떤 문제가 생길까?",
            ],
            "keywords": ["모두의 AI", "AI 에이전트", "데이터 주권", "공공 증명서", "디지털 격차", "KTX 예매", "공공서비스 개방"],
        },
    ],
    # ─────────────────────────────── 오늘의 사설 ───────────────────────────────
    "editorial": {
        "id": "editorial-1",
        "kicker": "오늘의 사설",
        "title": "정치 중립성 확고히 해야 할 헌재의 대법원장 탄핵심판",
        "source": "한국일보",
        "date": "2026-12-16",
        "time": "00:10",
        "url": "https://www.hankookilbo.com/news/article/A2026121515350002834",
        "sourceTitle": "[사설] 정치 중립성 확고히 해야 할 헌재의 대법원장 탄핵심판",
        "summary": "헌법재판소가 조희대 대법원장 탄핵심판의 첫 변론준비기일을 29일로 정한 가운데, 한국일보는 심리의 속도보다 ‘정치적 중립성과 절차의 공정성’이 흔들려서는 안 된다고 강조했다. 탄핵소추에 관여한 가족 등 이해충돌 논란이 있는 재판관은 회피 여부와 판단 근거를 국민에게 투명하게 설명하라고 요구했다.",
        "summaryParas": [
            "사설은 초유의 대법원장 탄핵으로 정치·사회적 대립이 심화하고 사법행정 차질이 우려되는 만큼, 헌재가 조속히 결론을 내 비정상 상황을 정리해야 한다고 봤다. 다만 결정의 신속함만큼이나 정치적 중립성과 절차의 공정성이 중요하며, 어떤 결론을 내려도 국민이 납득할 수 있어야 한다고 짚었다. 보수·진보 성향 재판관 1명씩을 수명재판관으로 임명한 것도 그런 고려로 해석했다.",
            "사설은 이번 사건에 정치적 논란이 될 만한 재판관들이 있다고 지적했다. 김상환 헌재소장은 친형이 탄핵소추안을 공동발의한 더불어민주당 김준환 의원이고, 오영준 재판관의 배우자는 탄핵 사유인 대법관 재제청 문제와 관련해 청와대가 대법관 후보로 추천한 사람이다. 사설은 재판관과 당사자가 친족·배우자 관계이거나 사건에 관여한 경우는 헌재법상 제척·회피 사유라며, 심판을 맡든 회피하든 ‘정치적 공정성’을 핵심 규범으로 삼아 판단했다는 점을 국민에게 투명하게 설명해야 한다고 촉구했다.",
        ],
        "claims": [
            "헌재는 대법원장 탄핵심판을 신속히 진행하되, 정치적 중립성과 절차의 공정성을 확고히 지켜야 한다.",
            "이해충돌 논란이 있는 재판관의 회피 여부와 판단 근거를 국민에게 투명하게 공개해야 한다.",
            "정치 성향에 따라 결론이 갈릴 수 있다는 불신을 해소하지 못하면 헌재 결정의 정당성 자체가 흔들린다.",
        ],
        "evidence": [
            "헌재는 14일 재판관 전원회의에서 첫 변론기일을 지정하고 수명재판관 2명을 임명했다. 그러나 사설은 결정의 신속성만큼 ‘정치적 중립성·절차 공정성’이 흔들려선 안 된다고 강조했다.",
            "김상환 헌재소장의 친형은 탄핵소추안을 공동발의한 민주당 김준환 의원이며, 오영준 재판관의 배우자는 대법관 재제청 문제와 관련해 청와대가 대법관 후보로 추천한 인물이다. 헌재법상 제척·회피 사유에 해당할 수 있다.",
            "지난해 이진숙 전 방송통신위원장 탄핵심판에서는 진보·보수 성향 재판관이 인용과 기각으로 갈려 ‘정치 성향에 좌우된다’는 지적이 나왔다.",
            "문형배 전 헌재소장 권한대행이 윤석열 전 대통령 탄핵심판 당시 문재인 전 대통령에게 “나를 임명해 놓고 저렇게 못 믿나”라고 말한 과거 인터뷰가 공개되며 논란이 커졌다.",
        ],
        "counterpoints": [
            "사설 스스로 ‘재판관의 형제나 배우자가 이번 사건의 당사자인지는 법리적으로 따져야 할 문제’라고 유보했다. 친족이 곧바로 ‘당사자’가 아니므로 자동 제척 사유는 아니라는 반론이 가능하다.",
            "국민의힘은 김상환 소장의 자진 회피를 요구한다. 반대로 회피가 잇따르면 재판부 구성이 어려워지고 심리 지연·정족수 논란으로 번질 수 있다는 우려도 있다.",
            "탄핵심판은 본질적으로 정치적 판단이 섞이는 절차여서 ‘완전한 정치적 중립’이 가능한지, 아니면 법리와 절차로만 판단하면 된다는 반론도 있다.",
        ],
        "issues": [
            "탄핵심판에서 ‘정치적 중립성’은 어떻게 담보할 수 있을까? 재판관의 가족이 사건에 관여했을 때 회피 기준을 어디까지 넓혀야 할까?",
            "‘신속한 결론’과 ‘충분한 절차 보장’이 충돌할 때 우선순위는? 정년 퇴임(2027년 6월 5일) 전 결론 요구를 어떻게 평가할까?",
            "헌재 결정의 정당성은 법적 논리, 절차의 투명성, 국민적 수용성 중 무엇에서 주로 나올까?",
            "국회의 탄핵소추권은 민주주의의 ‘최후의 수단’이라 불린다. 최후의 수단이 남용되지 않도록 하는 조건은 무엇일까?",
        ],
        "keywords": ["헌법재판소", "대법원장 탄핵", "정치적 중립성", "절차적 공정성", "제척·회피", "사법 독립", "삼권분립"],
    },
    # ─────────────────────────────── 영자 타임즈 ───────────────────────────────
    "english": [
        {
            "id": "en-1",
            "source": "The Korea Times",
            "date": "2026-12-16",
            "time": "10:27 KST",
            "byline": "By Yonhap",
            "title": "Constitutional Court to hold 1st full-bench deliberations this week over chief justice's impeachment trial",
            "url": "https://www.koreatimes.co.kr/southkorea/law-crime/20261216/constitutional-court-to-hold-1st-full-bench-deliberations-this-week-over-chief-justices-impeachment-trial",
            "summary": "The Constitutional Court is set to hold its first full-bench deliberation on Supreme Court Chief Justice Jo Hee-de's impeachment trial this week as all nine justices review the case's progress.",
            "paragraphs": [
                "The Constitutional Court will hold full-bench deliberations this week to discuss how Supreme Court Chief Justice Jo Hee-de's impeachment trial is progressing, a justice said Wednesday, amid keen domestic and international attention on the unprecedented case.",
                "Justice Kim Hyung-du told reporters the full bench of nine justices will hold a deliberation session Thursday, marking the first such session since the impeachment trial process began last Thursday.",
                "Jo was suspended last Thursday after the National Assembly approved the impeachment motion led by the ruling Democratic Party, citing six grounds, including his alleged failure to take appropriate measures to protect judicial authority during former President Yoon Suk Yeol's failed martial law bid in 2024.",
                "\"We are reviewing all grounds cited for the impeachment. Above all, we will examine in depth whether the impeachment power was abused,\" one of Jo's legal representatives told reporters.",
                "By law, the court has 180 days to deliberate on the case, or until June 8 next year, three days after Jo's scheduled retirement. The rule is not legally binding.",
                "Meanwhile, Yoon Sang-do, the head of the Seoul Northern District Court, expressed his intention to resign on Monday, marking the first such move by a court chief since Jo's impeachment. The case has drawn keen public attention as the main opposition People Power Party and university students argue it could undermine judicial independence and the separation of powers.",
            ],
            "translation": [
                "헌법재판소는 이번 주 전원재판부 평의를 열어 조희대 대법원장의 탄핵심판이 어떻게 진행되고 있는지 논의할 예정이라고 한 재판관이 수요일 밝혔다. 이 전례 없는 사건은 국내외의 뜨거운 관심을 받고 있다.",
                "김형두 재판관은 기자들에게 재판관 9명 전원이 목요일 평의를 열 것이라고 말했다. 지난 목요일 탄핵심판 절차가 시작된 이후 처음 있는 일이다.",
                "조 대법원장은 지난 목요일 여당인 더불어민주당이 주도한 탄핵소추안이 국회를 통과한 뒤 직무가 정지됐다. 소추안은 2024년 윤석열 전 대통령의 실패한 계엄 시도 당시 사법권을 보호하기 위한 적절한 조치를 취하지 않았다는 등의 6가지 사유를 근거로 들었다.",
                "조 대법원장의 법률대리인 중 한 명은 기자들에게 “탄핵의 근거로 제시된 모든 사유를 검토하고 있다. 무엇보다 탄핵권이 남용됐는지 깊이 있게 살펴볼 것”이라고 말했다.",
                "법률상 헌법재판소는 사건을 180일 동안 심의해야 하며, 이는 내년 6월 8일까지다. 조 대법원장의 예정된 퇴임일(6월 5일) 사흘 뒤다. 이 규정은 법적 구속력은 없다.",
                "한편 윤상도 서울북부지방법원장은 월요일 사의를 표명했으며, 이는 조 대법원장 탄핵 이후 법원장으로서는 첫 사례다. 제1야당인 국민의힘과 대학생들은 이번 탄핵이 사법 독립과 삼권분립을 훼손할 수 있다고 주장하며 사건에 관심을 집중하고 있다.",
            ],
            "vocab": [
                {"id": "en-1-v1", "word": "deliberations", "forms": ["deliberations"], "pos": "명사 (복수)", "meaning": "심의, 평의", "note": "재판관들이 모여 사건의 쟁점과 법리를 논의하는 것", "style": "yellow"},
                {"id": "en-1-v2", "word": "unprecedented", "forms": ["unprecedented"], "pos": "형용사", "meaning": "전례 없는, 미증유의", "note": "이전에 한 번도 없었던 일을 뜻함", "style": "mint"},
                {"id": "en-1-v3", "word": "suspended", "forms": ["suspended"], "pos": "동사 (suspend의 과거분사)", "meaning": "직무가 정지된, 중단된", "note": "be suspended: 직무 정지 처분을 받다", "style": "yellow"},
                {"id": "en-1-v4", "word": "impeachment", "forms": ["impeachment"], "pos": "명사", "meaning": "탄핵 (소추)", "note": "impeach(탄핵하다)의 명사형", "style": "mint"},
                {"id": "en-1-v5", "word": "citing", "forms": ["citing"], "pos": "동사 (cite의 현재분사)", "meaning": "근거로 들며, 인용하며", "note": "cite A as B: A를 B의 근거로 들다", "style": "yellow"},
                {"id": "en-1-v6", "word": "alleged", "forms": ["alleged"], "pos": "형용사", "meaning": "~라고 주장된, 혐의의", "note": "아직 확정되지 않은 주장임을 나타냄", "style": "mint"},
                {"id": "en-1-v7", "word": "martial law", "forms": ["martial law"], "pos": "명사구", "meaning": "계엄", "note": "군이 일반 행정을 대신하는 비상 통치", "style": "yellow"},
                {"id": "en-1-v8", "word": "abused", "forms": ["abused"], "pos": "동사 (abuse의 과거형)", "meaning": "남용했다, 오용했다", "note": "abuse one's power: 권력을 남용하다", "style": "mint"},
                {"id": "en-1-v9", "word": "binding", "forms": ["binding"], "pos": "형용사", "meaning": "구속력이 있는, 의무를 강제하는", "note": "legally binding: 법적 구속력이 있는", "style": "yellow"},
                {"id": "en-1-v10", "word": "undermine", "forms": ["undermine"], "pos": "동사", "meaning": "약화시키다, 훼손하다", "note": "서서히 기반을 흔드는 이미지", "style": "mint"},
            ],
        },
        {
            "id": "en-2",
            "source": "The Korea Times",
            "date": "2026-12-16",
            "time": "11:36 KST",
            "byline": "By Jhoo Dong-chan",
            "title": "New culture minister focuses on artist, athlete rights in first site visits",
            "url": "https://www.koreatimes.co.kr/southkorea/20261216/new-culture-minister-focuses-on-artist-athlete-rights-in-first-site-visits",
            "summary": "Culture Minister Kang Yu-jung kicked off her first outreach tour by visiting arts and sports organizations in Seoul to discuss protecting the rights of artists and athletes.",
            "paragraphs": [
                "Culture Minister Kang Yu-jung, whose confirmation process was clouded by repeated school-zone traffic violations involving a vehicle registered in her name, kicked off her first outreach tour Wednesday, visiting arts and sports organizations to focus on protecting the rights of artists and athletes.",
                "Kang visited the Korean Artists Welfare Foundation in Seoul's Jung District and the Sports Ethics Center in Mapo District, the Ministry of Culture, Sports and Tourism said.",
                "The foundation runs social insurance, loan and child care support programs for artists. During her visit, Kang discussed how to use next year's sharply increased budget. Funding for artists' social insurance will rise from 1.5 billion won ($1.13 million) this year to 31.1 billion won, and the loan budget will more than double to 60 billion won.",
                "She also discussed revising the law on artists' rights to speed up investigations into sexual violence and unfair practices. At the Sports Ethics Center, Kang reviewed measures to keep people who commit serious human rights violations out of the sports community.",
                "\"I will carefully look at the difficulties on the ground behind the glamorous image of K-culture,\" Kang said. The visits came days after a confirmation hearing dominated by her driving record. Vehicles registered in her name were cited for 26 violations of the Road Traffic Act, including eight in school zones.",
            ],
            "translation": [
                "강유정 문화체육관광부 장관은 자신의 명의로 등록된 차량의 학교 앞(스쿨존) 교통법규 위반이 거듭되며 인사청문 과정이 어수선했지만, 수요일 첫 현장 방문을 시작해 예술인과 체육인의 권리 보호에 초점을 맞췄다.",
                "문화체육관광부에 따르면 강 장관은 서울 중구의 한국예술인복지재단과 마포구의 스포츠윤리센터를 찾았다.",
                "한국예술인복지재단은 예술인을 위한 사회보험, 대출, 육아 지원 사업을 운영한다. 강 장관은 방문에서 내년에 크게 늘어난 예산을 어떻게 쓸지 논의했다. 예술인 사회보험 지원금은 올해 15억 원(113만 달러)에서 내년 311억 원으로 늘고, 대출 예산은 600억 원으로 두 배 이상 커진다.",
                "그녀는 또 예술인 권리 보장법을 개정해 성폭력과 불공정 행위에 대한 조사를 앞당기는 방안을 논의했다. 스포츠윤리센터에서는 중대한 인권 침해를 저지른 사람들을 체육계에서 배제하기 위한 방안을 점검했다.",
                "“K컬처의 화려한 이미지 뒤에 있는 현장의 어려움을 세심하게 살펴보겠다”고 강 장관은 말했다. 이번 방문은 자신의 운전 기록이 인사청문회를 압도한 지 며칠 뒤 이뤄졌다. 그녀의 명의로 등록된 차량들은 도로교통법 위반으로 26차례 적발됐고, 그중 8건은 학교 앞에서 일어났다.",
            ],
            "vocab": [
                {"id": "en-2-v1", "word": "confirmation", "forms": ["confirmation"], "pos": "명사", "meaning": "인사청문; 확인, 검증", "note": "confirmation hearing: 인사청문회", "style": "yellow"},
                {"id": "en-2-v2", "word": "violations", "forms": ["violations"], "pos": "명사 (복수)", "meaning": "위반 (행위)", "note": "traffic violations: 교통법규 위반", "style": "mint"},
                {"id": "en-2-v3", "word": "outreach", "forms": ["outreach"], "pos": "명사", "meaning": "현장 방문, 대외 활동", "note": "outreach tour: 현장을 찾아가는 행보", "style": "yellow"},
                {"id": "en-2-v4", "word": "welfare", "forms": ["Welfare", "welfare"], "pos": "명사", "meaning": "복지, 후생", "note": "welfare foundation: 복지 재단", "style": "mint"},
                {"id": "en-2-v5", "word": "budget", "forms": ["budget"], "pos": "명사", "meaning": "예산", "note": "국가·기관이 쓸 수 있는 돈의 계획", "style": "yellow"},
                {"id": "en-2-v6", "word": "revising", "forms": ["revising"], "pos": "동사 (revise의 -ing)", "meaning": "개정하는 것; 수정", "note": "revise the law: 법을 개정하다", "style": "mint"},
                {"id": "en-2-v7", "word": "investigations", "forms": ["investigations"], "pos": "명사 (복수)", "meaning": "조사", "note": "investigate(조사하다)의 명사형", "style": "yellow"},
                {"id": "en-2-v8", "word": "glamorous", "forms": ["glamorous"], "pos": "형용사", "meaning": "화려한, 매력적인", "note": "glamorous image: 화려한 이미지", "style": "mint"},
                {"id": "en-2-v9", "word": "dominated", "forms": ["dominated"], "pos": "동사 (dominate의 과거형)", "meaning": "압도했다, 주로 차지했다", "note": "질문·관심의 대부분을 차지했다는 의미", "style": "yellow"},
                {"id": "en-2-v10", "word": "cited", "forms": ["cited"], "pos": "동사 (cite의 과거형)", "meaning": "적발되어 부과를 받았다", "note": "be cited for: ~로 범칙금·벌금 부과 대상이 되다", "style": "mint"},
            ],
        },
    ],
    # ─────────────────────────────── 한 줄 뉴스 ───────────────────────────────
    "briefs": [
        {
            "text": "이 대통령, 18일(현지시간) 플로리다 마러라고에서 트럼프와 4번째 한미 정상회담…핵추진잠수함·우라늄 농축·사용후핵연료 재처리가 주요 의제.",
            "source": "The Korea Times",
            "date": "2026-12-16",
            "url": "https://www.koreatimes.co.kr/foreignaffairs/20261216/lee-trump-to-hold-bilateral-summit-friday",
        },
        {
            "text": "이 대통령 국정수행 지지율 29.8%, 취임 후 처음 20%대로 하락…부정평가 68.5%.",
            "source": "연합뉴스",
            "date": "2026-12-16",
            "url": "https://www.yna.co.kr/view/MYH20261216005400038",
        },
        {
            "text": "서울 서대문구 남가좌동 빌라 화재…20대 여성 2명 심정지 뒤 호흡 회복, 7명 병원 이송.",
            "source": "KBS 뉴스",
            "date": "2026-12-16",
            "url": "https://news.kbs.co.kr/news/pc/view/view.do?ncd=8739908",
        },
        {
            "text": "이 대통령, 강금실 국정원장·임웅순 외교부 장관·홍익표 통일부 장관 후보자 인사청문보고서 재송부 요청.",
            "source": "연합뉴스",
            "date": "2026-12-16",
            "url": "https://www.yna.co.kr/view/MYH20261216006200038",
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
