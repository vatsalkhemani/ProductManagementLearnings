"""Generate pm-hub-public.html from pm-hub.html by stripping the Practice Drill area.

The public site (pmzerotoone.netlify.app) contains only Vatsal's own synthesis:
Start, The Craft, Frameworks (incl. AI-PM Overlay), Mental Models, Reference, Deep Dive.

The full pm-hub.html stays local-only for personal study and includes the 97 worked
practice answers sourced from Stellar Peers + IGotAnOffer + AI-written + my own.

Run after editing pm-hub.html (or after _inject.py refreshes practice content).

What gets stripped:
1. The "Practice Drill" nav-group (sidebar)
2. All 7 practice sections (between the first PRACTICE marker and the MENTAL MODELS marker)
3. The "Last refreshed" lead paragraph rewritten to drop Practice Drill references
4. The footer attribution line rewritten (no third-party content in the public version)

CSS rules and JS handlers for .practice-toolbar / .practice-search / .filter-chip
are left in place as harmless dead code.
"""
import os
import re

HERE = os.path.dirname(__file__)
SRC = os.path.join(HERE, 'pm-hub.html')
DST = os.path.join(HERE, 'pm-hub-public.html')


def strip_practice_nav(html: str) -> str:
    pattern = re.compile(
        r'  <div class="nav-group">\s*\n'
        r'   <div class="nav-group-title">Practice Drill</div>\s*\n'
        r'(?:   <button class="nav-item" data-target="practice-[^"]+">[^<]+<span class="nav-count">\d+</span></button>\s*\n)+'
        r'  </div>\s*\n\s*\n',
    )
    new_html, n = pattern.subn('', html, count=1)
    if n != 1:
        raise RuntimeError('Practice Drill nav-group not matched exactly once')
    return new_html


def strip_practice_sections(html: str) -> str:
    start_marker = '<!-- ============ PRACTICE: PRODUCT SENSE ============ -->'
    end_marker = '<!-- ============ MENTAL MODELS ============ -->'
    start = html.find(start_marker)
    end = html.find(end_marker)
    if start < 0 or end < 0 or end < start:
        raise RuntimeError('Practice or Mental Models markers missing or out of order')
    while start > 0 and html[start - 1] in ' \t':
        start -= 1
    return html[:start] + html[end:]


def rewrite_lead(html: str) -> str:
    pattern = re.compile(
        r'<p class="lead" style="font-size:0\.85em;opacity:0\.7;">Last refreshed.+?_inject\.py</code> in this folder\.</p>',
    )
    replacement = (
        '<p class="lead" style="font-size:0.85em;opacity:0.7;">Personal study notes. '
        'Nav organized by intent: The Craft, Frameworks (8 including AI-PM Overlay), '
        'Mental Models, Reference (cheat sheets including Evals Deep Dive), Deep Dive.</p>'
    )
    new_html, n = pattern.subn(replacement, html, count=1)
    if n != 1:
        raise RuntimeError('Lead paragraph not matched; pm-hub.html intro may have changed')
    return new_html


def rewrite_footer(html: str) -> str:
    needle = 'Personal study notes. Worked answers credited to source (Stellar Peers, IGotAnOffer) via filter chips. No affiliations, no sponsors.'
    replacement = 'Personal study notes. Free and public. No affiliations, no sponsors.'
    if needle not in html:
        raise RuntimeError('Footer attribution line not found; pm-hub.html footer may have changed')
    return html.replace(needle, replacement, 1)


def main() -> int:
    with open(SRC, 'r', encoding='utf-8') as fp:
        html = fp.read()
    html = strip_practice_nav(html)
    html = strip_practice_sections(html)
    html = rewrite_lead(html)
    html = rewrite_footer(html)
    with open(DST, 'w', encoding='utf-8') as fp:
        fp.write(html)
    size = os.path.getsize(DST)
    print(f'Wrote {DST} ({size / 1024:.1f} KB).')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
