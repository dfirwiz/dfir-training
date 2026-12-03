## 1. 사건 하나를 한 채널에서 모두 찾을 수 있을까요?

가상 상황입니다. 단말 `desk-21.example.com`에서 업무 도구가 멈췄는데 Security에는 로그인 성공만 보입니다. 담당자는 앱이 정책으로 막혔는지, 새 방화벽 규칙 때문에 서버 연결에 실패했는지 궁금합니다. 그 질문을 Security에서만 검색하면 각 통제의 결과를 기록하는 다른 채널을 놓칠 수 있어요. 이번 강의에서는 어떤 증거가 어떤 위치에서 만들어지는지 고르고, 서로 다른 로그의 결론을 연결합니다.

쇼핑몰에서 입장 기록, 매장 결제 기록, 배송 기록은 각각 다른 시스템에 남습니다. 입장이 확인되어도 구매나 배송 여부는 차례로 확인해야 하죠. 단말에서도 로그인, 프로세스 생성, 실행 통제, 네트워크 연결의 정책은 관측 위치가 다릅니다. 각 로그의 질문을 정해 놓으면 ‘하나의 통제 결과’와 ‘업무의 실제 완료’를 구별할 수 있습니다.

## 2. 기본 채널과 추가 채널의 역할을 나눕니다

**채널**은 이벤트 기록이 모이는 논리적인 위치입니다. Application은 앱의 운영 상태와 오류, System은 서비스와 운영체제 구성 요소, Security는 감사 정책이 기록하는 인증·접근·정책 변경 등을 확인할 때 출발점이 됩니다. 앱 자체 로그나 보안 기능 전용 채널이 더 직접적인 증거를 갖고 있다면 그곳을 조사합니다.

채널이 목록에 있어도 활성 상태, 보존, 공급자 등록, 기능 정책의 실행이 맞아야 조사에 필요한 이벤트가 남습니다. 중앙 수집에 들어오는지는 구독·에이전트 필터와 채널을 읽는 권한을 추가로 봅니다. Sysmon처럼 추가 기능은 설치 또는 활성화 및 필터가 관측 범위를 정합니다. 아래 도식처럼 ‘생성→보존→수집→해석’마다 확인한 사실을 나누세요.

![그림 1 · 조사 질문에서 이벤트 생성과 중앙 검색까지의 확인 순서를 아래 방향으로 읽습니다. 각 상자는 기록이 빠질 수 있는 구간입니다.](../../assets/network-security/day03-20-path.svg)

## 3. PowerShell 활동은 버전에 맞는 경로에서 찾습니다

PowerShell의 **스크립트 블록**은 엔진이 처리하는 코드의 한 단위입니다. Script Block Logging을 사용하면 스크립트 블록의 기록을 확인할 수 있습니다. Windows PowerShell 5.1에서는 `Microsoft-Windows-PowerShell/Operational`, PowerShell 7.6의 Windows 문서에서는 `PowerShellCore/Operational`을 설명합니다. 이벤트 4104를 찾을 때는 실제 엔진 버전과 공급자, 채널, 기록 정책을 맞춥니다. 2026-12-03 확인한 [Windows PowerShell 5.1 로그 문서](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_logging?view=powershell-5.1)와 [PowerShell 7.6 Windows 로그 문서](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_logging_windows?view=powershell-7.6)를 함께 보세요.

한 이벤트에 기록된 문자열을 보면 어떤 코드가 처리됐는지 단서를 얻을 수 있습니다. 명령이 기록됐다는 사실과 해당 명령이 끝까지 성공했다는 사실은 별도로 확인합니다. 길거나 여러 조각으로 들어온 기록은 동일 블록인지 식별하고 순번과 전체 건수를 대조합니다. 기록에는 비밀이나 개인정보가 섞일 수 있으므로 중앙 조회 권한과 보존을 검토합니다. 누락을 판단하기 전에 두 엔진 중 어느 쪽이 사용됐고 당시 로깅이 어떻게 적용됐는지 확인하세요.

## 4. Defender의 통제 기록을 기능별로 찾습니다

**ASR**은 Attack Surface Reduction의 약자입니다. Microsoft Defender의 ASR 규칙은 특정 위험 행동을 평가하며, 파일 변경을 보호하는 Controlled Folder Access와 연결을 평가하는 Network Protection도 각각의 기록을 남깁니다. Microsoft 문서를 2026-12-03 확인한 결과 이 세 기능의 아래 예시 이벤트들은 **Windows Defender의 Operational** 로그에서 검토합니다. 감사 모드는 평가의 흔적이고 차단 모드는 적용한 정책 조치의 흔적입니다. 공격 성공이나 다른 경로 차단 여부를 판단할 때는 별도의 증거를 봅니다. [Microsoft Defender의 기능별 이벤트](https://learn.microsoft.com/en-us/defender-endpoint/attack-surface-reduction-windows-events)

| 기능 또는 도구 | 확인할 채널 | 감사·차단 예시 |
| --- | --- | --- |
| ASR 규칙 | Windows Defender/Operational | 1122 감사, 1121 차단 |
| Controlled Folder Access | Windows Defender/Operational | 1124 감사, 1123 차단 |
| Network Protection | Windows Defender/Operational | 1125 감사, 1126 차단 |
| Exploit Protection의 일부 완화책 | Security-Mitigations의 Kernel Mode·User Mode | 완화책별로 다름. 예를 들어 자식 프로세스 정책 3 감사, 4 차단 |

**Exploit Protection**은 프로세스와 시스템에 취약점 악용 완화책을 적용하는 기능입니다. 완화책마다 기록 위치가 다릅니다. 위 두 Security-Mitigations 채널 외에도 공식 문서의 예처럼 CFG 차단은 WER-Diagnostics, 신뢰할 수 없는 글꼴 관련 기록은 Win32k에서 확인할 수 있습니다. 예전 환경의 EMET 통제 기록은 해당 설치와 Application 채널 등 당시 설정을 기준으로 찾아야 합니다. Microsoft는 EMET 지원이 2018-07-31 종료됐다고 안내합니다. 현재 환경에서는 기능과 지원 버전에 맞는 Exploit Protection 문서를 확인합니다. [Microsoft의 Exploit Protection과 EMET 설명](https://learn.microsoft.com/en-us/defender-endpoint/exploit-protection)

## 5. 실행 통제의 감사와 차단을 구별합니다

**App Control for Business**는 이전에 Windows Defender Application Control이라는 이름으로도 문서화된 실행 통제입니다. CodeIntegrity의 Operational 채널에는 정책의 활성화와 실행 파일·DLL·드라이버 관련 기록이 포함됩니다. 이벤트 3076은 강제 적용이라면 막혔을 기록이고, 3077은 강제 적용에서 막힌 기록입니다. 서명 정보 등 주변 이벤트를 볼 때에는 같은 호스트와 시각 범위, 문서화된 상관 키를 대조합니다. [App Control 이벤트 ID 참조](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/operations/event-id-explanations)

**AppLocker**는 실행 파일과 DLL, 설치 패키지와 스크립트, 패키지 앱 등 분류별 이벤트 채널을 사용합니다. `AppLocker/EXE and DLL`에서 8003은 감사 모드에서 허용됐으나 강제 적용이라면 막혔을 경우, 8004는 막힌 경우입니다. App Control의 일부 MSI와 스크립트 관련 이벤트도 AppLocker의 MSI and Script 채널에서 볼 수 있습니다. 2026-12-03 공식 참조를 확인했으며 실제 제품 지원은 Windows 버전과 정책을 대조하세요. [AppLocker의 이벤트 뷰어 채널](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/applocker/using-event-viewer-with-applocker)

업무 요청에서 3076 하나만 있었다면 관측 사실은 코드 무결성의 감사 이벤트가 있었다는 것입니다. 별개의 3077이나 앱 자체의 오류를 얻으려면 대상 파일, 식별자, 사건 시각과 실제 결과를 맞춰야 합니다. 같은 호스트에서 이벤트가 두 개 연속으로 남았다고 해서 자동으로 같은 요청은 아닙니다.

![그림 2 · 정책 평가를 확인한 뒤 감사, 차단, 실제 후속 처리에 필요한 증거를 구별합니다. 각 번호는 공급자와 채널의 범위 안에서 읽습니다.](../../assets/network-security/day03-20-policy.svg)

## 6. 백신 경보와 조치 결과를 연결합니다

Microsoft Defender Antivirus의 Operational에서 1116은 탐지, 이후 1117은 수행한 조치의 단서가 될 수 있습니다. 실제 조치 이름이 ‘Allow’일 때도 있으므로 1117만 보고 항상 격리됐다고 적으면 안 됩니다. 1118과 같은 오류 이벤트, 조치 결과와 파일·프로세스 상태를 대조합니다. 이전 Windows Defender ATP라는 이름을 발견하면 현행에는 Microsoft Defender for Endpoint 문서와 조직의 제품·배포 범위를 확인합니다. 2026-12-03 확인한 [Defender Antivirus 이벤트 및 오류 코드](https://learn.microsoft.com/en-us/defender-endpoint/troubleshoot-microsoft-defender-antivirus)를 참고하세요.

로그에 표시된 위협 이름은 탐지 엔진의 분류입니다. 시료 분석과 단말의 실행 흔적을 비교해 악성 실행이나 영향을 받았는지 따로 판단하세요. 격리 여부를 확인할 때는 탐지뿐 아니라 조치 상태, 경로와 대상 식별, 후속 활동을 함께 찾습니다.

## 7. 방화벽 규칙 변경과 연결 흔적을 구별합니다

Windows Firewall with Advanced Security의 Firewall 로그는 방화벽 구성 변경을 조사할 때 유용합니다. Security에서도 **Audit MPSSVC Rule-Level Policy Change** 감사 하위 범주가 제대로 적용된 환경에서 4946(규칙 추가), 4947(수정), 4948(삭제) 같은 기록을 볼 수 있습니다. 규칙이 생긴 사실로 트래픽이 허용되거나 서버 요청이 성공했다고 단정하지 않습니다. 정책의 방향·프로필·대상과 실제 연결 기록을 대조합니다. [Windows 방화벽 정책 변경 감사](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/advanced-audit-policy-configuration)

Sysmon의 Operational에서 이벤트 1은 프로세스 생성, 3은 네트워크 연결을 파악하는 단서입니다. 2026-12-03 확인한 문서는 이벤트 3이 기본적으로 비활성이라고 설명합니다. 현장에서는 구성, 시간, PID 재사용의 영향을 검토하고 ProcessGuid처럼 해당 도구가 제공한 연결 키를 활용합니다. [Sysmon 이벤트 참조](https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/sysmon-events)

## 8. 어떤 채널이 실제로 들어오는지 확인합니다

가상 업무 도구가 정오에 실패했다고 합시다. 단말에서 아래 조회로 채널의 이름과 활성화 상태를 확인할 수 있습니다. 이 명령은 읽기 예시입니다. 실제 대상 로그를 조회하거나 설정을 변경한 결과는 포함하지 않습니다.

```powershell
Get-WinEvent -ListLog 'Microsoft-Windows-CodeIntegrity/Operational' |
    Select-Object LogName, IsEnabled, RecordCount, LogMode
```

`-ListLog`는 채널의 설정 정보를 조회합니다. `IsEnabled`는 조회 시점의 상태이며 그 값만으로 사건 시점의 상태를 보장할 수 없습니다. `RecordCount`는 그 로그에서 조회 가능한 기록 수의 단서로 쓰고, 사건 기간의 이벤트 건수를 구하려면 별도 필터로 계산합니다. `LogMode`는 보존 동작을 확인하는 데 도움이 됩니다. 공식 구문은 2026-12-03 확인한 [PowerShell 7.6 Get-WinEvent](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.diagnostics/get-winevent?view=powershell-7.6)를 따릅니다.

수집 점검표에는 해당 호스트의 감사 정책, Sysmon 같은 추가 기록 생성을 켰는지, 앱이나 스크립트가 별도 파일에 쓰는지, 중앙에 어떤 채널을 보내는지를 기록합니다. 그다음 같은 레코드 ID의 중앙 XML·메시지 여부와 필드 대응을 확인합니다. 노이즈를 줄일 범위를 정할 때는 채널 전체를 제외하기 전 필요한 이벤트와 실제 조사 공백을 비교하세요.

![그림 3 · 단말·서버·망의 서로 다른 관측을 조사에서 대조합니다. 아래 방향은 판단을 위한 확인 순서이며 캡처 경로 자체를 뜻하지 않습니다.](../../assets/network-security/day03-20-correlation.svg)

## 9. 조건을 바꾸어 가상 사건을 읽습니다

가상 오류 시간에 CodeIntegrity 3076만 있다면 ‘감사 정책에 걸렸다’고 보고하고, 앱이 실제로 실패한 원인을 확인합니다. OS가 보고한 3077과 파일·시각이 맞으면 그 파일의 정책 차단이 실패 가설을 더 강하게 지지합니다. 여기에 4946이 보이면 방화벽 규칙도 추가됐다는 다른 관측입니다. 규칙 이름이나 같은 시각만으로 두 사람이 같은 목적을 가졌다고 판단하지 않습니다.

가상 클라이언트 `192.0.2.21`의 통신을 방화벽과 `198.51.100.40` 서버 기록에서 대조하세요. DNS 리졸버 기록은 이름 조회의 단서입니다. 패킷이 양방향으로 수집됐는지, 암호화와 재조립, 도구의 표시 필터가 어떤 범위를 가렸는지 확인해야 합니다. 단말의 0건과 서버의 0건이 같은 범위에서 나온 결과인지도 표시합니다.

## 10. 채널과 이벤트 번호를 함께 비교하는 자체 실습

[분류 코드](../../assets/network-security/day03-lab20/classify_channels.py)와 [가상 기록 JSON](../../assets/network-security/day03-lab20/cases.json)을 같은 폴더에 두고 다음을 실행합니다. 이번 실행 검증은 이 자체 자료만 대상으로 합니다.

```text
python classify_channels.py cases.json
```

`channel`과 `event_id`의 조합으로 모형이 보고할 상태를 찾습니다. 샘플 C1·C2는 같은 채널에서 ID가 3076과 3077이므로 `audit`와 `block`으로 나뉩니다. C3는 Application의 3077이라서 `unmapped`입니다. C4·C5는 네트워크 보호의 감사·차단이고, C6은 Security 정책 변경입니다. `unmapped`는 이 예제의 사전에 등록되지 않았다는 뜻입니다. 실제 이벤트는 공급자, 버전, 채널의 스키마를 함께 확인하세요.

## 11. 복습과 해설

### 질문 1. Windows PowerShell 5.1과 PowerShell 7.6에서 4104를 같은 채널에서 찾나요?

**해설:** 두 엔진의 문서가 가리키는 채널 이름이 다릅니다. 호스트의 실제 엔진과 정책·보존·수집 조건을 확인합니다.

### 질문 2. ASR 경보가 나왔으니 Security-Mitigations에서 검색하면 되나요?

**해설:** ASR 규칙의 이번 예시는 Defender Operational입니다. Security-Mitigations는 Exploit Protection의 여러 완화책을 조사할 때 확인합니다.

### 질문 3. C1의 감사 기록으로 실행 차단을 보고할 수 있나요?

**해설:** 가상 3076은 차단 예정에 해당하는 감사입니다. 같은 대상의 강제 적용 결과, 이후 프로세스와 앱 기록을 찾습니다.

### 질문 4. 1117이 나왔다는 것만으로 격리까지 확인되나요?

**해설:** 조치 유형과 결과를 확인하세요. ‘Allow’처럼 차단이나 격리와 다른 처리가 기록될 수 있습니다.

### 질문 5. 4946은 연결이 통과했다는 뜻인가요?

**해설:** 방화벽 정책 규칙이 추가됐다는 감사입니다. 실제 연결 시점의 방향·프로필·대상과 방화벽·서버 결과를 대조합니다.

### 질문 6. 목록에 Sysmon 채널이 있는데 3번이 없으면 무엇을 확인할까요?

**해설:** 이벤트 3 활성화와 필터, 기간, 채널 보존, 전달을 확인합니다. 방화벽·프로세스·목적지 기록에서 필요한 범위를 보강하세요.
