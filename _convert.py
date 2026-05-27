"""One-shot converter: practice markdown -> HTML chunks per category for pm-hub.html.

Reads each *.md file under practice/<category>/, converts to HTML,
wraps as <details><summary>title</summary><div class="answer-body">...</div></details>,
writes one HTML file per category into this folder (_practice-<cat>.html).
"""
import os, re, sys
import markdown

PRACTICE_DIR = os.path.join(os.path.dirname(__file__), 'practice')
OUT_DIR = os.path.dirname(__file__)

CATEGORIES = [
    ('product-sense', 'Product Sense', 'Design / improve questions. The biggest category — most rounds will hit this. Drill 3-4 per session, attempt cold first.'),
    ('metrics', 'Metrics', 'Define metrics / measure success questions. NSM + supporting + guardrails on every answer.'),
    ('rca', 'RCA', 'Metric dropped or spiked. Decompose first, segment early, end with action.'),
    ('strategy', 'Strategy', 'Market entry, growth, GTM, pricing, acquisition. Identify the sub-type first, then follow the relevant flow.'),
    ('guesstimates', 'Guesstimates', 'Estimation + market sizing. Top-line equation before any math.'),
    ('favorite-products', 'Favorite Product', 'Prepared favorites. Pick 3-4, drill the structure (what / why / who uses / improve / metrics / competitive context).'),
    ('ai-first', 'AI-First', 'AI/agentic worked answers. Layer the AI-PM Overlay on top of any of these.'),
]

SOURCE_PREFIX_TAGS = {
    'sp_': '<span class="src-tag src-sp">SP</span>',
    'igoa_': '<span class="src-tag src-igoa">IGotAnOffer</span>',
    'aiwritten_': '<span class="src-tag src-ai">AI-written</span>',
    'external_': '<span class="src-tag src-ext">External</span>',
}


def file_source_tag(filename: str) -> str:
    for prefix, tag in SOURCE_PREFIX_TAGS.items():
        if filename.startswith(prefix):
            return ' ' + tag
    return ''


def slugify(filename: str) -> str:
    return re.sub(r'[^a-zA-Z0-9-]', '-', filename.replace('.md', '')).strip('-').lower()


def extract_title(content: str, fallback: str) -> str:
    m = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
    if m:
        title = m.group(1).strip()
        # Strip "Practice answer for..." prefix if present in the line
        return title
    # Fall back to filename humanized
    name = fallback.replace('.md', '')
    for prefix in SOURCE_PREFIX_TAGS:
        if name.startswith(prefix):
            name = name[len(prefix):]
            break
    return name.replace('-', ' ').title()


def convert_file(path: str) -> tuple[str, str]:
    with open(path, 'r', encoding='utf-8') as fp:
        content = fp.read()
    title = extract_title(content, os.path.basename(path))
    # Strip the leading H1 since we'll use <summary>
    content_no_h1 = re.sub(r'^#\s+.+\n', '', content, count=1)
    # Strip leading "> ..." blockquote intro if any
    html = markdown.markdown(content_no_h1, extensions=['tables', 'fenced_code', 'sane_lists'])
    return title, html


def main():
    total = 0
    for cat_dir, cat_label, cat_intro in CATEGORIES:
        cat_path = os.path.join(PRACTICE_DIR, cat_dir)
        if not os.path.isdir(cat_path):
            print(f'SKIP missing: {cat_path}', file=sys.stderr)
            continue
        files = sorted(f for f in os.listdir(cat_path) if f.endswith('.md') and f != 'README.md')
        out_parts = []
        out_parts.append(f'<!-- AUTO-GENERATED practice content for {cat_label}; do not hand-edit, re-run _convert.py -->\n')
        for f in files:
            title, html = convert_file(os.path.join(cat_path, f))
            src_tag = file_source_tag(f)
            slug = slugify(f)
            out_parts.append(
                f'<details class="practice-item" id="q-{cat_dir}-{slug}">\n'
                f'  <summary><span class="practice-title">{title}</span>{src_tag}</summary>\n'
                f'  <div class="answer-body">\n{html}\n  </div>\n'
                f'</details>'
            )
        out_path = os.path.join(OUT_DIR, f'_practice-{cat_dir}.html')
        with open(out_path, 'w', encoding='utf-8') as fp:
            fp.write('\n'.join(out_parts))
        print(f'{cat_label}: {len(files)} files -> {out_path}')
        total += len(files)
    print(f'\nTotal: {total} practice files converted.')


if __name__ == '__main__':
    main()
