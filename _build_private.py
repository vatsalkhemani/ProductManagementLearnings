"""Build the private Practice area of pm-hub.html: one list, each question once.

    python3 _build_private.py

Replaces the old Practice Drill + Google Practice blocks (first run) or everything
between the PRIVATE markers (later runs) with:
  - a "My prep" nav group linking the claude.ai prep pages
  - a "Practice" nav group: Start here + 8 categories, built from
    practice/<cat>/, practice/google/<cat>/ and practice/google-2day/<cat>/

Every card is tagged in practice/tags.txt with a type code (PS-IMP, RC-DRP...) and a
product; the code's first two letters pick the section. The build stops if a card is
untagged or a tag is misspelled. Core (star) = the short google-2day set.

Where the same question exists in more than one place, MERGES folds them into one
card: the short spoken answer first, the long answer and any older take collapsed
underneath. Openers and behavioral live in the Google Behavioral Prep page, so they
are linked, not repeated.

Everything private sits between PRIVATE markers that _make_public.py strips.
Idempotent. pm-hub.html must never be pushed: the repo is public.
"""
import html
import pathlib
import re

import markdown

HERE = pathlib.Path(__file__).resolve().parent
HUB = HERE / 'pm-hub.html'
P = HERE / 'practice'

NAV_START, NAV_END = '  <!-- PRIVATE NAV START -->', '  <!-- PRIVATE NAV END -->'
SEC_START, SEC_END = '<!-- ============ PRIVATE: START ============ -->', '<!-- ============ PRIVATE: END ============ -->'
TOP_START, TOP_END = '  <!-- PRIVATE TOPNAV START -->', '  <!-- PRIVATE TOPNAV END -->'
MENTAL = '<!-- ============ MENTAL MODELS ============ -->'
REF_NAV = '  <div class="nav-group">\n   <div class="nav-group-title">Reference</div>'
START_NAV = '  <div class="nav-group">\n   <div class="nav-group-title">Start</div>'

LINKS = [
    ('Google Behavioral Prep', 'https://claude.ai/artifact/1aAVBsSstwWt4Cv4vwygLa',
     'Your 16 ranked stories, which story for which question, and the PM questions about you: tell me about yourself, Why Google, Why PM, how you work, Google\'s "imagine that" questions, AI fluency.'),
    ('Google, explained', 'https://claude.ai/artifact/8NxEQU1qP3BAwE8ssdQKYt',
     'Every core Google product: what it is, users, metrics, what\'s new, likely questions. Plus the question analysis of what Google asked in the last ~18 months.'),
    ('PM Case Edge', 'https://claude.ai/artifact/CLQXW92rcAMY3gpgoyXUgr',
     'Your case page.'),
]

# (slug, nav label, title, intro)
CATS = [
    ('product-sense', 'Product Sense', 'Product Sense',
     'Design and improve. About 40% of Google reports. Users, pain, pick one, solution, metric, and say where AI fits.'),
    ('strategy', 'Strategy', 'Strategy',
     'Growth, market entry, competition, pricing, "why did Google build X". About a third of Google reports, heavy on YouTube, Pixel, Maps and AI.'),
    ('metrics', 'Metrics', 'Metrics',
     'Define success. Google\'s version of "set goals": mission, goal now, north star, two or three supporting metrics, one guardrail.'),
    ('rca', 'Root Cause', 'Root Cause',
     'A metric moved. Clarify, check it\'s real, segment, internal vs external, then the fix and how you\'d test it.'),
    ('ai', 'AI &amp; Evals', 'AI &amp; Evals',
     'Judgment, not ML theory. Evals with your Record example is the one to know cold. Layer the AI-PM Overlay on any answer the moment AI comes up.'),
    ('favorite-products', 'Favorite Products', 'Favorite Products',
     'Asked in almost every loop, often with a follow-up: its metrics, its strategy, or what you\'d build with 6 engineers in 6 months. Picks: AirPods Pro 3 by default, NotebookLM for a Google product, Wispr Flow for an AI tool.'),
    ('estimation', 'Estimation', 'Estimation',
     'Top-line equation before any math. One or two reps is enough for Google.'),
    ('technical', 'Technical', 'Technical',
     'How things work, explained to a smart non-engineer. Expect one AI-system question for an AI team.'),
]

SPINES = {
    'product-sense': 'google-2day/product-sense/0-the-product-sense-spine.md',
    'strategy': 'google-2day/strategy/0-the-strategy-spine.md',
    'metrics': 'google-2day/metrics/0-the-metrics-spine.md',
}
# Not shown as cards: covered by the Behavioral page (openers, behavioral sheet)
SKIP = {
    'google-2day/openers/1-why-google.md',
    'google-2day/openers/2-why-pm.md',
    'google-2day/question-bank/5-behavioral.md',
}
# Same question in several places. First file is the main card.
MERGES = [
    ['google-2day/ai/2-internal-ai-platform-one-metric.md', 'google/metrics/ai-platform-one-metric.md'],
    ['google-2day/ai/3-genai-safety-consumer.md', 'google/ai/genai-safety-consumer.md'],
    ['google-2day/ai/4-design-gemini-email-summarizer.md', 'google/google-youtube/gemini-email-summarizer.md'],
    ['google-2day/ai/5-how-much-should-an-agent-do-alone.md', 'google/ai/agents-human-in-the-loop.md'],
    ['google-2day/ai/6-gemini-confident-but-wrong.md', 'google/ai/gemini-confident-but-wrong.md'],
    ['google-2day/ai/7-build-any-product-with-genai.md', 'google/ai/build-product-with-genai.md'],
    ['google-2day/favorite-products/2-two-or-three-products-you-love.md', 'google/your-product/top-three-and-10x.md'],
    ['google-2day/favorite-products/3-wispr-flow.md', 'favorite-products/whispr-flow.md'],
    ['google-2day/favorite-products/4-airpods-pro.md', 'favorite-products/airpods-pro.md'],
    ['google-2day/favorite-products/5-a-tech-product-you-hate.md', 'google/your-product/product-you-dislike.md'],
    ['google-2day/favorite-products/7-a-non-tech-product-you-hate.md', 'google/your-product/bad-low-tech-experience.md'],
    ['google-2day/metrics/4-gemini-app-metrics.md', 'google/metrics/gemini-app-metrics.md'],
    ['google-2day/product-sense/1-elderly-and-caregivers.md', 'ai-first/design-ai-for-elderly-users.md'],
    ['google-2day/product-sense/2-airport-travelers.md', 'google/product-sense/product-for-air-travelers.md'],
    ['google-2day/product-sense/5-map-unmapped-areas.md', 'google/google-youtube/google-maps-remote-area.md'],
    ['google-2day/strategy/4-apple-maps-win-share.md', 'google/strategy/apple-maps-win-share.md'],
    ['google-2day/strategy/5-respond-to-claude-desktop.md', 'google/strategy/respond-to-claude-desktop.md'],
    ['google-2day/strategy/6-why-android-is-free.md', 'google/strategy/why-android-is-strategic.md'],
    ['google-2day/strategy/7-youtube-music-10x.md', 'google/strategy/youtube-music-10x.md'],
    ['google/product-sense/city-park-experience.md', 'product-sense/city-park-redesign.md'],
    ['google/rca/youtube-comments-up-watchtime-down.md', 'rca/youtube-comments-watchtime.md'],
    ['google/rca/youtube-watchtime-drop-ab-test.md', 'rca/youtube-watchtime-decline.md'],
    ['google/metrics/youtube-pm-metrics.md', 'metrics/youtube-success-metrics.md'],
    ['google/strategy/teleportation-launch.md', 'strategy/teleportation-machine.md'],
]
# General-bank questions that Google itself lists as samples
GOOGLE_SAMPLES = {
    'product-sense/alarm-for-blind.md', 'product-sense/google-maps-improvement.md',
    'strategy/sp_google-stubhub-market-entry.md',
}
SRC_TAGS = {
    'sp_': ('src-sp', 'Stellar Peers'), 'igoa_': ('src-igoa', 'IGotAnOffer'),
    'aiwritten_': ('src-ai', 'AI-written'), 'external_': ('src-ext', 'External'),
}

STYLE = '''<style>
.t-ps { --t: #1a56b8; } .t-st { --t: #8a3ab9; } .t-mx { --t: #1e7a3c; } .t-rc { --t: #b3261e; }
.t-ai { --t: #0b7285; } .t-fp { --t: #b0520a; } .t-es { --t: #6b5d00; } .t-te { --t: #4a5568; }
@media (prefers-color-scheme: dark) {
 .t-ps { --t: #9ec1ff; } .t-st { --t: #d7a6f5; } .t-mx { --t: #8fd3a5; } .t-rc { --t: #f2a99c; }
 .t-ai { --t: #7fd6e4; } .t-fp { --t: #f5b97a; } .t-es { --t: #e6d36a; } .t-te { --t: #b8c2d0; }
}
.t-badge { display: inline-block; flex: none; font-size: 11px; font-weight: 700; padding: 2px 8px; border-radius: 5px; white-space: nowrap; color: var(--t); background: color-mix(in srgb, var(--t) 13%, transparent); margin-right: 10px; }
.practice-item > summary { display: flex; align-items: baseline; flex-wrap: wrap; gap: 4px 0; }
.practice-item > summary .practice-title { flex: 1 1 260px; min-width: 0; }
.p-meta { display: inline-flex; gap: 6px; align-items: baseline; margin-left: 10px; flex: none; }
.p-prod { font-size: 11.5px; color: var(--muted); border: 1px solid var(--border); border-radius: 999px; padding: 1px 8px; white-space: nowrap; }
.p-core { color: #c88a00; font-size: 14px; }
.p-src { font-size: 12px; color: var(--muted); margin: 0 0 6px; }
.say-label, .more > summary { font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em; color: var(--accent); }
.say-label { margin: 6px 0 2px; }
.more { margin-top: 18px; border-top: 1px dashed var(--border); padding-top: 10px; }
.more > summary { cursor: pointer; color: var(--muted); }
.more[open] > summary { margin-bottom: 6px; }
.spine { background: var(--card); border: 1px solid var(--border); border-left: 3px solid var(--accent); border-radius: var(--radius); padding: 10px 18px; margin: 0 0 18px; font-size: 14px; }
.spine > summary { cursor: pointer; font-weight: 600; }
.p-bar { position: sticky; top: 0; z-index: 2; background: var(--bg); padding: 10px 0 8px; margin: 0 0 12px; border-bottom: 1px solid var(--border); display: flex; flex-direction: column; gap: 8px; }
.p-search, .p-select { padding: 8px 12px; border: 1px solid var(--border); border-radius: 6px; font-size: 13.5px; background: var(--card); color: var(--text); font-family: inherit; }
.p-chips { display: flex; flex-wrap: wrap; gap: 6px; }
.p-chip { font-size: 12px; padding: 4px 10px; border: 1px solid var(--border); border-radius: 999px; background: var(--card); cursor: pointer; color: var(--text-2); font-family: inherit; }
.p-chip i { font-style: normal; color: var(--muted); margin-left: 2px; }
.p-chip.active { background: var(--accent); color: white; border-color: var(--accent); }
.p-chip.active i { color: rgba(255,255,255,0.8); }
.p-row { display: flex; flex-wrap: wrap; gap: 12px; align-items: center; }
.p-toggle { font-size: 13px; color: var(--text-2); display: inline-flex; gap: 6px; align-items: center; cursor: pointer; }
.p-count { font-size: 12.5px; color: var(--muted); margin-left: auto; }
.p-head { font-size: 13px; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); margin: 22px 0 8px; }
.p-head span { font-weight: 500; }
.p-index { display: flex; flex-direction: column; }
.p-row-item { display: flex; align-items: baseline; flex-wrap: wrap; gap: 4px 0; padding: 8px 6px; border-bottom: 1px solid var(--border); text-decoration: none; color: var(--text); font-size: 14px; border-radius: 4px; }
.p-row-item:hover { background: var(--card); }
.p-row-item .p-q { flex: 1 1 260px; min-width: 0; }
.p-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 10px; margin: 14px 0 24px; }
.p-card { display: block; background: var(--card); border: 1px solid var(--border); border-radius: var(--radius); padding: 12px 14px; cursor: pointer; text-decoration: none; color: inherit; }
.p-card:hover { border-color: var(--accent); }
.p-card b { display: block; font-size: 14px; color: var(--text); margin-bottom: 2px; }
.p-card span { font-size: 12.5px; color: var(--muted); }
.p-legend { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 10px; margin: 14px 0 24px; }
.p-leg ul { list-style: none; padding: 6px 4px 0; margin: 0; font-size: 13px; }
.p-leg li { margin: 3px 0; color: var(--text-2); }
.p-leg li span { color: var(--muted); float: right; }
.p-leg code { font-size: 11.5px; }
.p-flash { outline: 2px solid var(--accent); outline-offset: 2px; }
.nav-ext { display: block; padding: 6px 10px; border-radius: 6px; color: var(--text-2); text-decoration: none; font-size: 13.5px; margin-bottom: 1px; }
.nav-ext:hover { background: rgba(217,119,87,0.08); color: var(--text); }
</style>
'''

JS = '''<script>
// Practice filters (private build only): search, type chips, product, core.
(function () {
 function apply(bar) {
  const id = bar.dataset.bar;
  const list = document.querySelector('[data-list="' + id + '"]');
  const q = bar.querySelector('.p-search').value.toLowerCase().trim();
  const chips = bar.querySelector('.p-chips');
  const val = chips.querySelector('.p-chip.active').dataset.val;
  const key = chips.dataset.key;
  const prod = bar.querySelector('.p-select').value;
  const core = bar.querySelector('.p-corebox').checked;
  let n = 0;
  list.querySelectorAll('.practice-item, .p-row-item').forEach(function (it) {
   const t = it.dataset.type || '';
   const ok = (!val || (key === 'cat' ? t.slice(0, 2) === val : t === val))
     && (!prod || (prod === '@google' ? GOOGLE.indexOf(it.dataset.product) >= 0 : it.dataset.product === prod))
     && (!core || it.dataset.core)
     && (!q || it.textContent.toLowerCase().includes(q));
   it.hidden = !ok;
   if (ok) n++;
  });
  list.querySelectorAll('.p-head').forEach(function (h) {
   h.hidden = !list.querySelector('.practice-item[data-type="' + h.dataset.head + '"]:not([hidden])');
  });
  bar.querySelector('.p-count').textContent = n + ' shown';
  const empty = list.previousElementSibling;
  if (empty && empty.classList.contains('p-empty')) empty.style.display = n ? 'none' : 'block';
 }
 const GOOGLE = %GOOGLE%;
 document.querySelectorAll('.p-bar').forEach(apply);
 document.addEventListener('click', function (e) {
  const c = e.target.closest('.p-chip');
  if (c) {
   c.parentNode.querySelectorAll('.p-chip').forEach(function (x) { x.classList.remove('active'); });
   c.classList.add('active');
   apply(c.closest('.p-bar'));
   return;
  }
  const r = e.target.closest('[data-open]');
  if (r) {
   e.preventDefault();
   const btn = document.querySelector('.nav-item[data-target="' + r.dataset.section + '"]');
   if (btn) btn.click();
   const card = document.getElementById(r.dataset.open);
   if (!card) return;
   const bar = document.querySelector('[data-bar="' + r.dataset.section + '"]');
   if (bar && card.hidden) {
    bar.querySelector('.p-search').value = '';
    bar.querySelector('.p-select').value = '';
    bar.querySelector('.p-corebox').checked = false;
    bar.querySelectorAll('.p-chip').forEach(function (x, i) { x.classList.toggle('active', i === 0); });
    apply(bar);
   }
   card.open = true;
   card.scrollIntoView({ block: 'start' });
   card.classList.add('p-flash');
   setTimeout(function () { card.classList.remove('p-flash'); }, 1500);
  }
 });
 document.addEventListener('input', function (e) {
  const bar = e.target.closest('.p-bar');
  if (bar) apply(bar);
 });
 document.addEventListener('change', function (e) {
  const bar = e.target.closest('.p-bar');
  if (bar) apply(bar);
 });
})();
</script>
'''


def esc(s):
    return html.escape(s, quote=False)


def read(rel):
    text = (P / rel).read_text(encoding='utf-8')
    m = re.search(r'^#\s+(.+)$', text, re.M)
    title = m.group(1).strip() if m else pathlib.Path(rel).stem.replace('-', ' ').capitalize()
    body = re.sub(r'^#\s+.+\n', '', text, count=1)
    return title, markdown.markdown(body, extensions=['tables', 'fenced_code', 'sane_lists'])


def clean_title(t):
    # Old bank titles carry a type prefix ("Strategy -- Growth: ..."); the category already says that.
    t = re.sub(r'^(Product Sense|Product Design|Strategy|Metrics|RCA|Trust|Agentic|Improve|Execution|Guesstimate|Favorite Products?|Favorite Google Product)'
               r'( \([^)]*\))?( -- [A-Za-z ]+)?:\s*', '', t)
    return t


def source_tag(rel):
    name = pathlib.Path(rel).name
    for prefix, (cls, label) in SRC_TAGS.items():
        if name.startswith(prefix):
            return cls, label
    return None


def is_google(rel):
    return rel.startswith('google') or rel in GOOGLE_SAMPLES



CODE_OF = {'product-sense': 'PS', 'strategy': 'ST', 'metrics': 'MX', 'rca': 'RC', 'ai': 'AI',
           'favorite-products': 'FP', 'estimation': 'ES', 'technical': 'TE'}
SLUG_OF = {v: k for k, v in CODE_OF.items()}

# Subtypes, in the order they appear inside each section
TYPES = {
    'PS-IMP': 'Improve a product', 'PS-FEA': 'Build a feature', 'PS-DES': 'Design for a user group', 'PS-OBJ': 'Physical object',
    'ST-GRO': 'Grow', 'ST-CMP': 'Compete or defend', 'ST-ENT': 'Enter a market', 'ST-MON': 'Price and monetize',
    'ST-WHY': 'Why it exists', 'ST-VIS': 'Big bets and vision', 'ST-EXE': 'Prioritize and roadmap',
    'MX-SUC': 'Define success', 'MX-GOA': 'Set goals', 'MX-TRD': 'Metric trade-off',
    'RC-DRP': 'Drop or stall', 'RC-MIX': 'Mixed signals', 'RC-FNL': 'Funnel and retention', 'RC-JDG': 'Judgment',
    'AI-EVL': 'Evals and quality', 'AI-TRS': 'Safety and trust', 'AI-AGT': 'Agents', 'AI-DES': 'Design an AI product',
    'AI-PLT': 'Platform and API', 'AI-MET': 'AI metrics', 'AI-BIZ': 'AI strategy', 'AI-SYS': 'How it works',
    'FP-LOV': 'One you love', 'FP-HAT': 'One you hate', 'FP-FOL': 'Follow-ups',
    'ES-CNT': 'Count', 'ES-MKT': 'Market size', 'ES-CST': 'Cost',
    'TE-SYS': 'System design', 'TE-HOW': 'How it works', 'TE-DAT': 'Data and stats',
}
PRODUCTS = ['YouTube', 'Search', 'Maps', 'Gemini', 'Workspace', 'Photos', 'Android & Chrome', 'Google other',
            'Meta', 'Microsoft', 'Other tech', 'Non-tech', 'Open']
GOOGLE_PRODUCTS = set(PRODUCTS[:8])
TAGS_FILE = P / 'tags.txt'


def load_tags():
    tags = {}
    for n, line in enumerate(TAGS_FILE.read_text(encoding='utf-8').splitlines(), 1):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        parts = [x.strip() for x in line.split('|')]
        if len(parts) != 3 or parts[1] not in TYPES or parts[2] not in PRODUCTS:
            raise SystemExit(f'tags.txt line {n}: bad code or product: {line}')
        tags[parts[0]] = (parts[1], parts[2])
    return tags


def is_core(rel):
    return rel.startswith('google-2day/')


def collect(tags):
    files = sorted(str(f.relative_to(P)) for f in P.rglob('*.md') if f.name != 'README.md')
    hidden = set(SPINES.values()) | SKIP | {r for g in MERGES for r in g[1:]}
    hidden |= {f for f in files if f.startswith(('google-2day/question-bank/', 'google-2day/openers/'))}
    groups = [g for g in MERGES]
    in_merge = {r for g in MERGES for r in g}
    groups += [[f] for f in files if f not in hidden and f not in in_merge]
    missing = [g[0] for g in groups if g[0] not in tags]
    if missing:
        raise SystemExit('Untagged in tags.txt:\n  ' + '\n  '.join(missing))
    stale = set(tags) - {g[0] for g in groups}
    if stale:
        raise SystemExit('tags.txt names files that are not cards:\n  ' + '\n  '.join(sorted(stale)))
    order = list(TYPES)
    by_cat = {c[0]: [] for c in CATS}
    for g in groups:
        code, prod = tags[g[0]]
        by_cat[SLUG_OF[code[:2]]].append(g)
    for c in by_cat:
        by_cat[c].sort(key=lambda g: (order.index(tags[g[0]][0]), not is_core(g[0]),
                                      not is_google(g[0]), clean_title(read(g[0])[0]).lower()))
    return by_cat


def type_badge(code):
    return f'<span class="t-badge t-{code[:2].lower()}">{code[:2]} · {TYPES[code]}</span>'


def card(group, tags):
    main = group[0]
    code, prod = tags[main]
    title, main_html = read(main)
    google = any(is_google(r) for r in group)
    core = is_core(main)
    meta = f'<span class="p-prod">{esc(prod)}</span>' + ('<span class="p-core" title="Core: short Google set, do these first">&#9733;</span>' if core else '')
    parts = []
    st = source_tag(main)
    if st:
        parts.append(f'<p class="p-src">Source: {st[1]}</p>')
    if core:
        parts.append('<div class="say-label">Say this</div>')
    parts.append(main_html)
    for other in group[1:]:
        _, oh = read(other)
        if other.startswith('google/'):
            label = 'Full answer, long form'
        else:
            o = source_tag(other)
            label = 'Another take, from the general bank' + (f' ({o[1]})' if o else '')
        parts.append(f'<details class="more"><summary>{label}</summary>\n{oh}\n</details>')
    slug = re.sub(r'[^a-z0-9]+', '-', pathlib.Path(main).stem.lower()).strip('-')
    attrs = f' data-type="{code}" data-product="{esc(prod)}"' + (' data-core="1"' if core else '') + (' data-google="1"' if google else '')
    return (f'<details class="practice-item" id="p-{slug}"{attrs}>\n'
            f'  <summary>{type_badge(code)}<span class="practice-title">{esc(clean_title(title))}</span><span class="p-meta">{meta}</span></summary>\n'
            f'  <div class="answer-body">\n' + '\n'.join(parts) + '\n  </div>\n</details>')


def filter_bar(fid, groups, tags, with_cat=False):
    """Toolbar for one list: search, type chips, product picker, core toggle."""
    codes = [tags[g[0]][0] for g in groups]
    prods = [tags[g[0]][1] for g in groups]
    out = [f'<div class="p-bar" data-bar="{fid}">',
           f'<input type="search" class="p-search" placeholder="Search {len(groups)} questions..." />']
    if with_cat:
        out.append('<div class="p-chips" data-key="cat"><button class="p-chip active" data-val="">All</button>'
                   + ''.join(f'<button class="p-chip" data-val="{CODE_OF[s]}">{CODE_OF[s]} · {lbl} <i>{sum(c[:2] == CODE_OF[s] for c in codes)}</i></button>' for s, lbl, _, _ in CATS) + '</div>')
    else:
        out.append('<div class="p-chips" data-key="type"><button class="p-chip active" data-val="">All</button>'
                   + ''.join(f'<button class="p-chip" data-val="{c}">{TYPES[c]} <i>{codes.count(c)}</i></button>' for c in TYPES if c in codes) + '</div>')
    opts = ''.join(f'<option value="{esc(p)}">{esc(p)} ({prods.count(p)})</option>' for p in PRODUCTS if p in prods)
    out.append(f'<div class="p-row"><select class="p-select" aria-label="Product"><option value="">Any product</option>'
               f'<option value="@google">Any Google product</option>{opts}</select>'
               f'<label class="p-toggle"><input type="checkbox" class="p-corebox" /> &#9733; Core only</label>'
               f'<span class="p-count"></span></div></div>')
    return '\n'.join(out)


def section(slug, title, intro, groups, tags):
    sid = f'p-{slug}'
    spine = ''
    if slug in SPINES:
        st, sh = read(SPINES[slug])
        spine = f'   <details class="spine"><summary>{esc(st)}</summary>\n{sh}\n   </details>\n'
    body, last = [], None
    for g in groups:
        code = tags[g[0]][0]
        if code != last:
            n = sum(tags[x[0]][0] == code for x in groups)
            body.append(f'<h3 class="p-head" data-head="{code}">{TYPES[code]} <span>{n}</span></h3>')
            last = code
        body.append(card(g, tags))
    return f'''  <section class="section" id="{sid}">
   <div class="hero">
    <div class="eyebrow">Practice · {CODE_OF[slug]}</div>
    <h1>{title} <span style="color: var(--muted); font-weight: 500; font-size: 0.7em;">{len(groups)} questions</span></h1>
    <p class="lead">{intro}</p>
   </div>
{spine}{filter_bar(sid, groups, tags)}
   <div class="practice-empty p-empty">No questions match.</div>
   <div class="practice-list p-list" data-list="{sid}">
{chr(10).join(body)}
   </div>
  </section>
'''


def index_section(by_cat, tags):
    allg = [g for c in by_cat.values() for g in c]
    rows = []
    for s, _, _, _ in CATS:
        for g in by_cat[s]:
            code, prod = tags[g[0]]
            t = clean_title(read(g[0])[0])
            slug = re.sub(r'[^a-z0-9]+', '-', pathlib.Path(g[0]).stem.lower()).strip('-')
            attrs = f' data-type="{code}" data-product="{esc(prod)}"' + (' data-core="1"' if is_core(g[0]) else '') + (' data-google="1"' if any(is_google(r) for r in g) else '')
            rows.append(f'<a class="p-row-item" href="#" data-open="p-{slug}" data-section="p-{s}"{attrs}>{type_badge(code)}'
                        f'<span class="p-q">{esc(t)}</span><span class="p-meta"><span class="p-prod">{esc(prod)}</span>'
                        + ('<span class="p-core">&#9733;</span>' if is_core(g[0]) else '') + '</span></a>')
    return f'''  <section class="section" id="p-all">
   <div class="hero">
    <div class="eyebrow">Practice</div>
    <h1>All questions <span style="color: var(--muted); font-weight: 500; font-size: 0.7em;">{len(allg)}</span></h1>
    <p class="lead">Every question in one list. Filter by type, product, or the &#9733; core set, then click a question to open its answer.</p>
   </div>
{filter_bar('p-all', allg, tags, with_cat=True)}
   <div class="practice-empty p-empty">No questions match.</div>
   <div class="p-index p-list" data-list="p-all">
{chr(10).join(rows)}
   </div>
  </section>
'''


def start_section(by_cat, tags):
    links = ''.join(f'<a class="p-card" href="{u}" target="_blank" rel="noopener"><b>{esc(t)} &#8599;</b><span>{esc(d)}</span></a>' for t, u, d in LINKS)
    legend = []
    for s, lbl, _, _ in CATS:
        codes = [tags[g[0]][0] for g in by_cat[s]]
        subs = ''.join(f'<li><code>{c}</code> {TYPES[c]} <span>{codes.count(c)}</span></li>' for c in TYPES if c in codes)
        legend.append(f'<div class="p-leg"><div class="p-card" data-jump="p-{s}"><b><span class="t-badge t-{CODE_OF[s].lower()}">{CODE_OF[s]}</span> {lbl} ({len(codes)})</b></div><ul>{subs}</ul></div>')
    bank = []
    for f in sorted((P / 'google-2day/question-bank').glob('*.md')):
        rel = str(f.relative_to(P))
        if rel in SKIP:
            continue
        t, h = read(rel)
        bank.append(f'<details class="practice-item" id="p-bank-{f.stem}"><summary><span class="practice-title">{esc(t)}</span></summary><div class="answer-body">\n{h}\n</div></details>')
    mba_t, mba_h = read('google-2day/openers/3-why-mba.md')
    total = sum(len(v) for v in by_cat.values())
    ncore = sum(is_core(g[0]) for v in by_cat.values() for g in v)
    return f'''  <section class="section" id="p-start">
   <div class="hero">
    <div class="eyebrow">Practice</div>
    <h1>Start here</h1>
    <p class="lead">{total} questions, each one once. Every card carries three tags: its type (the code, which tells you which answer structure to use), the product it's about, and a &#9733; if it's one of the {ncore} core Google questions with a 2-minute answer to say out loud. Try each question cold before you open it.</p>
   </div>
   <h2>Your prep pages</h2>
   <p>Everything about you lives in the Behavioral page, so it isn't repeated here.</p>
   <div class="p-grid">{links}</div>
   <h2>The codes</h2>
   <p>Two letters for the section, three for the type. <a href="#" data-jump="p-all">See all questions in one list</a>.</p>
   <div class="p-legend">{''.join(legend)}</div>
   <h2>What Google asks, and in what order to practice</h2>
   <div class="practice-list">
{chr(10).join(bank)}
<details class="practice-item" id="p-why-mba"><summary><span class="practice-title">{esc(mba_t)}</span></summary><div class="answer-body">
<p><em>Why Google and Why PM are in the Behavioral page.</em></p>
{mba_h}
</div></details>
   </div>
  </section>
'''


def strip_between(text, start, end):
    i = text.find(start)
    if i < 0:
        return text
    j = text.index(end, i) + len(end)
    while j < len(text) and text[j] == '\n':
        j += 1
    return text[:i] + text[j:]


def migrate_old(hub):
    """First run only: drop the old Practice Drill nav, Google nav, and all old practice sections."""
    hub = strip_between(hub, '  <!-- GOOGLE NAV START -->', '  <!-- GOOGLE NAV END -->')
    hub, n = re.subn(r'  <div class="nav-group">\s*\n   <div class="nav-group-title">Practice Drill</div>\s*\n'
                     r'(?:   <button[^\n]+\n)+  </div>\s*\n\s*\n', '', hub, count=1)
    a = hub.find('<!-- ============ PRACTICE: PRODUCT SENSE ============ -->')
    if a >= 0:
        while hub[a - 1] in ' \t':
            a -= 1
        hub = hub[:a] + hub[hub.index(MENTAL):]
    return hub



def main():
    hub = HUB.read_text(encoding='utf-8')
    hub = migrate_old(hub)
    for s, e in ((NAV_START, NAV_END), (SEC_START, SEC_END), (TOP_START, TOP_END)):
        hub = strip_between(hub, s, e)

    tags = load_tags()
    by_cat = collect(tags)
    counts = {c: len(by_cat[c]) for c in by_cat}
    js = JS.replace('%GOOGLE%', '[' + ','.join(f'"{p}"' for p in sorted(GOOGLE_PRODUCTS)) + ']')
    body = (SEC_START + '\n' + STYLE + start_section(by_cat, tags) + index_section(by_cat, tags)
            + ''.join(section(s, t, i, by_cat[s], tags) for s, _, t, i in CATS) + js + SEC_END + '\n\n')
    nav = (NAV_START + '\n  <div class="nav-group">\n   <div class="nav-group-title">Practice</div>\n'
           '   <button class="nav-item" data-target="p-start">Start here</button>\n'
           f'   <button class="nav-item" data-target="p-all">All questions <span class="nav-count">{sum(counts.values())}</span></button>\n'
           + ''.join(f'   <button class="nav-item" data-target="p-{s}">{CODE_OF[s]} · {lbl} <span class="nav-count">{counts[s]}</span></button>\n' for s, lbl, _, _ in CATS)
           + '  </div>\n' + NAV_END + '\n\n')
    top = (TOP_START + '\n  <div class="nav-group">\n   <div class="nav-group-title">My prep</div>\n'
           + ''.join(f'   <a class="nav-ext" href="{u}" target="_blank" rel="noopener">{esc(t)} &#8599;</a>\n' for t, u, _ in LINKS)
           + '  </div>\n' + TOP_END + '\n\n')

    for anchor in (MENTAL, REF_NAV, START_NAV):
        if hub.count(anchor) != 1:
            raise SystemExit(f'Anchor not found exactly once: {anchor[:60]!r}')
    hub = hub.replace(MENTAL, body + MENTAL, 1)
    hub = hub.replace(REF_NAV, nav + REF_NAV, 1)
    hub = hub.replace(START_NAV, top + START_NAV, 1)
    HUB.write_text(hub, encoding='utf-8')

    print(f'Practice: {sum(counts.values())} questions, {len(TYPES)} types, {len(MERGES)} merged groups')
    print('  ' + ', '.join(f'{CODE_OF[k]}={v}' for k, v in counts.items()))
    print(f'pm-hub.html {HUB.stat().st_size / 1024:.0f} KB')


if __name__ == '__main__':
    main()
