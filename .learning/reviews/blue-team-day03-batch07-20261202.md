# 셋째 날 13·14강 검토 · 2026-12-02 재개

11월7일 중단된 batch07 원고 두 편을 이어서 검증한다. 이전 실습·그림 생성 호출은 워크스페이스 크레딧 부족으로 자동 승인 검토가 실행되지 않아 아무것도 생성하지 못했다. 이번 기본 exec/node 경로는 registered runtime ownership missing으로 실패했지만 승인 검토를 거친 require_escalated 실행이 정상 동작했다. 승인 우회 없이 승인된 실행 경로로 진행했다. 새 원고 재작성·완료 강의 반복은 하지 않았다. Python 현재3.12.16/새 번들26.1201.11735를 실제 확인했다.

## 범위와 자료 역할

본교재3권 인쇄46~48/PDF48~50을 오늘 다시 열어 세 쪽 전체 텍스트와 원고를 대조했다. 인쇄46·48/PDF48·50을 Poppler로 비공개 렌더해 실제 이미지 확인; Symbol/ArialUnicode경고는 텍스트와 교차확인했다. private tmp/day3-paw-edr-source/reread-20261202.txt와source-48/50.png. 인쇄49~52는11월7일 실제 읽은 선행범위이며 이번 완료가 아니다. 원본PDF/화면/추출전문은 게시하지 않는다.

CURRENT-COURSE-WORK/SOURCE-MATERIALS/최신원격main984ba6c/편집지침/진행JSON/course.json/직전batch06검토를 확인했다. 로컬active_batch가13/14원고작성중이고 원격은12강까지완료라는 차이를 확인했다. 지정교재5권·기존 관련2022워크북 위치/대화 기록에 별도원본워크북/wiki/VM/이번 실제관리토큰-백업-EDR사건로그-PCAP이 확보되지 않은 한계를 유지한다. 장치 전체에 없다는 단정은 하지 않는다. 공개실습은 독립적으로 작성한 가상 JSON이며 원래워크북 실행 결과가 아니다.

| 인쇄/PDF | 학습항목 | 새 본문 대응 |
| --- | --- | --- |
|46/48|별도관리계정·단말/VM·출발장비·점프서버·관리자격증명|13강1~6·11~12·14,신뢰경로그림1·조사그림3·R1~R5가상조건. VM호스트의존성·MFA뒤세션·모든피싱방지라는과장교정|
|47/49|파일/레지스트리접근·시스템무결성·특권·드라이버/디버깅/백업/복원·VM스냅샷|13강7~10·13~14,권한/특권표와그림2·B1~B5읽기주장. 보유/활성/해당호출/실제결과구별·스냅샷메모리조건|
|48/50|EDR수집·프로세스/서비스/DLL/파일/레지스트리/연결·타임라인·상관·대응·XDR|14강1~15와그림1~3·E1~E6·I1~I4. 모든이벤트기록/새시장범주/항상안전한대역외통로/즉시대응이라는과장교정·현재플랫폼계획조건|

13강46~47/14강48만완료대상. 다음15d3-02i는49/PDF51부터DLP49·UEBA50·감사51·종합52를실제재독하고충분한회차로분할한다. 현재Windows로그16예정/셋째날총25계획이며미게시범위만필요시더분할한다. 기존62게시ID/URL/번호/날짜/본문·다른과정·축약레드팀홈보존.

## 현재 공식 근거 대조 · 확인일2026-12-02

본문의 Microsoft PAW출발장비/clean source/현재Phase2구현,Windows보안모델·파일시스템특권·DebugPrivilege,EDR개요·장비대응·센서건강·DeviceProcessEvents·타임라인·live response·Action center 링크를 오늘 다시 열었다. 구체페이지의전체세부항목을무제한검증했다는뜻은아니며본문과관련된조건만대조했다.

PAW는단순별도PC보유아님/호스트가제어하는관리VM도호스트신뢰검토/점프서버가출발장비위험제거안함/전용환경이모든피싱탈취를불가능하게한다는과거보장교정. 인증토큰과Windows접근토큰을구별. 권한과특권/보유와활성/백업호출범위를구별하고관리자면항상쓰기·기본권한이면절대쓰기불가라는양쪽일반화피함. 모형숫자0~2는자체등급이며공식보안점수아님.

EDR은모든작업감사로그가아님/중복이벤트throttle·수집/플랫폼/계획/권한범위/고유프로세스필드와PID재사용/발생-수집시각구별. 개요6개월과타임라인90일등페이지별보존범위차이를모든데이터일수로고정하지않고테넌트·워크스페이스실제설정을확인하도록설명. 최신대응문서는Business파일중지격리제한과계획차이를구별하므로모든EDR플랜동일기능주장없음. 요청/대기/보고성공/독립효과검증과오프라인·VPN·플랫폼제약대조. 원격관리채널은항상안전한독립물리망아님. Actioncenter의2026-09-01Endpoint AIR독립수동조사변경과Office365범위차이를관련문단에추가했다. 라이브대응명령·실제콘솔·API는실행하지않았다. 공식자료의확인날짜와링크는본문각문단에있다.

## 자체 실습의 실제 실행

check_day03_batch07_examples.py를현재Python3.12.16으로30프로세스실행했다.6입력파일SHA256전후불변/외부행동0. 실제토큰ACL조회·특권변경·백업·VM·EDR설치조회·격리·삭제·복구·인증·패킷수집·워크북VM없음.

R1~5는T,F,F,null,F;B백업T,F,F,F,null/일반읽기또는백업T,F,T,null,null. 활성조건·일반읽기조건변경/unknownANDfalse/호스트수준변경/자체기준경계0/빈입력/잘못된수준bool음수/flagint/빈의존목록/중복ID/계약오류검증. 입력완전성·실제장비검사·실제WindowsAccessCheck나권한상승·자료읽기결과아님.

EDR7행6고유ID/1동일중복/E1,E6,E2,E5,E3,E4발생순서/E2지연480초/연결후보E1-E6,E1-E2,E3-E4/미확인E5. I1success/I2pending/I3failed/orphanS7/효과전부false. 다른host·키추가·선행시각·PID불일치·UTC+11동등·상태다른host·요청보다이른상태·조치동일중복·빈입력·ID내용충돌·시간대없음·가상계약상음수지연·PIDbool·중복인스턴스키·미지원상태·모호한요청을검증. 실제원인/프로세스키진실/악성/격리효과를증명하지않는다. 발생/수집시각은자체정의이며제품Timestamp를임의동일시하지않는다.

## 정적·시각 검증 범위

새SVG6개400x565/좌측화살표x70/라벨별도/제목방향단위범례본문설명. PillowMalgun글자경계위반없음/contactsheet실제확인. 현재CUA도구네임스페이스사용불가이므로브라우저를다른자동화로우회하지않는다. 실제데스크톱·390px모바일·공개브라우저시각검증은이번미실행이다. 기존CSS그림width100%/표·코드내부overflow와폰트경계만정적검증하며실제반응형전수나접근성검증과구별한다. 예전batch브라우저성공을이번검증으로재사용하지않는다.

사이트빌드성공. HTML구조/링크/앵커/복습해설/다운로드/번호/기존본문/홈페이지보존최종검사는최신원격통합후기록한다. 원격은중단이후443경로변경/관련경로는index.html뿐이며전체다른과정변경을보존해야한다. 원격최신부모/expected_sha/forcefalse/native-connectortree일치/배포성공·공개내용일치후에만완료진도갱신. 현재완료1~12유지.


## 게시 직전 검사 통과

최신main984ba6c(443경로변경)위로백업원고를rebase했고유일한index충돌은최신원격전체본문에우리NETWORK블록만결합해해결했다. 다른과정전부보존.재빌드·30실습다시실행·6입력SHA256불변/66HTML구조ID링크앵커다운로드번호코드/기존62본문날짜IDURL/홈페이지NETWORK밖일치검사통과.새31절129문단3표6SVG32즉시복습.현재CUA불가로실제desktop-mobile-public브라우저시각검증미수행/정적CSS·SVG검사만.기본git diffcheck의기존indexCRLF끝CR표시는cr-at-eol을허용하되나머지공백검사유지하여통과.원격게시는Gitblob원바이트문자열로수집해트리동일성검증예정.


## 게시·배포·공개 검증 완료

Contentc71abb887eb8d0c907d95e929aaf2ab7eb285c23;Actions46873538341completed/success.공개80리소스HTTP200내용일치(66HTML/CSS/course.json/6SVG/6다운로드).87소유경로/native-connectortree b715e2b38922e2239049e6619dba3db89dcb5764일치/Gitblob원바이트사용.원격984ba6c부모/expected_sha/forcefalse/다른443변경경로통합보존.공개검증후에만완료1~14/다음15d3-02i49/PDF51/active없음반영.31절129문단3표6SVG32복습/30자체실행6입력불변.시각한계:CUA namespace unavailable this execution. No alternate browser-control path or settings bypass. No current desktop-mobile-public browser visual QA. All6original400x565SVG static Malgunfontbounds[] and contact sheet actually viewed;CSSfigurewidth100%-table/codeinternaloverflowverified statically only. Prior browser screenshots not reused as current proof;not allbreakpoints/accessibility/productexecution.

이번완료46~48만/49~52는이전선행읽기이며다음재독·분할필요.전체과정미완료/다른자동화변경없음/클라우드전환미완료.
