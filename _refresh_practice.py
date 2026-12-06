"""Refresh ONE Practice Drill category in pm-hub.html from practice/<cat>/*.md.

    python3 _refresh_practice.py favorite-products

Replaces only the inner list of <div class="practice-list" data-list-for="<cat>"> and the
question counts (hero + nav) for that category. Everything else in pm-hub.html is untouched.
(_inject.py appends whole sections and is not safe to re-run.)
"""
import os, re, sys
import _convert as c

HUB = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pm-hub.html')


def build(cat):
    path = os.path.join(c.PRACTICE_DIR, cat)
    files = sorted(f for f in os.listdir(path) if f.endswith('.md') and f != 'README.md')
    label = next(l for d, l, _ in c.CATEGORIES if d == cat)
    parts = [f'<!-- AUTO-GENERATED practice content for {label}; do not hand-edit, re-run _convert.py -->\n']
    for f in files:
        title, html = c.convert_file(os.path.join(path, f))
        parts.append(
            f'<details class="practice-item" id="q-{cat}-{c.slugify(f)}">\n'
            f'  <summary><span class="practice-title">{title}</span>{c.file_source_tag(f)}</summary>\n'
            f'  <div class="answer-body">\n{html}\n  </div>\n'
            f'</details>')
    return '\n'.join(parts), len(files)


def main(cat):
    hub = open(HUB, encoding='utf-8').read()
    body, n = build(cat)
    open_tag = f'<div class="practice-list" data-list-for="{cat}">\n'
    i = hub.index(open_tag) + len(open_tag)
    j = hub.index('\n   </div>\n  </section>', i)
    old = hub[i:j]
    hub = hub[:i] + body + hub[j:]
    sec = hub.rfind('<section class="section" id="practice-' + cat + '">', 0, i)
    hub = hub[:sec] + re.sub(r'(font-size: 0\.7em;">)\d+( questions)', rf'\g<1>{n}\2', hub[sec:sec + 600], count=1) + hub[sec + 600:]
    hub = re.sub(rf'(data-target="practice-{cat}">[^<]+<span class="nav-count">)\d+', rf'\g<1>{n}', hub, count=1)
    open(HUB, 'w', encoding='utf-8').write(hub)
    print(f'{cat}: {n} answers; list changed: {old != body}')


if __name__ == '__main__':
    main(sys.argv[1])
