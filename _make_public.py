"""Generate pm-hub-public.html from pm-hub.html by stripping everything private.

The public site (pmzerotoone.netlify.app) contains only Vatsal's own synthesis:
Start, The Craft, Frameworks (incl. AI-PM Overlay), Mental Models, Reference, Deep Dive.

pm-hub.html is the private build: _build_private.py adds the Practice area (every
worked answer, incl. third-party sourced ones and Google prep) and the My prep links,
all between PRIVATE markers. This script strips those markers, rewrites the lead and
footer, and refuses to write if any practice card or claude.ai link survives.

Run after editing pm-hub.html or rerunning _build_private.py.
"""
import os
import re

HERE = os.path.dirname(__file__)
SRC = os.path.join(HERE, 'pm-hub.html')
DST = os.path.join(HERE, 'pm-hub-public.html')


def strip_between(html: str, start: str, end: str) -> str:
    i = html.find(start)
    if i < 0:
        raise RuntimeError(f'Marker missing: {start.strip()}')
    j = html.index(end, i) + len(end)
    while j < len(html) and html[j] == '\n':
        j += 1
    return html[:i] + html[j:]


def strip_private(html: str) -> str:
    """Drop everything _build_private.py adds: My prep links, Practice nav, Practice sections."""
    html = strip_between(html, '  <!-- PRIVATE TOPNAV START -->', '  <!-- PRIVATE TOPNAV END -->')
    html = strip_between(html, '  <!-- PRIVATE NAV START -->', '  <!-- PRIVATE NAV END -->')
    html = strip_between(html, '<!-- ============ PRIVATE: START ============ -->', '<!-- ============ PRIVATE: END ============ -->')
    if 'class="practice-item"' in html or 'claude.ai/artifact' in html:
        raise RuntimeError('Private content survived the strip; check pm-hub.html markers')
    return html


def rewrite_lead(html: str) -> str:
    pattern = re.compile(
        r'<p class="lead" style="font-size:0\.85em;opacity:0\.7;">Last refreshed.+?</p>',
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
    html = strip_private(html)
    html = rewrite_lead(html)
    html = rewrite_footer(html)
    with open(DST, 'w', encoding='utf-8') as fp:
        fp.write(html)
    size = os.path.getsize(DST)
    print(f'Wrote {DST} ({size / 1024:.1f} KB).')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
