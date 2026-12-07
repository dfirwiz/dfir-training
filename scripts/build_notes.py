#!/usr/bin/env python3
"""Render the static learning catalog and notes using only Python's standard library."""
import argparse
from pathlib import Path
import json, re
from html import escape

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--navigation-only', action='store_true',
                    help='Refresh lesson sidebars without replacing existing lesson bodies or the homepage.')
args = parser.parse_args()

ROOT = Path(__file__).resolve().parents[1]
NOTES_CSS = '../assets/notes.css?v=20261207-course-navigation'
course = json.loads((ROOT / 'content/course.json').read_text(encoding='utf-8'))
lessons = course['lessons']
published = [item for item in lessons if item['status'] == 'published']
day_counts = {}
lesson_numbers = {}
for item in lessons:
    day = item.get('day', 1)
    day_counts[day] = day_counts.get(day, 0) + 1
    lesson_numbers[item['id']] = day_counts[day]

def day_title(day):
    return {
        1: '첫째 날 · 기초 네트워크 분석',
        2: '둘째 날 · 필터와 전송 프로토콜',
        3: '셋째 날 · 시그니처 기반 탐지',
        4: '넷째 날 · 이상 징후와 행동 분석',
        5: '다섯째 날 · 네트워크 포렌식과 데이터 분석',
    }.get(day, f'{day}일차')

def lesson_label(item):
    day = item.get('day', 1)
    return f'{day_title(day).split(" · ")[0]} {lesson_numbers[item["id"]]}강'

def nav(current):
    days = {}
    for item in lessons:
        days.setdefault(item.get('day', 1), []).append(item)
    groups = []
    for day, items in days.items():
        rows = []
        for item in items:
            number = f'<span class="num">{lesson_numbers[item["id"]]:02d}</span>'
            title = escape(item['title'])
            if item['status'] == 'published':
                active = ' aria-current="page"' if item['id'] == current else ''
                rows.append(f'<li><a href="{item["slug"]}.html"{active}>{number}<span>{title}</span></a></li>')
            else:
                rows.append(f'<li><span class="upcoming">{number}<span>{title} · 예정</span></span></li>')
        count = sum(item['status'] == 'published' for item in items)
        heading = escape(day_title(day))
        groups.append(
            '<details class="course-day" name="packet-analysis-days">'
            f'<summary><span>{heading}</span><span class="course-day-count">{count}강</span></summary>'
            f'<ol tabindex="0" aria-label="{heading} 강의 목록">{"".join(rows)}</ol></details>'
        )
    return '<aside class="course-sidebar packet-sidebar"><details class="course-menu" open><summary>기초 네트워크 분석 · 전체 목차</summary><div class="course-days">' + ''.join(groups) + '</div></details></aside>'

if args.navigation_only:
    for item in published:
        path = ROOT / f'notes/{item["slug"]}.html'
        page = path.read_bytes().decode('utf-8')
        page, nav_count = re.subn(r'<aside class="course-sidebar(?: packet-sidebar)?">.*?</aside>',
                                  lambda _: nav(item['id']), page, count=1, flags=re.S)
        page, css_count = re.subn(r'href="../assets/notes\.css(?:\?[^"]*)?"',
                                  f'href="{NOTES_CSS}"', page, count=1)
        if nav_count != 1 or css_count != 1:
            raise ValueError(f'Sidebar or stylesheet missing in {path}')
        path.write_bytes(page.encode('utf-8'))
    print(f'Refreshed navigation in {len(published)} lesson pages')
    raise SystemExit(0)

for item in published:
    body_path = ROOT / f'content/notes/{item["slug"]}.html'
    body = body_path.read_text(encoding='utf-8')
    headings = re.findall(r'<section id="([^"]+)"[^>]*><h2>(.*?)</h2>', body)
    toc = '<nav class="toc" aria-label="이 노트의 목차"><strong>이 노트에서 배우는 내용</strong><ul class="toc-list" role="list">' + ''.join(f'<li><a href="#{anchor}">{title}</a></li>' for anchor,title in headings) + '</ul></nav>'
    idx = lessons.index(item)
    previous = lessons[idx-1] if idx else None
    following = lessons[idx+1] if idx+1 < len(lessons) else None
    pager = '<nav class="pager" aria-label="이전 및 다음 노트">'
    pager += f'<a href="{previous["slug"]}.html">← {lesson_label(previous)} {escape(previous["title"])}</a>' if previous else '<a href="../index.html#lesson">← 전체 학습 노트</a>'
    if following:
        pager += f'<a href="{following["slug"]}.html">{lesson_label(following)} {escape(following["title"])} →</a>' if following['status']=='published' else f'<span class="pending">다음 · {escape(following["title"])} · 준비 중</span>'
    pager += '</nav>'
    title = escape(item['title']); description = escape(item['description'])
    label = escape(lesson_label(item))
    day = item.get('day', 1)
    number = lesson_numbers[item['id']]
    page = f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#090e18"><meta name="description" content="{description}"><title>{label} {title} | DFIR Training</title><link rel="canonical" href="https://dfirwiz.github.io/dfir-training/notes/{item['slug']}.html"><link rel="preconnect" href="https://cdn.jsdelivr.net"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&amp;family=JetBrains+Mono:wght@400;500;600&amp;display=swap" rel="stylesheet"><link rel="stylesheet" href="../assets/site.css"><link rel="stylesheet" href="{NOTES_CSS}"></head><body><a class="skip" href="#content">본문으로 건너뛰기</a><header class="shell nav"><a class="brand" href="../index.html"><span class="mark">D</span>DFIR TRAINING</a><nav class="navlinks" aria-label="주요 메뉴"><a href="../index.html#courses">교육 과정</a><a href="../index.html#lesson">학습 노트</a></nav><a class="navbtn" href="../index.html#lesson">전체 목차 ↗</a></header><div class="note-layout">{nav(item['id'])}<main class="note" id="content"><p class="breadcrumb"><a href="../index.html#courses">네트워크 트래픽 분석과 위협 탐지</a> / 기초</p><header class="note-header"><div class="eyebrow">DAY {day:02d} / LESSON {number:02d}</div><h1>{label} · {title}</h1><p class="description">{description}</p><div class="meta"><span>{label}</span><span>약 {item['minutes']}분</span><span>업데이트 {item['updated']}</span></div></header>{toc}{body}{pager}</main></div><footer class="note-footer">© 2026 DFIR Training · 관찰한 사실과 추론을 구분하는 학습</footer></body></html>'''
    if item.get('editorial_status') == 'revision_pending':
        notice = '<div class="update"><span class="label">축약 초안 · 상세 개정 대기</span><p>이 강의는 주제를 먼저 정리한 초안입니다. 교재와 워크북을 항목별로 대조하며 한 강의씩 상세 개정하고 있습니다. 둘째 날 전체의 상세 검토가 완료된 상태는 아닙니다.</p></div>'
        page = page.replace('</header><nav class="toc"', '</header>' + notice + '<nav class="toc"', 1)
    (ROOT / f'notes/{item["slug"]}.html').write_text(page, encoding='utf-8')

cards_by_day = {}
for item in lessons:
    day = item.get('day', 1)
    cards = cards_by_day.setdefault(day, [])
    title=escape(item['title']); desc=escape(item['description'])
    if item['status']=='published':
        editorial_label = '축약 초안 · 상세 개정 대기' if item.get('editorial_status') == 'revision_pending' else '공개'
        cards.append(f'<a class="note-card live" href="notes/{item["slug"]}.html"><span class="number">{escape(lesson_label(item))} / {editorial_label}</span><h3>{title}</h3><p>{desc}</p><span class="read">약 {item["minutes"]}분 · 노트 읽기 ↗</span></a>')
    else:
        cards.append(f'<div class="note-card planned"><span class="number">{escape(lesson_label(item))} / 예정</span><h3>{title}</h3><p>{desc}</p></div>')
day_groups = []
for day, cards in cards_by_day.items():
    count = sum(item.get('day', 1) == day and item['status'] == 'published' for item in lessons)
    day_groups.append(
        f'<details class="catalog-day" id="packet-day-{day}"><summary>{escape(day_title(day))}'
        f'<span class="day-count">{count}강 공개</span></summary>'
        f'<div class="catalog-grid">{"".join(cards)}</div></details>'
    )

catalog = f'''<section class="section" id="lesson"><div class="shell"><h2>날짜별 학습 노트</h2>
<p class="intro">네트워크 트래픽 분석과 위협 탐지 과정의 노트입니다. 날짜를 펼쳐서 강의를 선택하세요.</p>
<div class="catalog-progress"><span>{len(published)} / {len(lessons)}강 공개</span><progress value="{len(published)}" max="{len(lessons)}" aria-label="학습 노트 공개 진행률">{len(published)} / {len(lessons)}</progress><span>최근 업데이트 {course['updated']}</span></div>
{"".join(day_groups)}</div></section>'''
p=ROOT/'index.html'; text=p.read_text(encoding='utf-8')
text=re.sub(r'<!-- NOTES:START -->.*?<!-- NOTES:END -->','<!-- NOTES:START -->\n'+catalog+'\n<!-- NOTES:END -->',text,flags=re.S)
p.write_text(text, encoding='utf-8')
print(f'Rendered {len(published)} notes and {len(lessons)} catalog entries')
