"""Figures for Windows and Linux process event analysis."""
from blue_team_day01_diagrams import drawing


def build_process_events(assets):
    diagrams = {'day03-25-pid-reuse': ['PID 1440의 두 수명',
                            [['09:10 · 프로세스 생성', '같은 번호 · 가상 키 G1'],
                             ['09:11 · 첫 프로세스 종료', '첫 실행의 관측 구간 끝'],
                             ['09:18 · 새 프로세스 생성', '같은 번호 · 가상 키 G2'],
                             ['09:18:03 · 연결 조사', '대응 후보는 새 프로세스']],
                            ['↓ 기존 수명 끝', '↓ 운영체제가 번호 재사용', '↓ 현재 프로세스 키 비교'],
                            '단위: UTC 시각과 PID 번호\nG1과 G2는 서로 다른 가상 실행 키'],
     'day03-25-request-check': ['업무 성공 여부를 대조',
                                [['단말 4688과 Sysmon 1', '호스트·PID·시간·이미지'],
                                 ['Sysmon 네트워크 관측', '같은 ProcessGuid와 상대'],
                                 ['방화벽·프록시의 연결', '방향·변환·요청 키 확인'],
                                 ['서버 앱에서 결과 확인', '거절과 저장 성공 구별']],
                                ['↓ 같은 프로세스를 좁힘', '↓ 같은 방향의 흐름 확인', '↓ 실제 앱 결과 확인'],
                                '단위: 가상 요청 한 건\n연결 허용과 앱 결과는 별도 관측'],
     'day03-25-windows-origin': ['세션에서 업무까지',
                                 [['Security 4624로 로그인 확인', '계정·원천·세션'],
                                  ['Security 4688·Sysmon 1', '프로세스 생성·부모·인수'],
                                  ['단말과 방화벽의 연결', '방향·대상·프로세스 키'],
                                  ['서버 앱의 요청 결과', '서버에 남은 업무 식별자']],
                                 ['↓ 실행 문맥 조사', '↓ 발신을 대조', '↓ 처리 결과 확인'],
                                 '단위: 가상 조사 사건 한 건\n화살표는 자료를 확인하는 순서'],
     'day03-26-audit-records': ['감사 사건의 여러 줄',
                                [['동일 원천 호스트·부팅', '가상 ops · boot-a'],
                                 ['시각과 일련번호 77', '감사 묶음의 공통 값'],
                                 ['서로 다른 레코드의 역할', '호출·인수·작업 위치·경로'],
                                 ['결과와 별도 앱 증거', 'PATH 두 줄은 객체 단서']],
                                ['↓ 사건 키로 선택', '↓ 관련 줄을 모음', '↓ 단서별로 의미 비교'],
                                '단위: 사건 한 건과 레코드 여러 줄\n같은 일련번호도 원천을 대조'],
     'day03-26-cross-check': ['서버 실행의 조사 경로',
                              [['SSH·PAM 세션', '계정·시각·로그인 문맥'],
                               ['감사·Snoopy의 실행', '호출 결과·인수·권한'],
                               ['망과 서버의 연결 관측', '방향·주소·암호화 조건'],
                               ['앱의 업무 결과', '요청 번호와 성공·거절']],
                              ['↓ 세션과 실행을 비교', '↓ 실행 이후 경로 점검', '↓ 앱 결과 대조'],
                              '단위: 가상 조사 시간창의 관측\n화살표는 확인 순서'],
     'day03-26-exec-flow': ['실행 이미지와 커널 감사',
                            [['기존 프로세스에서 실행 요청', '가상 execve 시스템 호출'],
                             ['커널이 호출 결과를 평가', '성공 시 실행 이미지 교체'],
                             ['조건에 맞으면 감사 생성', 'SYSCALL 및 관련 레코드'],
                             ['원천 감사와 앱을 분리', '앱이 보고한 결과는 별도']],
                            ['↓ 호출의 효과', '↓ 감사 규칙에 맞는 범위', '↓ 관련 결과 대조'],
                            '단위: 가상 실행 시스템 호출 한 건\n기존 PID에서 이미지가 바뀔 수 있음']}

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
