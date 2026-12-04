# 셋째 날 16강 상세 본문 보강 · 2026-12-04

비교 기준은 첫째 날 승인된 1강과 첫째·둘째 날 상세 개정본이다. 기존 16강 본문을 보존하고 새 절에서 원리, 수치의 기준점, 실제 표본 판독, 조건을 바꾼 반례, 관측·가설·다음 증거와 바로 읽는 해설을 연결했다. 기존 텍스트, 예제, 실습 링크와 앵커를 모두 유지했다. 교재 인쇄 4~167쪽과 앞서 대조한 워크북 8개(155쪽)의 범위는 이전 최종 교재·워크북 검토 기록을 따른다. 이번에는 교재의 각 구간과 기존 본문을 다시 맞추고 아래 심화 목표와 검증 근거를 기록했다.

| 인쇄 범위 · 강의 | 보강 본문 및 학습 목표 | 검증·제한 |
| --- | --- | --- |
| 4~13 · 1강 | `#echo-pair-evidence`, `#first-rule-baseline`, `#packet-build-workbench` · 작성 객체와 파일 바이트, 계층별 기준, 양성·대조, ICMP 버전별 짝 | TShark에서 합성 Echo 6프레임 재판독 및 위치 42/46 계산. Snort 엔진 미실행 |
| 14~25 · 2강 | `#checksum-by-hand`~`#checksum-field-changes` · 1의 보수와 홀수 길이, 일반 소켓과 원시 소켓, RST·윈도, 의사 헤더 | Seq 7/8에 대해 0x245c/0x245b 계산, 3·4번 상태 확인, 파일만 분석 |
| 26~35 · 3강 | `#object-proof`, `#smtp-mime-edges`, `#object-completeness` · 객체 추출, MIME, 부분 응답, 손실과 타입 | TShark PNG 추출 68바이트와 해시 확인, Base64 24자→17바이트 실제 해제 |
| 36~50 · 4강 | `#timeline-two-clocks`, `#timeline-exercise`, `#timeline-pivot-workbench` · 타임라인·시각 오차·응용 로그의 연결 | HTTP·SMTP의 원본 프레임과 상대 시각 확인. 서버 기록은 가상 |
| 51~65 · 5강 | `#sensor-checkpoints`, `#sensor-run-comparison` · 입력·설정·해석·출력의 단계 및 실행 장부 | UDP 9개 중 TShark 후보 7개 확인. Snort의 정책·경보 실행은 미수행 |
| 66~77 · 6강 | `#rule-change-ledger`, `#rule-condition-worksheet` · 개정 1/2 비교, 포트/방향/콘텐츠 독립 대조, 필드 범위 | 바이트 기반 예상 후보 8→7개와 11바이트 콘텐츠 검산. Snort 미실행 |
| 78~88 · 7강 | `#content-window-worked`, `#content-window-troubleshooting` · 절대·상대 창, 이진 표식, 경계 반례 | 합성 PCAP 바이트와 독립 코드로 예상 7/5/3/2 검산. 엔진 처리량 미측정 |
| 89~97 · 8강 | `#stream-evidence-matrix`, `#stream-gap-vs-ack` · Seq·ACK, 재전송, 누락, 검사 영역과 경보 수 | 35·36·38번과 고유 19바이트 확인. 센서·IDS 결과 재현 없음 |
| 98~103 · 9강 | `#http-field-matrix`, `#http-request-response-workbench` · 메서드/경로/질의/헤더/본문, 상태와 업무 해석 | POST 두 개의 경로, 4/6바이트 및 201/200을 TShark에서 확인 |
| 104~114 · 10강 | `#multiplexed-http2`~`#http2-header-byte-lab` · 프레임, 다중화, 스트림·오프셋, 헤더 상태·암호화 | 합성 장부의 길이와 시각 검산. HTTP/2·3 실캡처 디코딩 미수행 |
| 115~123 · 11강 | `#dns-pairing-keys`, `#dns-boundaries`, `#dns-wire-workbench` · 같은 ID의 두 단말, 이름 압축, 응답 채택과 접속 | TShark에서 1→4 / 2→3 쌍 확인. 캐시 결과는 가상 |
| 124~136 · 12강 | `#dns-byte-audit`~`#dns-edns-transport-audit` · 플래그·EDNS와 길이, TCP 재질의, ICMP 인용부 | 합성 6프레임에서 TShark·tcpdump 응답 후보 2개 일치. TCP 재질의·ICMP 사례는 가상 |
| 137~141 · 13강 | `#triage-compare-judgments`, `#alert-evidence-handoff` · 건수 단위, 자산·업무 영향, 규칙 개정과 증거 인수인계 | jq 집계 4줄/3이벤트/2센서 흐름 재실행. 운영 센서·프록시 로그 미검증 |
| 142~148 · 14강 | `#protocol-evidence-negative`, `#protocol-identification-layers` · 원본·추출본·표시 비교, TLS 전환 | 14프레임에서 TCP 8088 12개 재확인. 외부 서비스 시험 없음 |
| 149~161 · 15강 | `#smb-evidence-levels`, `#smb-session-visibility` · 파일 핸들·오프셋·결과, 서명·암호화에 따른 가시성 | TShark에서 SMB READ 0/8 오프셋 및 파일명·핸들 확인. 앞 개정의 12바이트 추출 검증과 별도 기록 |
| 162~167 · 16강 | `#rpc-correlation-practice`, `#rpc-evidence-two-cases` · EPM·바인드·호출·업무 결과의 범위, 관측 지점 상관 | 가상 장부 6/9/11ms를 검산. 별도 RPC PCAP·채점 미검증 |

새 규칙의 결과는 정상 합성 파일의 비교 조건을 독립 코드로 확인했다. 실제 Snort 실행, 원본 교육 환경의 PCAP 및 채점 결과는 검증하지 않았다. 정적 검사에서 16강 원문의 정확한 보존, 기존 ID, 구조, 내부 앵커와 연결, 18개 HTML의 링크·자산 참조 2,044개를 확인했다.

## 공개 확인과 잔여 검증

[본문 커밋의 GitHub Pages 배포](https://github.com/dfirwiz/dfir-training/actions/runs/47339907734) 성공을 확인했다. 공개 홈과 1~16강의 HTML이 생성 파일과 모두 바이트 단위로 일치했다. 데스크톱에서 홈의 셋째 날 16강 목차를 열고 1·2·10·12·16강의 새 절과 연결을 확인했다. 10강 도식과 표를 직접 읽었다. 좁은 화면, 원본 실습 캡처 및 채점 환경 검증이 남아 있다. 이번 확인은 공개 본문과 배포에 해당한다.
