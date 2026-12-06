"""Inject the Google Practice area into pm-hub.html (local-only, like Practice Drill).

    python3 _inject_google.py

Sources:
- practice/google/<category>/*.md  (worked answers, one per question)

Idempotent: everything lives between GOOGLE markers and is replaced on each run.
Nothing outside the markers is touched. The sections sit just before MENTAL MODELS,
inside the range _make_public.py strips, and _make_public.py also strips the nav block,
so none of this reaches the public site.
"""
import html
import os
import pathlib
import re

import markdown

HERE = pathlib.Path(__file__).resolve().parent
HUB = HERE / 'pm-hub.html'
GDIR = HERE / 'practice' / 'google-2day'

SEC_START = '<!-- ============ GOOGLE PRACTICE: START ============ -->'
SEC_END = '<!-- ============ GOOGLE PRACTICE: END ============ -->'
NAV_START = '  <!-- GOOGLE NAV START -->'
NAV_END = '  <!-- GOOGLE NAV END -->'
MENTAL = '<!-- ============ MENTAL MODELS ============ -->'
REF_NAV = '  <div class="nav-group">\n   <div class="nav-group-title">Reference</div>'

# (slug, folder, nav label, title, intro)
CATS = [
    ('question-bank', 'question-bank', 'Question Bank', 'Question Bank',
     'Every Google question worth practicing for L4, ranked, from the Lewis Lin bank (last 12 months) and aced. Pile sizes match how often each type shows up. Read the first card, then work top down.'),
    ('strategy', 'strategy', 'Strategy', 'Product Strategy',
     'The most likely round for you. Ten questions picked from Google interviews in the last year (Lewis Lin bank plus aced), plus AI and search. Start with the spine, then practice each out loud: say the first line, the bullets, the close.'),
    ('favorite-products', 'favorite-products', 'Favorite Products', 'Favorite Products',
     'Asked in almost every Google loop, often with a follow-up: define its metrics, its strategy, or what you would build with 6 engineers in 6 months.'),
    ('ai', 'ai', 'AI &amp; Evals', 'AI &amp; Evals',
     'Judgment, not ML theory. Evals with your Record example, how you judge a model, the five levels of agent autonomy, model API platforms (likely for an AI Core team), safety, and the risks worth naming in any AI answer.'),
    ('metrics', 'metrics', 'Metrics', 'Metrics',
     'Define success, or diagnose a change. Recent Google questions only.'),
    ('product-sense', 'product-sense', 'Product Sense', 'Product Sense',
     'Recent Google design prompts: the elderly, airports, driverless buses, Photos, unmapped places.'),
    ('openers', 'openers', 'Openers', 'Why Google, Why PM, Why MBA',
     'Sixty to ninety seconds each. Headline, three reasons, one-line close.'),
]

STYLE = '''<style>
.g-tag { font-size: 10.5px; font-weight: 700; padding: 2px 8px; border-radius: 999px; letter-spacing: 0.04em; text-transform: uppercase; background: #E8F0FE; color: #1A56B8; }
.g-tag.g-odd { background: #FCE8E6; color: #A8321F; }
.g-tag.g-most { background: #E6F4EA; color: #1E7A3C; }
.g-tag.g-open { background: #FEF7E0; color: #8A5A00; }
.g-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 10px; margin: 14px 0; }
.g-card { background: var(--card); border: 1px solid var(--border); border-radius: var(--radius); padding: 12px 14px; cursor: pointer; }
.g-card:hover { border-color: var(--accent); }
.g-card b { display: block; font-size: 14px; color: var(--text); }
.g-card span { font-size: 12.5px; color: var(--muted); }
.g-pick { margin: 10px 0; padding: 10px 12px; background: var(--bg); border-radius: 6px; }
@media (prefers-color-scheme: dark) {
 .g-tag { background: #1F2B40; color: #9EC1FF; }
 .g-tag.g-odd { background: #3A2220; color: #F2A99C; }
 .g-tag.g-most { background: #1E3326; color: #8FD3A5; }
 .g-tag.g-open { background: #3A3020; color: #F0CB7A; }
}
</style>
'''


def esc(s):
    return html.escape(s, quote=False)


def md_to_html(text):
    return markdown.markdown(text, extensions=['tables', 'fenced_code', 'sane_lists'])


def item(item_id, title, tag_html, body):
    return (f'<details class="practice-item" id="{item_id}" open>\n'
            f'  <summary><span class="practice-title">{title}</span>{tag_html}</summary>\n'
            f'  <div class="answer-body">\n{body}\n  </div>\n</details>')


def section(sec_id, slug, title, intro, items_html, count):
    return f'''  <section class="section" id="{sec_id}">
   <div class="hero">
    <div class="eyebrow">Google practice</div>
    <h1>{title} <span style="color: var(--muted); font-weight: 500; font-size: 0.7em;">{count} questions</span></h1>
    <p class="lead">{intro}</p>
   </div>
   <div class="practice-toolbar">
    <input type="search" class="practice-search" placeholder="Filter {title} questions..." data-filter-target="{slug}" />
   </div>
   <div class="practice-empty" data-empty-for="{slug}">No matches.</div>
   <div class="practice-list" data-list-for="{slug}">
{items_html}
   </div>
  </section>
'''


def build_category(slug, folder, title, intro):
    path = GDIR / folder
    files = sorted(path.glob('*.md')) if path.is_dir() else []
    entries = []
    for f in files:
        text = f.read_text(encoding='utf-8')
        m = re.search(r'^#\s+(.+)$', text, re.M)
        q = m.group(1).strip() if m else f.stem.replace('-', ' ').capitalize()
        body = md_to_html(re.sub(r'^#\s+.+\n', '', text, count=1))
        tag, order = '', 0
        entries.append((order, f.stem, item(f'g-{slug}-{f.stem}', esc(q), tag, body)))
    entries.sort()
    return section(f'g-{slug}', f'g-{slug}', title, intro, '\n'.join(e[2] for e in entries), len(entries)), len(entries)


def build_overview(counts):
    def card(target, name, line):
        return f'<div class="g-card" data-jump="{target}"><b>{name} ({counts.get(target, 0)})</b><span>{line}</span></div>'
    return f'''  <section class="section" id="g-overview">
   <div class="hero">
    <div class="eyebrow">Google practice</div>
    <h1>Start here: two days</h1>
    <p class="lead">Only what matters, picked from Google PM questions reported in the last year. Every answer is short: the first line to say, a few bullets, a closing line.</p>
   </div>
   <ol>
    <li><strong>Day 1: Strategy and Favorite Products.</strong> Read the strategy spine, then say each strategy answer out loud. Favorite products often turn into "define its metrics" or "what would you change", so practice those follow-ups too.</li>
    <li><strong>Day 2: AI, Metrics, Product Sense, Openers.</strong> Evals with your Record example is the one AI answer to know cold.</li>
    <li><strong>In the room:</strong> name the shape of the question, pick clearly, say where AI fits and how you'd measure it, close in one sentence.</li>
   </ol>
   <div class="g-grid">
    {card('g-question-bank', 'Question Bank', 'Ranked lists: product sense, strategy, metrics and goals, root cause, behavioral.')}
    {card('g-strategy', 'Strategy', 'Obsolescence, Pixel, YouTube GenAI, Apple Maps, Claude, Android, YT Music, your product, AI and search revenue, YouTube recommendations.')}
    {card('g-favorite-products', 'Favorite Products', 'Daily, love, hate, non-tech, Wispr, AirPods.')}
    {card('g-ai', 'AI &amp; Evals', 'Evals, judging a model, agent levels, API platform, safety, summarizer, risks.')}
    {card('g-metrics', 'Metrics', 'Podcasts, Trust and Safety, uploads flat, Gemini, airport wifi.')}
    {card('g-product-sense', 'Product Sense', 'Elderly, airports, driverless bus, Photos, unmapped areas.')}
    {card('g-openers', 'Openers', 'Why Google, PM, MBA.')}
   </div>
  </section>
'''


def nav_block(counts):
    rows = [('g-overview', 'Start here', None)] + [(f'g-{c[0]}', c[2], counts.get(f'g-{c[0]}', 0)) for c in CATS]
    btns = ''.join(
        f'   <button class="nav-item" data-target="{t}">{label}' + (f' <span class="nav-count">{n}</span>' if n is not None else '') + '</button>\n'
        for t, label, n in rows)
    return f'{NAV_START}\n  <div class="nav-group">\n   <div class="nav-group-title">Google Practice</div>\n{btns}  </div>\n{NAV_END}\n\n'


def strip_between(text, start, end):
    i = text.find(start)
    if i < 0:
        return text
    j = text.index(end, i) + len(end)
    while j < len(text) and text[j] == '\n':
        j += 1
    return text[:i] + text[j:]


def main():
    hub = HUB.read_text(encoding='utf-8')
    hub = strip_between(hub, NAV_START, NAV_END)
    hub = strip_between(hub, SEC_START, SEC_END)

    sections, counts = [], {}
    for slug, folder, _, title, intro in CATS:
        html_, n = build_category(slug, folder, title, intro)
        sections.append(html_)
        counts[f'g-{slug}'] = n
    block = SEC_START + '\n' + STYLE + build_overview(counts) + ''.join(sections) + SEC_END + '\n\n'

    if hub.count(MENTAL) != 1 or hub.count(REF_NAV) != 1:
        raise SystemExit('Anchor markers not found exactly once; pm-hub.html changed shape.')
    hub = hub.replace(MENTAL, block + MENTAL, 1)
    hub = hub.replace(REF_NAV, nav_block(counts) + REF_NAV, 1)
    for bad in ('—', '–'):
        seg = hub[hub.index(SEC_START):hub.index(SEC_END)]
        if bad in seg:
            print(f'WARNING: {bad!r} found in Google block')
    HUB.write_text(hub, encoding='utf-8')
    print('Google Practice:', ', '.join(f'{k}={v}' for k, v in counts.items()), f'| pm-hub.html {os.path.getsize(HUB)/1024:.0f} KB')


if __name__ == '__main__':
    main()
