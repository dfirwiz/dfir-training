# 네트워크 보안 분석 과정 작성 기준

## 2026년11월6일 사례·공격자 모듈 마무리 범위

23강d1-14e는Conti(인쇄164~165),24강d1-14f는SolarWinds/공격자모듈정리(166~167)입니다. 계획1~26과기존공개번호·URL·본문은유지합니다. Conti유출/번역공개일,도구/행위/성공,정보수집/비밀획득,반출/전송량,요청/실제상태를구별합니다. SolarWinds빌드·서명·설치·후속활동/고객수·개별피해·발견/공개/보고,신뢰·인증·권한을분리하며‘GoldenSAML최초’는검증범위밖주장으로보류합니다. lab24는가상메타데이터비교이며실제서명·토큰·로그인검증이아닙니다. 다음25전체복습·26독립실습은미완료로남겨전체첫째날누락대응을점검합니다.

## 2026년11월5일 실제 사례 모듈 분할

21강d1-14c는Mirai(인쇄161),22강d1-14d는Colonial Pipeline(162~163),23강d1-14e는Conti(164~165),24강d1-14f는SolarWinds/모듈정리(166~167)로세분화합니다. 복습d1-15/종합실습d1-16은25/26강이며이미공개된26강의번호·ID·URL·본문은보존합니다. 21/22완료범위는161~163만이며나머지는읽기/계획입니다. Colonial의2020표기를공식2021로수정하고당시가장이른증거/실제최초·IT중단/OT직접침해·재가동시작/정상화·차량점검거리/배관길이·압수량/전체피해회복을구별합니다. 자체lab22는가상시간구간의계산이며실제사건로그나인과판정이아닙니다.

## 2026년11월5일 공격자 모듈 분할

1권 인쇄152~160/PDF154~162를19강d1-14(목적·역할)와20강d1-14b(대상선택·출처별이름·자체비교)로 나눕니다. 사례161~167은21강d1-14c부터 이어가며 완료범위로 앞당기지 않습니다. 기존검토/종합실습은22/23강이고 이미공개된24강의번호·ID·URL·본문은보존합니다. 대상선택과실제영향을독립평가하고APT1발표일2013-02-19,Microsoft2023날씨,GTIG2026두단어/UNC유지,출처간부분중첩/이름충돌을공식자료로대조합니다. source-qualified lab20은독립가상자료의로컬계산이며실제귀속/제품/보고서조회가아닙니다. 배포/공개일치후진도갱신을유지합니다.

공개 과정 제목은 **블루팀 필수 지식: 보안 운영과 분석**입니다. 타사 강의 식별자와 원본 교재 파일·화면은 공개 콘텐츠에 넣지 않습니다.

기존 과정과 독립적인 목차와 회차 번호를 사용합니다. 사용자와 검토한 본문은 배경·비유·예제·조건·한계·표·다이어그램·복습 해설을 축약하지 않고 옮깁니다. 먼저 채팅에서 강의를 검토하고 게시 지시가 있을 때 게시합니다.

- 본문 원본: `content/network-security/01-network-architecture.md`
- 과정 정보: `content/network-security/course.json`
- 생성 명령: `python scripts/build_network_security.py`
- 게시 경로: `courses/network-security/`
- SVG와 전용 스타일: `assets/network-security/`
- 진행 기록: `.learning/network-security-progress.json`

그림은 모바일에서도 읽을 수 있는 SVG 이미지로 실제 본문에 삽입합니다. 표와 코드는 내부 가로 스크롤을 사용합니다. 최신 보충은 1차 출처와 확인 날짜를 유지합니다. 자체 예제와 실제 자료 분석 결과를 명확히 구분합니다.

첫 회차는 채팅 승인본의 교육 내용 13절, 그림 4개, 표 5개, 복습과 해설 10개를 유지했습니다. 변경은 공개 과정 명칭·쪽수 안내 조정과 다이어그램의 SVG 변환에 한정합니다.

## 2026년 11월 2일 게시 방식 변경

사용자는 3강부터 채팅에 초안을 보여주지 않고 웹사이트에 직접 작성·게시하도록 명시적으로 승인했습니다. 별도 채팅 검토 승인 없이 원문 범위 확인, 독립적인 상세 강의 작성, 표·그림·복습·최신 보충, 검증과 배포 확인까지 완료합니다. 교육의 깊이와 관측 사실·가설·미확인 결론의 구분은 그대로 유지합니다.

## 2026년 11월 3일 과정명·날짜별 목차 개편

사용자 요청에 따라 네트워크 중심 제목을 블루팀 필수 지식 전체를 포괄하는 제목으로 변경했습니다. `course.json`의 `days`를 메뉴의 기준으로 삼고, 첫째 날부터 여섯째 날까지 하위 강의를 묶습니다. 준비 중 항목은 링크로 만들지 않습니다.

기존 공개 강의 1~6은 둘째 날 1~6강으로 배치하며 URL·본문·예제·그림·표·복습 해설을 유지합니다. 본문을 메뉴 변경에 맞추려고 요약하거나 다시 번호 매기지 않습니다. 다음 집필은 첫째 날 1강부터 시작합니다. 첫째 날부터 차례로 상세 범위를 나눠 쓰며 준비 중 목차는 집필 과정에서 세분화할 수 있습니다. 여섯째 날은 원본 실습 자료의 제공을 의미하지 않는 독립 종합 실습 계획입니다.

## 2026년 11월 3일 매시간 두 강의 직접 게시

사용자는 1시간 간격으로 다음 강의 두 개씩 업데이트하는 반복 작업과 첫 두 강의의 즉시 게시를 명시적으로 승인했습니다. 현재 채팅에 연결된 heartbeat 자동화는 `automation-2`입니다. 각 실행에서 최신 원격·진행 기록을 읽고 날짜별 순서대로 다음 두 강의를 선택하며, 미완료 원고·배포가 있으면 재작성하지 말고 이어갑니다. 범위가 크면 회차를 세분화하고 상세 설명을 유지합니다. 모든 범위와 최종 누락 점검까지 끝나면 해당 자동화만 비활성화합니다.

화면·본문에 원래 과정 식별자를 쓰지 않고, 실행하지 않은 VM·실습 결과를 만들지 않습니다. 첫째 날 2강은 원본 워크북·VM 이미지에 접근하지 못한 한계를 밝힌 독립 환경 준비 강의입니다. 무해한 파일 실험만 직접 실행했으며 원래 VM 실습의 수행 완료를 뜻하지 않습니다.

## 2026년 11월 4일 네트워크 관측 범위 분할

상세 설명을 유지하도록 본문 1권 인쇄 46~68쪽의 범위를 첫째 날 5강(네트워크·단말 관측)과 6강(클라우드 관측·로그 중앙화)으로 나눕니다. 새 내부 ID `d1-05b`를 6강으로 추가했으며, 기존 준비 중 ID `d1-06`의 이벤트·경보·사건 범위는 화면 7강으로 이동합니다. 이후 준비 중 회차 번호도 1씩 이동합니다. 이미 공개된 강의의 ID·URL·본문은 유지합니다. 다음 대상을 선택할 때 ID의 끝 숫자를 화면 번호로 가정하지 말고 `number`와 `next_lesson`, 진행 기록의 `lesson_id`를 읽습니다.

## 2026년 11월 4일 이벤트·경보 모듈 분할

인쇄69~85쪽의 모듈을 상세히 다루기 위해 첫째 날7강(이벤트·경보·사건, 수집·전달·분류)과8강(시그니처·이상 탐지, 조건 검증·품질·해석)으로 나눴습니다. 새 화면8강의 ID는 d1-06b이며 사건 기록과 처리 흐름 d1-07은 화면9강으로 이동합니다. 이후 준비 중 번호도1씩 이동합니다. 기존 공개12개 강의의 번호·ID·URL·본문은 유지합니다. 다음 집필은 화면9강/ID d1-07, 인쇄86쪽/PDF88쪽부터입니다. 최신 progress/course.json이 이 설명보다 우선합니다.

과거 정의의 단순화는 NIST SP800-61r3와 대조하고, 경보 동작/최종 패킷 판단·탐지 조건 정확성/악성 정답·이상 점수/실제 악성을 구별합니다. 클라우드 전환은 아직 준비 단계로, 이번 작업과 기존 hourly heartbeat는 로컬에 남아 있습니다.

## 2026년 11월 4일 사건 관리·자체 기록 실습

사용자가 다시 첨부한 본 교재 다섯 권을 계속 기준으로 사용합니다. 원문과 기존 식별 해시의 일치는 별도 로컬 SOURCE-MATERIALS.md에 기록했습니다. 이번 범위는 1권 인쇄86~107쪽입니다. 첫째 날9강/ID d1-07은 사건 기록·플레이북·분류·지표, 10강/ID d1-08은 TheHive 개념과 자체 JSON 기록 검사로 구성하며 기존 번호는 바꾸지 않습니다. 별도 원본 워크북·가상 위키·VM을 확보하지 못했으므로 원래 실습을 실행했다고 쓰지 않습니다.

TheHive의 과거 무료 공개 소스 소개와 현재 Community/상용 라이선스 조건을 구별합니다. 작업 로그의 형식 조건과 실제 조사 품질, 케이스 종결 시 남은 작업이 닫히는 제품 동작과 팀의 완료 원칙도 구별합니다. 자체 검사는 제품 API나 실제 사건의 진실성을 검증하는 도구가 아닙니다. NCISS 공식 자료는 이번 확인에서403으로 접근하지 못해 과거 설명과 자체 계산을 구분하고 현행 공식 등급으로 지시하지 않습니다.

## 2026년11월4일 위협 정보 모듈 분할

1권 인쇄108~120쪽은11강(위협 정보 원리·요구·맥락)과12강(플랫폼·피드·안전한 공유)으로 작성합니다.121~131쪽 MISP 자료 모델과 세부 흐름은 새13강/ID d1-10b로 나누고 기존 실습 d1-11은14강으로 옮깁니다. 이후 준비 중 번호도1씩 이동하며 기존 공개 강의의 번호·ID·URL·본문은 유지합니다. 다음 회차는 최신 course.json과 progress의 ID·number를 읽어 선택합니다.

현재 보충은 NIST800-150의 발행 연도, STIX/TAXII2.1 확정 표준, FIRST TLP2.0, 제품 에디션/라이선스의 확인 범위를 구별합니다. 값·유형·시간 일치와 침해 판정, 원출처와 재배포, 완료분 정밀도와 미검토 자료, 디팽과 실제 통제·행동 허가를 구별합니다. 제품·피드·외부 공유는 실행한 것처럼 쓰지 않습니다.

## 2026년11월4일 MISP 자료 모델과 독립 기록 실습

첫째 날13강 d1-10b는1권 인쇄121~131/PDF123~133의 MISP 모델·분류·관측·상관관계·공유·수동/자동 흐름이다.14강 d1-11은132~133/PDF134~135의 별도 워크북 실습 안내와 연결하되, 해당 원본을 확보하지 못해 자체 가상 보고서·무해한 텍스트·로컬 기록 검사6파일로 독립 실습을 제공한다. 원래 제품 실습 완료를 의미하지 않는다. 다음은 화면15강 d1-12의 SIEM 모듈이다.

현재 MISP2.5 코드/공식 안내와 대조해 사이팅1은 미탐이 아닌 오탐으로 설명한다. 같은 해시에서 동일 행위자로 건너뛰지 않으며, to_ids/게시/메일/동기화/실제 적용을 구별한다. TLP2.0과 제품 배포 범위·내부 인스턴스 예외도 구별한다. 자체 training-cti-v1은 MISP 스키마/API가 아니고 형식 조건 통과는 내용의 진실·전달 허용을 검증하지 않는다. 근거 없는 내부 관측 주장이 통과하는 한계도 직접 실행해 공개 설명에 포함한다.

## 2026년11월5일 SIEM 처리와 검색·사용 사례 분할

1권 인쇄134~145/PDF136~147을15강 d1-12의 SIEM 파이프라인과 새16강 d1-12b의 사용 사례·KQL·자체 고정창 계산으로 나눈다. 자동화 d1-13은17강, 이후 준비 중 번호도1씩 이동하며 첫째날 계획20개가 된다. 다음은 인쇄146/PDF148이다. 기존 공개 번호·ID·URL·교육 본문은 유지한다.

현재 보충은 ECS의 시각/자료형·역할, 현재 data view와 과거 index pattern, KQL 문서 선택과 별도 집계·정규식의 차이이다. 자체 Python 결과는 제품 규칙·KQL 실행이나 실제 공격의 검증이 아니다. 수신행/고유사건/계정/후보/실제공격 단위와 지연·누락·중복을 구별한다. 원래 워크북·VM 실습 완료를 주장하지 않는다.

빌더는 인라인코드 안의 거듭제곱 별표를 보존하고 기존 강조를 유지하도록 고쳤다. 이전14강의 lab14 링크가 Markdown 텍스트로 남아 있던 문제도 실제href로 수정했으며 설명은 축약하지 않는다. 새lab16도 실제다운로드href/존재를 검증한다. 브라우저는 이번 초기화 후 목록이 비어 iab 사용 불가였으므로 실제화면미검증을 기록한다.

## 2026년11월5일 자동화와 도구 연동·지식 관리 분할

1권 인쇄146~151/PDF148~153을17강 d1-13의 자동화/사람의판단과 새18강 d1-13b의 도구연동/지식·코드/독립오프라인재생으로 나눈다. 공격자 d1-14는19강,뒤준비중번호도1씩이동해첫째날계획21개가된다. 다음152/PDF154로드맵과153/PDF155공격자본문부터이며기존공개번호/ID/URL/본문은보존한다.

재시도·멱등성·부분실패·계획/실제효과·조회/내부관측·판단/권한을구별한다. 자체재생은가상상태를읽고한실행안의로컬계획만중복제거하며제품API·영속상태·분산한번만실행보장이아니다. 현재보충은TheHive6/Flow/Functions·Cortex의범위,NodeRED/n8n라이선스차이,WHOIS/RDAP의gTLD범위,패시브DNS/GeoIP관측한계,Git이력/비밀관리차이에집중한다.본문계산은제품성능주장이아니다.


## 2026년11월6일 첫째 날 마지막 복습·독립 종합 실습과 범위 점검

첫째 날25=d1-15는1권 인쇄168~170의 최종 정리/전환을 독립 조사 상황으로 연결하고,26=d1-16은171~172의 별도워크북 실습 안내를 자체 가상 로그/메모리SQL 실습과 연결합니다. 실제 원본은174PDF쪽/인쇄1~172쪽이며167쪽이 끝이 아닙니다. 회차별 원문대응·전체쪽 색인·기존강의 절과 선택 원문 재확인의 최종 범위점검은 .learning/reviews/blue-team-day01-batch13-20261106.md에 남깁니다. 별도워크북/위키/VM을 확보·실행한 것처럼 표시하지 않습니다. 기존30본문은 보존합니다.

다음은2권의원문순서와기존둘째날1~6의상세대응을먼저점검한뒤가장앞선미완료범위입니다. 계획ID7은HTTP(S)분석이지만대응점검없이누락없음을가정하지않습니다. 공개번호/URL/본문은유지하며필요하면미공개범위를세분합니다. 자동화는전체과정이끝날때까지유지하고클라우드전환완료나PC종료후실행을주장하지않습니다.


## 2026년11월6일 둘째 날 기존 범위 점검과 HTTP 분석 분할

기존둘째날1~6의공개번호·ID·URL·본문을보존하고2권5~106쪽과대응을점검했습니다. 실제5~30쪽재독,31~106쪽전체항목색인/기존상세검토기록/현재강의절/선택원문을대조했으며,모든본문을새로완독했다고표현하지않습니다. 별도워크북실행한계는유지합니다. 새7강ID7은107~116쪽의URL평판·화면·샌드박스·UA·쿠키,8강d2-07b는117~123쪽의Base64·파일·주기·IP요청입니다. 상세대응은blue-team-day02-batch01-20261106.md에남깁니다.

얕게요약하지않도록나머지124~129는새9강d2-07c(리디렉션/공격흐름),130~136은새10강d2-07d(TLS관측)로분할하고원래실습ID8은11강으로옮깁니다. 기존미공개SMTP부터도3씩옮겨둘째날계획15강입니다. 게시된번호는바꾸지않습니다. 실제원문107~138은읽었지만완료범위는이번107~123만입니다.

현행보충은URL도메인평가의범위/새스캔과기존조회/Unlisted와Private/UA축소·고정값/쿠키암호화층/Base64패딩·엄격성/현재HTTP2객체내보내기구현/루트POST정상API를구별합니다. 자체8파일실습은무해한텍스트PCAP와별도CSV이며원본실습·Wireshark·실제공격실행이아닙니다.


## 2026-11-06 day2 batch02 — displayed9/10

Original volume2 printed124–136/PDF126–138 reopened completely. HTTPattackflow/serverattempt/delivery/camouflage in9; TLSvisibility/certificates/proxy/keys/ECH/fingerprints in10. CurrentTLS1.3RFC9846July2026 and ECHRFC9849March2026 explicitly correct historical references. IndependentfictionalJSONonly; nooriginalattackcommands/liveprobe/keycollection/decrypt/workbookexecution. Six400pxoriginalSVG,2comparison tables,30immediateQ&A,22localconditionchecks;34oldbodies preserved. Original137–138exercise NEXT11=numericID8; SMTP139+ afterwards, splitunpublishedscope ifnecessary. No renumbering or URLchanges. Review blue-team-day02-batch02-20261106.md; do not markcompletedbeforedeployment/publicproof. Courseunfinished,automationlocalactive.


## 2026-11-06 day2 batch03 — displayed11/12

Original137–149/PDF139–151actuallyreopened.137–138onlyseparateworkbookpointer;11explicitindependentHTTP/HTTPSpracticeusingoldharmlessPCAP+separatefictionalreports,nooriginalworkbookcompletionclaim.12coversSMTPdelivery/commands/envelopevsmessage/Received/trust/timezones139–149. SplitonlyunpublishedSMTP:13=d2-09b150–155SPF,14=d2-09c156–160DKIMDMARC;followingplans15–17. Preservepublishednumbers/IDs/URLs/prose.25localconditionruns/6originalSVG/4tables/30immediateQ&A,36oldbodiespreserved. CurrentOutlookclassic/new/webmenu,SMTPUTF8/STARTTLS/portroles/NullMX/case/Receivedprovenancecorrections. FreshIABavailable,desktop/mobile390pxQAinprogress;recordactualchecksandlimits. Reviewblue-team-day02-batch03-20261106.md. Wholecourseunfinished,localautomationactive;deployment/publicproofbeforeprogresscomplete.


## 2026-11-07 day2 batch04 — displayed13/14

Original150–160/PDF152–162all11pagesactuallyread;13=d2-09b150–155senderclaims/SPF/headers;14=d2-09c156–160DKIM/alignment/DMARC/summary. Preserve38oldbodies/IDs/URLs/numbersandcompactred-teamhomepage. Sixoriginal400pxSVG/3tables/26immediateQ&A/35localconditionruns;noDNS/SMTP/cryptographicverification/originalworkbook. CurrentDMARCRFC9989May2026replaces7489/9091;report9990/9991,TreeWalk/pctremoved/t;implementationsmaydiffer. Freeze38oldshownupdateNov6datesratherthanrelabelingoldproseNov7. BrowserunavailablefreshWorksettingsinventory;staticKoreanfontbounds[]/contactsheetonly. Reviewblue-team-day02-batch04-20261107.md. Nextstartsoriginal161/PDF163additionalprotocols;readandsplitunpublishedscopefordepth. Deployment/publicproofbeforecompletion;wholecourseunfinished/automationlocalactive.


## 2026-11-07 day2 batch05 — displayed15/16

Original161–176/PDF163–178actuallyread,completeonly161–168/PDF163–170thisbatch.15numericID10DHCP/16d2-10bSMB;splitonlyunpublishedfordepth.Next17d2-10c169–172SSH/RDP/VNC/WinRM,18d2-10d173–176FTP/ICMP/RMM/policyprovisional;summaryID11now19/emailworkbookID12now20. Preserve40publishedprose/IDs/URLs/numbers/datesandcompactredhome. OwnDHCP4/3framePCAPs+fictionalleaseandSMBclaimJSON;38localruns/9inputsunchanged/dpkt4independentframes. NoactualDHCP/SMB/Windowslogs/remoteexecution/workbook. Six400pxSVG/3tables/30immediateQ&A. SourceDORAaddress/response/firstoffer/MAC8octeterrorsandSMBadminrequired/SMB2switch/3.1.1/signing-role/QUIC/logon-vs-executionoverclaimscorrected. Reviewblue-team-day02-batch05-20261107.md. Browserdisabledfreshinventory/staticonly. Deployment/publicproofbeforecompletion;automationlocalactive/courseunfinished.


## 2026-11-07 day2 batch06 — displayed17/18

Reopened169–172/PDF171–174,completeonly169–171thisbatch.17d2-10cSSH169–170/18d2-10c-rdpRDP-VNC171;unpublishedWinRM172now19d2-10c-winrm/FTPetc173–176now20d2-10d/summaryID11now21/emailworkbookID12now22. Preserve42oldprose/IDs/URLs/numbers/datesandcompactredhome. Sixoriginal400pxSVG/4tables/30immediateQ&A/6textdownloads/36stdliblocalconditionruns. SSHphysicalinitiationvslogicalrequest/roles/loopback/listen-exposure/permission-reachability/model-vs-actual;RDPflow/auth/session/activity/4778-4779otheruses/currentstatus/approvalseparate. CurrentupstreamOpenSSHnotallinstalledversions/RealVNCv8-v7and2026-08-26encryptionconditions/RDSroles-ports/Windows365scope. NoactualSSH-RDP-VNC/Windowslogs/packetanalysis/workbook. Browserdisabledfreshinventory/staticKoreanfontbounds[]/contactsheetonly. Reviewblue-team-day02-batch06-20261107.md. Deployment/publicproofbeforecompletion;wholecourseunfinished/automationlocalactive.


## 2026-11-07 day2 batch07 — displayed19/20

Reopened172–176/PDF174–178all5pages;completeonly172–173.19d2-10c-winrmPowerShell/20d2-10dFTP. Splitonlyunpublished21d2-10d-icmp174/22d2-10d-rmm175–176;summary23/emailworkbook24plan. Preserve44publishedbodies-dates-IDs-URLs-numbersandcompactredhome.41sections133paragraphs3tables6original400pxSVG30immediateQ&A/8downloads(2syntheticPCAPs).35stdliblocalprocessruns/8inputSHA256unchanged/dpkt1.9.8independent13framesIP-TCPchecksums/MAC/datareferencecrosscheck. PSRPvsWinRMandSSH,HTTPmessageprotectionvsTLS/Basic/TrustedHosts/defaultroles-versions/actualexecutionseparate. FTPcontrol-data/EPSV/active-passive/TYPEI/STOR-replies/FTPSvsSFTP/browserremovalhistory/Targetreportbounded.13frames15bytesmatchtruevs12frames9bytes/6short/nullwhile226present;missingtailnotinternalgap/noactualserverstoredproof. Noactualremoting-FTP/authentication/configuration/Windowslogs/originalworkbook-VM. BrowserdisabledfreshCUAinventory/staticMalgunfontbounds[]/revisedcontactsheetviewed. Reviewblue-team-day02-batch07-20261107.md. Deployment/publicproofbeforecompletion;wholecourseunfinished/automationlocalactive/cloudmigrationincomplete.


## 2026-11-07 day2 batch08 — displayed21/22

Reopened174–178/PDF176–180all5pages;completeonly174–176.21d2-10d-icmpICMP174/22d2-10d-rmmremotetools-trafficbaseline175–176. Preserve46publishedbodies-dates-IDs-URLs-numbers/compactredhome.34sections111paragraphs3tables6original400pxSVG26immediateQ&A/6downloads(1syntheticPCAP).34stdliblocalprocessruns/6inputSHA256unchanged/dpkt1.9.8independent6framesIP-ICMPchecksums/MAC/echo-quote. ICMPprotocol-not-port/echo-vs-error/65507IPv4headerassumptions/MTU-fragmentation-DF/IPv6separate/allICMPblocknotuniversal;matchingbyte-vs-length/quotedUDPport-notICMP/actualnetwork-unverified. Remoteproduct-name-signature-TLS-vs-user-tenant-approval-activity/baseline-match-deviation-unknown/semiopentimewindow/portnotproduct/allowlistnotnormalproof/DPIencryptedlimits/layeredoutboundpolicy. Noactualping-RMM-authentication-config-Windowslogs-incidentPCAP-workbook-VM. FreshCUAbrowserdisabled/staticMalgunfontbounds[]/minusglyphfixed-ASCII/revisedcontactsheetviewed. Reviewblue-team-day02-batch08-20261107.md. Next23numericID11printed177–178summary/24numericID12printed179–180separateworkbookpointer;actuallyreopenbeforewriting. Publicationproofbeforecompletion;wholecourseunfinished/localautomationactive/cloudmigrationincomplete.


## 2026-11-07 day2 batch09 — displayed23/24 and conceptual coverage audit

Actuallyreopened177–180/PDF179–182all4finalpages;23numericID11synthesis/24numericID12independentemailworkshop. Preserve48oldbodies-dates-IDs-URLs-numbers/compactredhome.34sections113paragraphs3tables6original400pxSVG28immediateQ&A/8downloads(2CRLFEMLs).34stdliblocalruns/8inputSHA256unchanged/rawCRLF-header-hash/UTC4secondcrosschecks. Visibilityrequired-kindvsavailableflow/latewindow-path-negativeconditions/actualstagefalse;mailheaderreportvsprovenance/strictdomainalignmentOR/From-vs-envelope-signer/Atrue-underclaim-Bnull/noactualDNS-crypto-delivery-useraction. CurrentTLS9846replaces8446stillTLS1.3,DMARC9989+reports9990/9991/8601trustboundary. Priorreviewrangeassignments5–176+22manuscriptsectioninventory+fresh177–180readcover5–180withoutidentifiedunassignedtechnicalranges;notfreshfullvolumeread/originalworkbookcompletion.86–87/137–138/179–180pointersremainoriginalexecutionunverified. FreshCUAbrowserdisabled/staticMalgunfontbounds[]/contactsheetviewed. Nextday3display1startsvolume3printed5/PDF7;first5–27tacticrangeactuallyreadandsplitonlyunpublishedfordepth. ThirdvolumePDF1–8heads/introonlypartiallypreviewed-notcompletion. Reviewblue-team-day02-batch09-20261107.md. Deployment/publicproofbeforecompletion/wholecourseunfinished/localautomationactive/cloudmigrationincomplete.


## 2026-11-07 day3 batch01 — displayed1/2

Volume3printed5–27/PDF7–29actuallyread;25–27separatelyreread after truncation;completeonly5–14/PDF7–16,15–27read-ahead.1d3-01endpointcontext-initialaccess/2d3-01bexecution-persistence-discovery;splitonlyunpublished15–18privilege3d3-01c/19–21credentials4d3-01d/22–27lateralmovementcollectionexfil5d3-01e/olddefense28–52now6. Preserve50oldIDs-URLs-numbers-bodies-dates/compactredhome.35sections124paragraphs3tables6original400pxSVG28immediateQ&A/6textdownloads32localruns6inputhashunchanged. ClaimscomparisonnotOSpermissions/realprocess-task-command-loggingcausality. CurrentMITREv20.1/15tactics/StealthTA0005-DefenseImpairmentTA0112vs2022names;MSUAC-context/SQLxp_cmdshelldisabled-role-proxy/AppControlaudit-enforce/Runlogon/tasktrigger-principal/ASDLOTLbaseline. FreshIABavailable:desktopand390pxmobilepreview/firstfigure/pageoverflow/table-codeinternaloverflowchecked;all6staticfontbounds[]/contactsheetviewed. Reviewblue-team-day03-batch01-20261107.md. Deployment+68publicproofbeforecompletion;wholecourseunfinished/localautomationactive/cloudmigrationincomplete.


## 2026-11-07 day3 batch02 — displayed3/4

Actuallyreopenedvolume3printed15–21/PDF17–23all7pages;printed18/21privatePNGviewed.3d3-01cprivilegeboundaries/4d3-01dcredentialevidence.39sections135paragraphs4tables6original400pxSVG32immediateQ&A/6textdownloads32localruns6inputhashunchanged/8handintegercrosschecks. ClaimANDandbyteintervalnotOSpermissions/exploit;credentialkind-linkclaimsnotsecretcollection/reuse/authentication/causality. Sourceoverclaimsaboutalwaysadmin/permanent/anyfile-anyprocess/allusers-plaintext/inmemoryAVimpossiblecorrected;currentMSAPI-DLL/AMSI/archivedPowerSploit/DirtyPipeinitialfixedvsbackport/LSA-CGversionscope/Sysmon15.22Event10/PS5.1vs7.6channelschecked.52oldpublishedbodies-dates-IDs-URLs-numberingandcompactredhomepreserved. Nextonlyunpublishedsplit5d3-01e22–23lateralcollection/6d3-01f24–27exfil,olddefense28–52now7/rest+1;reopenactualsourcebeforenextwriting. FreshIABdesktop390pxmobilefigures/table-codeinternaloverflowviewed;6SVGfontbounds[]/contactsheetviewed. Reviewblue-team-day03-batch02-20261107.md. Actions+70publicproofbeforecompletion;wholecourseunfinished/localautomationactive/cloudmigrationincomplete.


## 2026-11-07 day3 batch03 — displayed5/6

Actuallyreopenedvolume3printed22–27/PDF24–29all6pages;printed25/26privatePNGviewed.5d3-01elateralcollection/6d3-01fexfiltration-egress;38sections129paragraphs3tables6original400pxSVG32immediateQ&A/7textdownloads32localcomparisonruns7inputhashunchanged plusactualzlib1.3.2own34→41bytes. Initial42guesscorrectedbyactualprobebeforebuild. Request-response/read-auth-copy/ownreference34byteSHAclaimnotactualremoteorigin;egress5ANDfields3allowrules/role-not-port/protocolclaimnotactualapp/unknown-vs0/exactratefractionsnotactualfirewall-content-exfiltest. CurrentMITREpurposes-stage-archive/MSPsExecv2.44Nov5display-WMI/OpenSSH-X11/7zcapabilities/NIST2009necessarytraffic-defaultdeny-inspectionvsMSactualrules/TLS9846andHTTP9110scope. Sourcealllateralrequiresnewcode/mustgigabytes-slow-split-staging-allkillchain/CLIonlydecrypt/any443safe/denylogmandatoryoverclaimscorrected.54oldpublishedbodies-dates-IDs-URLs-numbering/compactredhomepreserved. FreshIABdesktop390pxmobiletwofigures/pager/table-codeinternaloverflowviewed/all6staticfontbounds[]/contactsheet. Reviewblue-team-day03-batch03-20261107.md. Actions+73publicproofbeforecompletion;next7source28/PDF30defense28–52actuallyreadandsplitonlyunpublishedfordepthbeforeWindowslogs;wholecourseunfinished/localautomationactive/cloudmigrationincomplete.


## 2026-11-07 day3 batch04 — displayed7/8

Actuallyreadvolume3printed28–41and42partial;completeonly28–36/PDF30–38;34–36privatePNGviewed.7d3-02assets-vulnerabilities-patch/8d3-02bmitigation-isolation;35sections142paragraphs4tables6original400x565SVG32immediateQ&A/6textdownloads29localclaim-timecomparisonruns6inputhashunchanged. Own0<=age<86400/2of6=1over3/false-vsunknown/activationnotinstall;app-system-defaultinheritunknownnotnotset/support-runtime-audit-blockseparate;notactualnetworkscan-patchinstallation-OSmitigationquery-exploit-credentialmemory-policychange. CurrentCISv8.1Control7vsold3/Nmapstates-NSE/RedHatbackport/NIST80040r4abstract/EMET2018ended/DEP-CFGnonaudit/ASRnotE5only-Defenderactiveconditions/CGparticularsecretsconditionaldefault/MDAGWin11-24H2unavailableextensionsretired-Officedeprecated/PV-FileBlocktrustscope.56oldpublishedbodies-dates-IDs-URLs-numbers/compactredhomepreserved. FreshIABdesktop-390pxmobilefigures-tablecodeinternaloverflow/7to8pager;6staticfontbounds[]/revisedcontactsheetlabel-arrowseparation. Reviewblue-team-day03-batch04-20261107.md. Actions+74publicproofbeforecompletion;next9d3-02c37/PDF39remaining37–52actuallyread-furthersplitforadequatedepthbeforeWindowslogs(currently10planned). Wholecourseunfinished/localautomationactive/cloudmigrationincomplete.


## 2026-11-07 day3 batch05 — displayed9/10

Actuallyreopened37–42/PDF39–44;completeonly37–40/41–42read-ahead;37–39privatePNGviewed.9d3-02chostfirewall37–38/10d3-02dAV39–40;newunpublished11d3-02e41–52remainingdefenseprovisional/oldWindows12/rest+2.33sections130paragraphs3tables6original400x565SVG32immediateQ&A/8textdownloads32offlinecomparisonruns8inputhashunchanged. Firewallvantage-directions-localremote-profiles-defaults-explicitrule-vsactualengine/loglocal-central/WFP5156-5157scope/specificscanner6fields+timeagreementnotapproval. AVsignatures-behavior-MLhybrid/AMSI-memorynotinvisible/active-passive-vsinstalled/labels-hash-path-rarity-notproof/detection-action-failure/metadata-vssamplesubmission/customerpolicy;own7rows6IDs5inwindow2hashgroups1unknown/20byteLFrefhashesnotAV/EICAR.58oldbodies-dates-IDs-URLs-numbers/compactredhomepreserved. FreshCUAbrowsersdisabledinWorksettings/noUIbypass/currentmobileonlystaticCSSwrappersSVGfontbounds/contactsheetnotactualbrowserQA. Reviewblue-team-day03-batch05-20261107.md. Actions+78publicproofbeforecompletion;next11from41/PDF43actualread41–52andcontinuation43/furthersplitunpublishedfordepthbeforeWindowslogs. Wholecourseunfinished/localautomationactive/cloudmigrationincomplete.


## 2026-11-07 day3 batch06
11강실행통제41~43/12강FIM지속성44~45로세분화. 13d3-02g는46부터잔여방어실제재독후분량조정;Windows로그14강예정/총23계획. 기존60게시본문날짜IDURL보존. 명령실행모형과실제제품구분/3076vs3077/서명-해시-경로/기준선-관측공백-설정발동실행을상세설명. 검토.learning/reviews/blue-team-day03-batch06-20261107.md. 배포공개게이트이전완료집계금지.


## 2026-12-02 day3 batch07 재개
13관리환경/권한46~47·14EDR48.11월중단원고보존후실습그림완성/공식근거재확인. 다음15d3-02i49~52잔여분할필요/Windows로그16예정/총25계획. 현재CUA불가로정적시각검증만/브라우저우회없음. 검토.learning/reviews/blue-team-day03-batch07-20261202.md. 배포공개검증이전완료집계금지.


## 2026-12-02 셋째 날 15·16강

3권 인쇄 49~52쪽을 재독했다. 15강은 49쪽 자료 유출 방지, 16강은 50쪽 사용자·개체 행동 분석을 다룬다. 다음 17강은 인쇄 51쪽(PDF 53쪽)부터 감사 정책과 심층 방어를 확인한다. 기존 Windows 로그 계획은 18강으로 이동했다. 검토는 .learning/reviews/blue-team-day03-batch08-20261202.md.


## 2026-12-03 셋째 날 17·18강

3권 인쇄 51~52쪽 감사 정책과 심층 방어를 17강, 53~58쪽 Windows 이벤트 생성과 조회를 18강으로 구성했다. 19강은 인쇄 59쪽부터 XML과 표시 메시지를 이어받는다. 검토는 .learning/reviews/blue-team-day03-batch09-20261203.md.


## 2026-12-03 셋째 날 19·20강

3권 인쇄 59~63쪽을 Windows 이벤트 XML·표시 메시지, 64~66쪽을 Windows 보안 채널과 수집 범위로 구성했다. Linux는 21강 d3-04로 이동했다. 다음 회차는 인쇄 67쪽 로드맵과 68쪽에 시작하는 Linux 로그를 이어 확인한다. 검토는 .learning/reviews/blue-team-day03-batch10-20261203.md.


## 2026-12-03 셋째 날 21·22강

3권 인쇄 67~73쪽은 21강 Syslog 형식과 전송, 74~78쪽은 22강 Linux 저널과 감사로 구성했다. 인쇄 79쪽 로드맵과 80쪽 Windows 인증 이벤트를 선행 확인했다. 미게시 중요 이벤트 해석은 23강 d3-05로 이어간다. 검토는 .learning/reviews/blue-team-day03-batch11-20261203.md.


## 2026-12-03 셋째 날 23·24강

3권 인쇄 79~82쪽은 Windows 로그온, 83~84쪽은 Linux SSH와 PAM 인증으로 구성했다. 인쇄 85쪽부터 다른 중요 이벤트를 이어서 확인한다. 검토는 .learning/reviews/blue-team-day03-batch12-20261203.md.

## 2026-12-03. 셋째 날 15~24강 보강 및 이후 강의의 깊이

회차를 잘게 나눠도 각 강의의 조사 과정을 충분히 풀어 쓴다. 사용자가 승인한 첫째·둘째 날의 상세 강의를 길이와 해설 깊이의 비교 기준으로 삼는다. 분량 측정에는 제목·목차·표·코드를 제외한 설명 문단을 별도로 집계한다. 이전 강의의 본문 중앙값은 약 8,100~8,200자, 평균은 약 8,300~9,400자였다. 수치는 편차를 발견하기 위한 기준이며 반복 문장으로 분량을 채우지 않는다.

- 독자가 처음에 따라갈 기초 사례를 먼저 설명하고, 같은 사례에서 시간 창·사용자·관측 지점·설정·버전 중 의미 있는 조건을 바꿔 판단과 결과를 검토한다.
- 여러 로그를 대조하는 사례에서는 각 원천의 관측 범위, 연결할 필드, 시간 기준, 일치와 불일치의 의미, 관측된 사실과 가설, 결론에 필요한 추가 증거를 차례로 적는다. 결과가 없을 때는 생성·전달·색인·조회 또는 패킷 방향과 암호화의 구간 중 어디를 확인했는지 밝힌다.
- 조건이 바뀌면 달라지는 결론, 자주 헷갈리는 경계, 관측 공백, 다음 원천 선택을 묻는 복습을 균형 있게 둔다. 첫째·둘째 날과 보강 강의의 복습 폭을 기준으로 삼고, 해설에는 판단 근거와 추가 확인 방법을 넣는다.
- 리뷰에 원문 항목, 적용 사례와 자료의 출처, 조건 변경과 스스로 판단할 질문, 실제 검증 범위를 대응한다. 검토에서 설명의 깊이가 기준에 못 미치면 동일한 주제를 반복하기보다 조건을 바꾼 분석과 후속 판단을 보강한다.
- 셋째 날 15~24강의 기존 절과 URL을 유지하면서 위 기준을 적용했다. 다음 신설 강의는 이미 지정된 인쇄 85쪽부터 25강으로 이어간다. 보강 검토 기록은 .learning/reviews/blue-team-day03-depth-revision-20261203.md에 있다.


## 2026-12-03 셋째 날 25·26강

3권 인쇄 85~86쪽의 Windows 프로세스 관측을 25강, 87~89쪽의 Linux 실행 감사와 보완 원천을 26강으로 작성했다. 보강한 기준에 따라 각 강의의 조건 변경·다중 로그 대조와 복습을 확장했다. 인쇄 90쪽의 방화벽 이후는 27강부터 이어간다. 검토는 .learning/reviews/blue-team-day03-batch13-20261203.md.


## 2026-12-03 셋째 날 27·28강

3권 인쇄 90쪽은 Windows 방화벽 텍스트·WFP 기록, 91쪽은 Linux Netfilter 인터페이스·길이·선택 필드로 세분화했다. 단말과 망·서버·리졸버 비교, 조건 변형, 가상 실습과 복습을 추가했다. 인쇄 92쪽부터 객체 접근을 이어간다. 검토는 .learning/reviews/blue-team-day03-batch14-20261203.md.


## 2026-12-04 셋째 날 29·30강

3권 인쇄 92쪽 Windows 객체 접근과 93쪽 서비스 등록을 읽었다. 감사 조건·삭제·값 변경, 서비스 등록·구성·기동을 각각 여러 원천과 대조한다. 인쇄 94쪽부터 예약 작업 등 주요 이벤트를 이어간다. 검토는 .learning/reviews/blue-team-day03-batch15-20261204.md.


## 2026-12-04 셋째 날 31·32강

3권 인쇄 94쪽 예약 작업과 95~96쪽 USB·PnP 장치 감사를 읽었다. 등록·변경·실행·업무와 장치 인식·볼륨·파일 접근을 각각 원천별로 대조한다. 인쇄 97쪽 계정 생성과 그룹 관리부터 이어간다. 범위 대응과 검증 기록은 .learning/reviews/blue-team-day03-batch16-20261204.md에 남긴다.


## 2026-12-04 셋째 날 33·34강

3권 인쇄 97쪽 계정·그룹 감사와 98쪽 Defender 탐지를 읽었다. 계정 생성과 권한 사용, 백신 탐지와 조치 및 단말 영향을 각각 다른 원천으로 확인한다. 다음 순서는 인쇄 99쪽 PowerShell 로그다. 범위와 검증은 .learning/reviews/blue-team-day03-batch17-20261204.md에 남긴다.


## 2026-12-04 셋째 날 35·36강

3권 인쇄 99쪽 PowerShell 로깅과 100~102쪽 Kerberos의 세 교환을 읽었다. 스크립트 조각과 실행·결과, TGT와 서비스 발급·서버 인증·업무 결과를 각각 나눠 대조한다. 인쇄 103쪽 Kerberos 감사 이벤트부터 이어간다. 검토는 .learning/reviews/blue-team-day03-batch18-20261204.md.


## 2026-12-04 셋째 날 37·38강

3권 인쇄 103~104쪽의 초도 Kerberos 감사, 105~108쪽의 서비스 티켓 감사와 대상 인증 대응을 읽었다. 관측 지점과 식별자, 버전, 업무 결과를 분리했다. 다음은 인쇄 109쪽의 Windows 로그 해석 실습이다. 검토는 .learning/reviews/blue-team-day03-batch19-20261204.md.


## 2026-12-04 셋째 날 39·40강

3권 인쇄 109~110쪽의 Windows 로그 해석 실습 연결, 111~115쪽 수집 경로와 전달 방법을 확인했다. 원본 실습 환경의 결과와 별개인 자체 사례를 사용한다. 다음은 인쇄 116쪽 형식과 파싱이며 검토 기록은 .learning/reviews/blue-team-day03-batch20-20261204.md에 있다.


## 2026-12-04 셋째 날 41·42강

3권 인쇄 116~120쪽의 로그 형식·파싱·색인, 121~123쪽의 보강과 시각 범위 및 정규화를 각각 다뤘다. 다음은 인쇄 124쪽의 저장·보존이다. 검토 기록은 .learning/reviews/blue-team-day03-batch21-20261204.md에 있다.


## 2026-12-04 셋째 날 43·44강

3권 인쇄 124~128쪽의 보존과 수명주기, 129~130쪽의 보강·시각화 실습 연결을 확인했다. 원본 별도 워크북과 구별한 자체 가상 실습을 사용한다. 다음은 인쇄 131쪽 파일 내용과 식별이며 검토 기록은 .learning/reviews/blue-team-day03-batch22-20261204.md에 남긴다.


## 2026-12-04 셋째 날 45·46강

3권 인쇄 131~146쪽의 파일 바이트·표식·인코딩·문자열, 147~168쪽의 의심 파일 취급과 증거 대조를 확인했다. 가상 바이트와 접수 장부만 사용했다. 다음은 인쇄 169쪽의 종합 복습이며 검토 기록은 .learning/reviews/blue-team-day03-batch23-20261204.md에 남긴다.


## 2026-12-04 셋째 날 47·48강

3권 인쇄 169~170쪽의 종합 정리와 171쪽 파일 식별 실습 안내를 확인했다. 파일·로그·단말을 잇는 가상 사건과 자체 바이트 표본으로 검산했다. 다음은 4권 인쇄 5쪽 경보 분류와 우선순위이며 검토 기록은 .learning/reviews/blue-team-day03-batch24-20261204.md에 남긴다.


## 2026-12-04 넷째 날 1·2강

4권 인쇄 5~13쪽의 경보 분류와 중요 자산·진행 단계, 14~22쪽의 표적성·희소성·같은 단계 비교를 나눠 집필했다. 차기 인식·기억은 인쇄 23쪽부터 넷째 날 3강으로 이어간다. 검토 기록은 .learning/reviews/blue-team-day04-batch01-20261204.md에 남긴다.


## 2026-12-04 넷째 날 3·4강

4권 인쇄 23~30쪽을 인식과 판단, 31~37쪽을 작업기억·장기기억·경험과 조사 기록으로 나눴다. 다음은 인쇄 38쪽의 보안 분석 모델이며 검토 기록은 .learning/reviews/blue-team-day04-batch02-20261204.md에 남긴다.


## 2026-12-04 넷째 날 5·6강

4권 인쇄 38~45쪽의 캡슐화·OODA·침입 단계와 캠페인 추론을 5강, 46~49쪽의 심층 방어와 프레임워크·사고 대응을 6강으로 집필했다. 남은 모델 단원은 인쇄 50쪽의 위협 인텔리전스부터 이어간다. 검토 기록은 .learning/reviews/blue-team-day04-batch03-20261204.md에 남긴다.


## 2026-12-04 넷째 날 7·8강

4권 인쇄 50~57쪽의 위협 인텔리전스·F3EAD·다이아몬드 모델과 58~69쪽의 위협 모델·관계·탐지 근거와 모델 정리를 집필했다. 다음은 인쇄 70~71쪽 경보 분류 실습이며 검토 기록은 .learning/reviews/blue-team-day04-batch04-20261204.md에 남긴다.


## 2026-12-07 넷째 날 9·10강

4권 인쇄 70~71쪽에서 경보 분류 실습을 9강에, 72~82쪽의 구조화 분석과 가설 생성을 10강에 연결했다. 다음은 인쇄 83쪽 경쟁 가설과 증거 평가다. 검토 기록은 .learning/reviews/blue-team-day04-batch05-20261207.md에 남긴다.

## 2026년 12월 7일 경쟁 가설·관계 분석 범위 분할

넷째 날 11강은 제4권 인쇄 83~89쪽의 경쟁 가설 분석, 12강(d4-05c)은 90~95쪽의 관계 분석·사건 시간표·조사 기록 양식으로 구성한다. 도구 안내는 제작사 원문으로 다시 확인한다. 조사 질문 d4-06은 13강으로 넘기며 인쇄 96쪽 전환과 97쪽 본문부터 이어 읽는다. 기존 공개 번호와 본문은 유지한다. 자체 실습은 가상 기호와 닫힌 시간 구간을 로컬에서 비교한다.

## 2026년 12월 7일 조사 질문·증거 원천 모듈 분할

넷째 날 13강 d4-06은 제4권 인쇄 96쪽 전환과 97~100쪽의 조사 질문·네 가지 경보·네트워크 자료 대응을 다룬다. 14강 d4-06b는 101~105쪽의 단말·대체 자료·공개 정보·추출과 해석을 다룬다. 106쪽부터 네트워크 계층별 관측은 새 15강 d4-06c로 이어간다. 공개된 기존 번호·URL·본문은 보존하며 준비 중 목차만 조정한다.

## 2026년 12월 7일 계층별 관측과 이메일 증거 범위

넷째 날 15강 d4-06c는 제4권 인쇄 106~110쪽의 주소·포트·TLS·애플리케이션 관측, 16강 d4-06d는 111~116쪽의 이메일 유형·링크·첨부 조사다. 117쪽부터 표적형 피싱·사용자 효과·업무 사기는 17강 d4-06e에서 이어간다. RFC 9846·9849와 9989, 파일 분석 도구와 Office·링크 도구 변화는 공식 문서로 확인한다. 이미 공개된 번호·URL·본문은 보존한다.

## 2026년 12월 7일 피싱 영향과 업무 이메일 사기

넷째 날 17강 d4-06e는 제4권 인쇄 117~119쪽의 표적형 여부·클릭·제출·인증 영향, 18강 d4-06f는 120~121쪽의 사서함·동의·로그인·지급과 네 가지 조사 질문 정리다. 인쇄 122쪽 전환 이후 운영 보안은 19강 d4-07에서 이어간다. 가상 기록은 단계와 업무 증거를 구별한다. 이미 공개된 번호·URL·본문은 유지한다. 다른 과정의 원격 갱신을 기준 main에 포함한다.

## 2026년 12월 8일 운영 보안과 공유 범위

넷째 날 19강 d4-07은 제4권 인쇄 122~126쪽의 전환·정보 노출과 방어 운영, 20강 d4-07b는 127~132쪽의 TLP·PAP·기존 검색과 새 제출을 다룬다. 공개 게시·외부 도구의 실수와 대응 범위는 133쪽부터 21강 d4-07c로 이어간다. 도구 활용은 방어 자료의 보호와 승인된 처리 경로를 중심으로 한다. 공개 번호와 기존 본문을 보존한다.

## 2026년 12월 8일 정보 보호와 구조화된 분석 실습

넷째 날 21강 d4-07c는 제4권 인쇄 133~139쪽의 서비스 정보 노출·분석 경계·보호 조치 확인, 22강 d4-08은 140~141쪽의 구조화 분석 실습 안내를 자체 가상 자료에 연결한다. 워크북·위키·VM에 접근하지 못한 범위를 검토 기록에 남긴다. 142쪽 전환과 143쪽부터는 23강 d4-09를 이어 간다.
