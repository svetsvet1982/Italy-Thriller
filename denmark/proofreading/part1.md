# 1부(1–15화) 교정 기록

범위: `episodes/part1/ep01.md`–`ep15.md` (A2). 대사 수정은 `tools/apply_fix.py`로 원문과 `analysis_md/part1/`의 헤딩을 함께 고쳤고, 그 대사의 해설 블록(번역·단어표·문법)도 수정된 문장에 맞게 고쳤다. 장면 설명은 원문과 해설 원고 양쪽을 고쳤다. 학습 노트는 원문에만 있다(해설 원고에는 없음). `check_analysis.py 1–15` 전부 OK.

## 수정 목록

| 화 | 턴 | 수정 전 | 수정 후 | 이유(한국어, 짧게) |
|---|---|---|---|---|
| 1 | 학습 노트(문법 1) | *I gamle dage låste vi …*(44) | …(43) | 해당 대사는 43턴(잉에르) |
| 2 | 85 | Jeg kan sætte ham på listen for afbud. | Jeg kan sætte ham på afbudslisten. | 관용적 표현은 afbudsliste (어색함) |
| 2 | 88 | Jeg bor ovenpå. | Jeg bor ovenpå Jonas. | 장면은 27번지 가게인데 잉에르는 옆 29번지 3층(요나스 2층 위)에 삶 (불일치) |
| 4 | 24 | Ingen svar. | Intet svar. | 메일 한 통에 대한 답 → 단수 et-명사 svar는 intet (문법) |
| 5 | 88 | Den er lilla. Den er min yndlingsfarve. | Den er lilla. Det er min yndlingsfarve. | '보라색이 내가 좋아하는 색'—헬멧(den)이 아니라 내용을 가리키는 det (문법) |
| 7 | 5 | Du ringede i går om din læge. | Du ringede for en uge siden om din læge. | 벤트의 전화는 6화(9월 26일 토), 7화는 10월 4일(일) (불일치) |
| 7 | 29 | [lægger gaflen] | [lægger gaflen fra sig] | lægge는 장소·방향 보어 필요, '내려놓다'는 lægge fra sig (문법) |
| 7 | 87 | Min far har ikke flere blodtrykspiller. | Min far har næsten ikke flere blodtrykspiller. | 24턴에서 약이 금요일까지 남았다고 함(장면은 월요일) (불일치) |
| 7 | 학습 노트(문법 2) | *Du skal have fysioterapi*(20) | *Jeg skal have fysioterapi*(20) | 20턴 대사 그대로 인용 (불일치) |
| 8 | 22 | Han har kastet op to gange i morges. | Han kastede op to gange i morges. | 끝난 과거 시점 i morges → 과거형 (errata 기준과 통일) (문법) |
| 8 | 101 | Og du kan få gratis træningsprogram. | Og du kan få et gratis træningsprogram. | 셀 수 있는 단수 명사에 부정관사 누락 (문법) |
| 8 | 학습 노트(문법 1) | *i elleve måneder*(16) | …(72) | 16턴은 "Til elleve måneder", 해당 표현은 72턴 (불일치) |
| 9 | 2 | Jeg har heller ikke. | Det har jeg heller ikke. | 앞 문장을 받는 대용 det 필요 (문법) |
| 9 | 장면 3·4 | 바세 | 밤세 | 개 이름 Bamse 표기를 해설 번역(밤세)과 통일 (불일치) |
| 9 | 학습 노트(표현 10) | *Vær forberedt på, at …* | *lytte mere, end man taler* | 앞 표현은 9화 대사에 없음, 120턴 표현으로 교체 (불일치) |
| 10 | 학습 노트(문법 1) | *Det forstår jeg*(93) | *Så forstår du det*(93) | 93턴 대사 그대로 인용 (불일치) |
| 10 | 학습 노트(문법 2) | …, *Det er sådan, man siger det*(3). | (삭제) | at+부정사 예문이 아님 (불일치) |
| 11 | 82 | [lægger telefonen] | [lægger telefonen fra sig] | 7화 29턴과 같은 이유 (문법) |
| 12 | 장면 3 | "펑" 소리와 함께 | "딸깍" 소리와 함께 | 79턴 지문은 højt "klik" (불일치) |
| 13 | 13 | Hendes fly gik klokken syv. | Hendes fly skulle gå klokken syv. | 결항된 비행기 → '떠났다'가 아니라 '떠날 예정이었다' (불일치) |
| 13 | 67 | Men min ven Mads fra mit team gjorde ikke. | … gjorde det ikke. | 대동사 gøre는 det과 함께 (문법) |
| 14 | 38 | Det er Emil. Han vil stoppe … | Det handler om Emil. Han vil stoppe … | "Det er Emil"은 '에밀이다(전화 왔다)'로 오독됨, 화제 제시는 Det handler om (어색함) |
| 15 | 장면 5 | 몇 주 동안 열어 보지 않은 | 몇 달째 열어 보지 않은 | 118턴: 9월 이후 열어 보지 않음 (불일치) |

분류: 문법 8 · 어색한 표현 2 · 불일치 13 (합계 23)

## 확인했지만 고치지 않은 것

- **잉에르의 De/Dem/Deres** (2화~): 설정상 의도된 존칭. 에밀이 13화 3턴에서 잉에르에게 *De*를 쓰는 것도 장난스러운 존칭으로 보고 둠.
- **højvandslukke의 성** (3·4화, 2·3부에도 다수): 사전형은 *et højvandslukke*(또는 *en højvandslukker*)이지만 *en højvandslukke*도 실제 사용에서 매우 흔하고, 1–3부 전체가 *en/-n*으로 일관됨. 1부만 바꾸면 부 간 불일치가 생기므로 그대로 둠(아래 '부 간 문제' 참고).
- **15화 21턴 "Ingen svar."**: 프레벤이 두 번 썼으므로 복수(답장들)로 읽는 것이 자연스럽고 해설도 그렇게 설명함 → 유지. (4화 24턴은 메일 한 통이므로 intet으로 수정.)
- **1화 58턴 "Hvornår er annoncen lagt op?"**, **2화 18턴 "Hvornår har du sidst set ham?"**: *hvornår* + 상태 수동/현재완료는 구어에서 흔히 허용되는 형태라 유지.
- **1화 11턴 "er blevet stjålet i nat"**, **13화 6턴 "Der har været droner … i nat"**: 방금 지난 밤 + 결과 중심 현재완료는 덴마크어에서 자연스러움.
- **3화 19턴 "Vi er fireogtyve lejligheder i foreningen."**: 구어에서 쓰는 표현.
- **3화 103턴**: 책장 안건을 *eventuelt*에서 표결하는 것은 실제 총회 절차와 다르지만 이야기 구성이므로 둠.
- **5화 73·83턴**: 벤트가 모르는 번호는 받는다는 설정과 "판매원인 줄 알았다"는 말이 약간 엇갈리지만 코믹한 반전으로 보고 둠.
- **5화 68턴 "Dig og mig og morfar."**: 단독 구어 표현으로 허용.
- **6화 108턴 "Bare hold det her."**: 카드 단말기를 건네며 하는 말로 자연스러움.
- **7화 18턴 "kørt bus i fyrre år"**: 1979년 견습 종료 후 ~2024년 은퇴로 약 45년, 어림수로 허용.
- **9화 108턴 "Mere tryg"**: *tryggere*와 함께 둘 다 쓰임.
- **10화 34턴 "den bedste kaffe på gaden. Næstbedste efter hendes."**: 아비아야가 딸을 치켜세우며 스스로 고치는 농담으로 봄.
- **11화 13턴 "næsten en tredjedel af min løn"**: 실제 비율은 해석에 따라 다르나 대략적 표현으로 둠.
- **11화 108턴 "Det har din far lært mig."**: 유수프는 요나스의 1학년 때부터 친구라 벤트를 어릴 때부터 알았을 것이고 12화에서 같은 단톡방에 있으므로 불일치 아님.
- **11화 112턴 "Som Poul elskede det."**, **15화 13턴 "Et lille, libanesisk sted."**: 허용 범위의 구어/구두점.
- **2화**: 실제로는 PostNord 우체통이 2025년 말까지 모두 철거됐는데 잉에르가 2026년 9월에야 발견하는 것은 이야기상 설정으로 둠.
- **13화 장면 1 "생수 열두 병" / 2턴 "Tolv liter"**: 1리터 병이면 일치하므로 둠.

## 다른 부와 관련해 확인이 필요한 점 (상위 작업자에게)

1. **지문 "[lægger telefonen] / [lægger gaflen]"** (fra sig 없이): 21화 70턴, 26화 55턴, 35화 68턴(1부에서는 7화 29턴·11화 82턴을 *fra sig*로 고침). 같은 기준이면 함께 고칠 것.
2. **højvandslukke의 성**: 23·29·30·45화가 *en højvandslukke / højvandslukken*. 바꾼다면 1–3부를 한꺼번에(*et højvandslukke / højvandslukket*) 바꿔야 함.
3. **요나스의 성장지**: 7화 62턴·15화 42턴에서 요나스는 아마게르 출생·성장(기획서와 일치). 4화 16턴에서 유수프와 1학년부터 같은 반이었다고 하므로, 이후 부에서 유수프의 어린 시절을 뇌레브로(Mjølnerparken)로 묘사하는 대사가 있다면 '유수프 가족이 나중에 이사했다' 등으로 맞출 필요가 있음.
4. **완료형 + 명시적 과거 시점**: errata 기준(과거 시점 → 과거형)에 따라 8화 22턴을 고침. 다른 부에도 "har … i morges / i går" 류가 있으면 같은 기준으로 점검 권장.
