"""Figures for Windows and Linux host firewall log analysis."""
from blue_team_day01_diagrams import drawing


def build_firewall_logs(assets):
    diagrams = {'day03-27-wfp-scope': ['WFP 기록의 관측 단위',
                            [['5154 · 수신 대기 허용', '서비스가 포트에서 대기 가능'],
                             ['5156 · 연결 허용', '5157 · 연결 차단'],
                             ['5152 · 패킷 차단', '패킷은 흐름에서 복수 가능'],
                             ['서버 앱의 응답 확인', '앱 권한과 업무 상태']],
                            ['↓ 연결 기록을 구별', '↓ 패킷 단위도 확인', '↓ 별도 앱 결과 대조'],
                            '단위: Windows 이벤트 번호\n화살표는 비교 순서'],
     'day03-27-windows-timeline': ['두 발신 포트의 시간표',
                                   [['09:10:05 · 5156', 'TCP 53020 → 443 허용'],
                                    ['09:10:06 · 망 경계', '같은 포트의 왕복 후보'],
                                    ['09:10:09 · 서버 앱', '거래 M27 권한 거절'],
                                    ['09:10:13 · 5157', 'TCP 53021 → 443 차단']],
                                   ['↓ 발신의 상대 관측', '↓ 거래 키로 대상 대조', '↓ 다음 연결로 구분'],
                                   '단위: UTC 시각과 TCP 포트\n망 허용과 앱 결과는 별도'],
     'day03-27-windows-vantages': ['단말에서 서버까지',
                                   [['단말에서 앱과 연결 확인', '4688·WFP·앱·PID'],
                                    ['단말 방화벽의 판단', '프로필·방향·주소'],
                                    ['망 경계에서 흐름 확인', '변환·중계 전후의 기록'],
                                    ['서버가 보고한 업무 결과', '연결·인증·앱의 처리']],
                                   ['↓ 호스트 판단 확인', '↓ 위치별 흐름 비교', '↓ 실제 요청 결과 확인'],
                                   '단위: 가상 연결 한 건\n화살표는 조사 순서'],
     'day03-28-dns-check': ['발신에서 응답까지 대조',
                            [['09:20:00.000 · 단말', '53028 → 53 UDP 발신'],
                             ['09:20:00.010 · 망 경계', '변환 뒤 흐름 후보'],
                             ['09:20:00.030 · 리졸버', '질의 수신과 응답 생성'],
                             ['09:20:00.050 · 단말', '53 → 53028 UDP 수신']],
                            ['↓ 경로와 주소 확인', '↓ 거래·이름을 확인', '↓ 응답 후보 연결'],
                            '단위: UTC, 밀리초와 포트\n발신·수신의 차이는 50ms'],
     'day03-28-interface-scope': ['인터페이스와 관측 방향',
                                  [['로컬 발신의 예', 'IN= 비어 있음 · OUT=eth0'],
                                   ['로컬 수신의 예', 'IN=eth0 · OUT= 비어 있음'],
                                   ['전달의 예', 'IN=eth1 · OUT=eth0'],
                                   ['실제 처리 경로를 확인', '체인·호스트 역할·주소 변환']],
                                  ['↓ 입력이 있는 경우', '↓ 양쪽 값이 있는 경우', '↓ 경로에서 근거 확인'],
                                  '범례: IN은 입력, OUT은 출력\n화살표는 사례 비교 순서'],
     'day03-28-packet-length': ['두 LEN과 UDP 데이터',
                                [['IPv4 전체 길이', '84바이트 · 앞 LEN'],
                                 ['IPv4 헤더의 길이', '20바이트 · 옵션 없음'],
                                 ['UDP 전체 길이', '64바이트 · 뒤 LEN'],
                                 ['UDP에 실린 데이터', '64 − 8 = 56바이트']],
                                ['↓ IHL 확인', '↓ 84 − 20', '↓ UDP 헤더 제외'],
                                '단위: 바이트 · 조각 없는 예\nIPv4와 UDP 길이를 따로 읽음']}

    palette = {
        "#0e1927": "#251e34",
        "#152d3a": "#36294a",
        "#426c7c": "#9277b2",
        "#78e3c5": "#dff673",
        "#deeee9": "#f9f4ff",
        "#a8c9d5": "#e3d7f1",
    }
    for key, (title, nodes, labels, legend) in diagrams.items():
        boxes = [(40, 60 + index * 125, 320, 68, lines) for index, lines in enumerate(nodes)]
        arrows = [
            (f"70,{128 + index * 125} 70,{185 + index * 125}", label, 245, 160 + index * 125)
            for index, label in enumerate(labels)
        ]
        svg = drawing(title, boxes, arrows, legend, 565)
        for before, after in palette.items():
            svg = svg.replace(before, after)
        (assets / f"{key}.svg").write_text(svg, encoding="utf-8")
