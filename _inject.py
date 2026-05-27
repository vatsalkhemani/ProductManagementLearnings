"""Inject the 7 practice sections (built from _practice-*.html) into pm-hub.html.

Each section has: hero + toolbar (search + source filter chips) + the converted practice content.
Replaces the "<!-- MENTAL MODELS -->" marker with the full practice block + the marker preserved.
"""
import os, re

HERE = os.path.dirname(__file__)
HUB = os.path.join(HERE, 'pm-hub.html')

SECTIONS = [
    ('product-sense', 'Product Sense', 'practice-product-sense',
     'Design / improve questions. The biggest category — most rounds hit this. Drill 3-4 per session cold first, then compare against the answer.',
     'product-sense'),
    ('metrics', 'Metrics', 'practice-metrics',
     'Define metrics / measure success. NSM + supporting + guardrails on every answer. Watch for vanity ratios.',
     'metrics'),
    ('rca', 'RCA', 'practice-rca',
     'Metric dropped or spiked. Decompose first, segment early, end with action. For AI quality drops use the relevance × groundedness 2×2.',
     'rca'),
    ('strategy', 'Strategy', 'practice-strategy',
     'Market entry, growth, GTM, pricing, acquisition. Identify the sub-type first, then run that flow.',
     'strategy'),
    ('guesstimates', 'Guesstimates', 'practice-guesstimates',
     'Estimation + market sizing. State the top-line equation before any math. Round generously.',
     'guesstimates'),
    ('favorite-products', 'Favorite Product', 'practice-favorite-products',
     'Prepared favorites. Pick 3-4 to memorize: one daily-use, one less obvious, one relevant to the target company. Critique with respect.',
     'favorite-products'),
    ('ai-first', 'AI-First', 'practice-ai-first',
     'AI/agentic worked answers. Layer the AI-PM Overlay on top of any standard framework. Each closes with "Connect to my shipped work" where it earns it.',
     'ai-first'),
]


TOOLBAR_TEMPLATE = '''   <div class="practice-toolbar">
    <input type="search" class="practice-search" placeholder="Filter {label} questions..." data-filter-target="{slug}" />
    <button class="filter-chip active" data-src="all" data-filter-target="{slug}">All</button>
    <button class="filter-chip" data-src="own" data-filter-target="{slug}">My own</button>
    <button class="filter-chip" data-src="sp" data-filter-target="{slug}">Stellar Peers</button>
    <button class="filter-chip" data-src="igoa" data-filter-target="{slug}">IGotAnOffer</button>
    <button class="filter-chip" data-src="ai" data-filter-target="{slug}">AI-written</button>
   </div>
   <div class="practice-empty" data-empty-for="{slug}">No matches.</div>
'''


def build_section(slug, label, section_id, intro, cat) -> str:
    practice_file = os.path.join(HERE, f'_practice-{cat}.html')
    with open(practice_file, 'r', encoding='utf-8') as fp:
        content = fp.read()
    # Count questions
    n = content.count('<details class="practice-item"')
    toolbar = TOOLBAR_TEMPLATE.format(label=label, slug=slug)
    return f'''  <!-- ============ PRACTICE: {label.upper()} ============ -->
  <section class="section" id="{section_id}">
   <div class="hero">
    <div class="eyebrow">Practice drill</div>
    <h1>{label} <span style="color: var(--muted); font-weight: 500; font-size: 0.7em;">{n} questions</span></h1>
    <p class="lead">{intro}</p>
   </div>
{toolbar}
   <div class="practice-list" data-list-for="{slug}">
{content}
   </div>
  </section>

'''


def main():
    with open(HUB, 'r', encoding='utf-8') as fp:
        hub = fp.read()
    blocks = ''.join(build_section(*s) for s in SECTIONS)
    marker = '<!-- ============ MENTAL MODELS ============ -->'
    if marker not in hub:
        print('ERROR: marker not found in pm-hub.html', flush=True)
        return 1
    new_hub = hub.replace(marker, blocks + marker, 1)
    with open(HUB, 'w', encoding='utf-8') as fp:
        fp.write(new_hub)
    new_size = os.path.getsize(HUB)
    print(f'Injected {len(SECTIONS)} sections. New file size: {new_size / 1024:.1f} KB ({new_size / 1024 / 1024:.2f} MB).')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
