#!/usr/bin/env python3
"""Build the Diagrams pages from the Overviews page's frame: the index
(diagram/index.html), a card for each diagram, and a page for each diagram
(diagram/<name>/index.html), with a menu down the left to move between them.

Usage (from the repository root): python3 tools/make-diagram-page.py
Run it again whenever a diagram is added, or its title or subtitle changes:
they are read from assets/diagrams.js, which draws the diagrams themselves.
"""
import hashlib
import html
import os
import re

# the order the article sets them, and a short name for each in the menu
MENU = [('typology-existential-risk', 'Typology'), ('three-perspective-shifts', 'Perspective-shifts'),
        ('anatomy-world-system', 'Anatomy'), ('five-phases', 'Five phases'), ('four-worlds', 'Four worlds'),
        ('coupled-races', 'Coupled races'), ('transition-risk', 'Transition risk'),
        ('hypothesis-chain', 'Hypothesis'), ('fermi-two-solutions', 'Fermi Paradox'),
        ('objections-replies', 'Objections')]

# drawn, and given a page, but hidden: out of the menu, the index and the
# pager, and kept from search engines (its page is reached only by its address)
HIDDEN = {'three-perspective-shifts', 'objections-replies'}
SHOWN = [m for m in MENU if m[0] not in HIDDEN]

DESC = ('Eight diagrams from <a class="plain-link" href="../"><em>The Capitalist Self-Destruction Hypothesis</em></a>: '
        'the source of existential risk relocated from humanity to the world-system, the races it runs, '
        'the four possible world-systems, and the hypothesis. Each can be explored: '
        'point to any part to see what it connects to.')

SITE = 'https://maxramsahoye.github.io/world-system-dynamics/'

STYLE = '''  <style>
    /* the top: the title and intro, in the page's own colours */
    .dg-top {
      margin-bottom: 96px;
    }

    /* no band here: the corner controls in the page's own colours, not the
       light ones the site gives them over a dark band */
    html.band-crimson:not([data-theme]) :is(.back-arrow, .theme-toggle, .top-nav, .over-band),
    html.band-midnight:not([data-theme]) :is(.back-arrow, .theme-toggle, .top-nav, .over-band),
    html.band-black:not([data-theme]) :is(.back-arrow, .theme-toggle, .top-nav, .over-band) {
      --canvas-ink: #000000;
      --muted: #8c8c8c;
      --link-blue: #dc143c;
      --track-tint: rgba(0, 0, 0, 0.08);
      --selection-bg: rgba(186, 220, 240, 0.45);
    }

    .dg-top .page-intro {
      margin-bottom: 0;
    }

    .dg-kicker {
      margin: 0 0 14px;
      font-family: var(--mono-caps);
      font-size: 13px;
      font-weight: 600;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      color: var(--muted);
    }

    .dg-top .page-intro em {
      font-style: italic;
    }

    /* the site name sits in the top-right corner */
    .site-title,
    body.footer-in-view .site-title {
      position: absolute;
      z-index: 10;
      top: 32px;
      right: 40px;
      left: auto;
      bottom: auto;
      margin: 0;
      text-align: right;
      opacity: 1;
      pointer-events: auto;
    }

    @media (max-width: 960px) {
      .site-title,
      body.footer-in-view .site-title {
        top: 26px;
        right: 24px;
      }
    }

    .page-main {
      max-width: 1140px;
    }

    /* the menu: All Diagrams, then each diagram, the page's own underlined.
       Across the top on narrower windows; down the left, level with the
       middle of the window, where there is room */
    .view-tabs {
      display: flex;
      flex-wrap: wrap;
      gap: 14px 30px;
      margin: 0 0 64px;
      padding: 0;
      list-style: none;
    }

    .view-tabs a {
      display: inline-block;
      padding: 2px 0;
      border-bottom: 1.5px solid transparent;
      font-family: var(--mono-caps);
      font-size: 13px;
      font-weight: 600;
      letter-spacing: 0.04em;
      text-transform: uppercase;
      text-decoration: none;
      color: var(--muted);
      transition: color 0.2s ease, border-color 0.2s ease;
    }

    .view-tabs a:hover {
      color: var(--canvas-ink);
    }

    .view-tabs a[aria-current="page"] {
      color: var(--canvas-ink);
      border-bottom-color: currentColor;
    }

    @media (min-width: 1280px) {
      .view-tabs {
        position: fixed;
        z-index: 5;
        top: 50%;
        left: 40px;
        flex-direction: column;
        flex-wrap: nowrap;
        align-items: flex-start;
        gap: 22px;
        margin: 0;
        transform: translateY(-50%);
        opacity: 0;
        pointer-events: none;
        transition: opacity 0.3s ease;
      }

      /* shown once the title at the top is passed */
      body.dg-past-top .view-tabs {
        opacity: 1;
        pointer-events: auto;
      }

      .page-main {
        max-width: 1060px;
      }

      /* clear of the menu, where the window leaves too little room for it */
      .dg-body {
        box-sizing: border-box;
        padding-left: max(0px, 250px - (100vw - 1060px) / 2);
      }
    }

    /* the index: a card for each diagram, with the diagram in small */
    .dg-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
      gap: 32px;
      margin: 0 0 160px;
      padding: 0;
      list-style: none;
    }

    .dg-card a {
      display: block;
      height: 100%;
      box-sizing: border-box;
      border: 1px solid color-mix(in srgb, var(--canvas-ink) 18%, transparent);
      color: inherit;
      text-decoration: none;
      transition: border-color 0.2s ease;
    }

    .dg-card a:hover {
      border-color: var(--canvas-ink);
    }

    .dg-thumb {
      position: relative;
      display: block;
      aspect-ratio: 4 / 3;
      overflow: hidden;
      border-bottom: 1px solid color-mix(in srgb, var(--canvas-ink) 12%, transparent);
      pointer-events: none;
    }

    /* drawn at a full width, then scaled down to the card's */
    .dg-thumb .wsd {
      position: absolute;
      top: 0;
      left: 0;
      width: 1000px;
      padding: 44px 50px;
      transform-origin: 0 0;
      transform: scale(var(--dg-scale, 0.3));
    }

    .dg-thumb .wsd-body > * {
      min-width: 0;
    }

    .dg-thumb .wsd-foot,
    .dg-thumb .wsd-foot2 {
      display: none;
    }

    .dg-card-text {
      display: block;
      padding: 22px 26px 28px;
    }

    .dg-num {
      display: block;
      margin-bottom: 8px;
      font-family: var(--mono-caps);
      font-size: 11px;
      font-weight: 600;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      color: var(--muted);
    }

    .dg-name {
      display: block;
      font-family: var(--serif);
      font-size: 25px;
      line-height: 1.2;
    }

    .dg-sub {
      display: block;
      margin-top: 10px;
      font-family: var(--serif);
      font-size: 18px;
      line-height: 1.4;
      color: var(--canvas-ink);
    }

    /* a diagram's page: the diagram, then the way on */
    .dg-diagram {
      margin-bottom: 120px;
    }

    .dg-pager {
      display: flex;
      justify-content: space-between;
      gap: 32px;
      margin: 0 0 160px;
      padding-top: 24px;
      border-top: 1px solid color-mix(in srgb, var(--canvas-ink) 18%, transparent);
      font-family: Inter, sans-serif;
      font-size: 15px;
    }

    .dg-pager a {
      display: block;
      max-width: 45%;
      color: inherit;
      text-decoration: none;
    }

    .dg-pager a:hover .dg-pager-name {
      text-decoration: underline;
      text-underline-offset: 3px;
    }

    .dg-pager .dg-next {
      margin-left: auto;
      text-align: right;
    }

    .dg-pager-dir {
      display: block;
      margin-bottom: 6px;
      font-family: var(--mono-caps);
      font-size: 11px;
      font-weight: 600;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      color: var(--muted);
    }

    .dg-pager-name {
      font-family: var(--serif);
      font-size: 21px;
      line-height: 1.25;
    }

    .dg-in-article {
      margin: -80px 0 96px;
      font-family: Inter, sans-serif;
      font-size: 15px;
    }

    .dg-in-article a {
      color: var(--muted);
      text-decoration: none;
    }

    .dg-in-article a:hover {
      color: var(--canvas-ink);
      text-decoration: underline;
      text-underline-offset: 3px;
    }

    @media (max-width: 600px) {
      .dg-grid {
        grid-template-columns: 1fr;
        gap: 24px;
      }

      .view-tabs {
        gap: 12px 22px;
      }
    }
  </style>'''

# fits each card's diagram to its card, and shows the menu down the left once
# the title at the top is passed
SCRIPT = '''  <script>
    (function () {
      function fit() {
        document.querySelectorAll('.dg-thumb').forEach(function (t) {
          var d = t.querySelector('.wsd');
          if (!d) return;
          var s = Math.min(t.clientWidth / 1000, t.clientHeight / Math.max(1, d.offsetHeight));
          d.style.setProperty('--dg-scale', s.toFixed(4));
          d.style.left = Math.max(0, (t.clientWidth - 1000 * s) / 2) + 'px';
        });
      }
      var top = document.querySelector('.dg-top');
      function past() {
        document.body.classList.toggle('dg-past-top', !top || top.getBoundingClientRect().bottom < 140);
      }
      window.addEventListener('resize', fit);
      window.addEventListener('scroll', past, { passive: true });
      window.addEventListener('load', function () { fit(); past(); });
      if (document.fonts) document.fonts.ready.then(fit);
      fit();
      past();
    })();
  </script>
'''


def version(path):
    return hashlib.md5(open(path, 'rb').read()).hexdigest()[:8]


def diagrams():
    src = open('assets/diagrams.js', encoding='utf-8').read()
    out = {}
    for key, title, sub in re.findall(r"D\['([a-z-]+)'\] = \{\s*title: '((?:[^'\\]|\\.)*)',\s*sub: '((?:[^'\\]|\\.)*)'", src):
        out[key] = (title, sub)
    return out


def plain(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s))


def menu(current, up):
    items = ['      <li><a href="%s"%s>All Diagrams</a></li>' % (up or './', ' aria-current="page"' if current is None else '')]
    for key, label in SHOWN:
        href = ('%s/' % key) if current is None else ('./' if key == current else '../%s/' % key)
        items.append('      <li><a href="%s"%s>%s</a></li>' % (href, ' aria-current="page"' if key == current else '', label))
    return '    <nav aria-label="The diagrams"><ul class="view-tabs">\n%s\n    </ul></nav>' % '\n'.join(items)


def frame(shell, depth, title, desc, url, main_html, scope):
    page = shell.replace('  <meta name="robots" content="noindex">\n', '')
    page = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + html.escape(desc), page, count=1)
    page = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + html.escape(desc), page, count=1)
    page = page.replace('<title>Overviews — ', '<title>%s — ' % html.escape(title)).replace('content="Overviews — ', 'content="%s — ' % html.escape(title))
    page = page.replace(SITE + 'overviews/', SITE + url)
    page = re.sub(r'  <style>.*?</style>', lambda m: STYLE, page, count=1, flags=re.S)
    # the Overviews page's script, which builds it from the article, is not needed
    page = re.sub(r'  <script>\n    // built from the article.*?</script>\n\n', '', page, count=1, flags=re.S)
    page = page.replace('data-start=".ov-top"', 'data-start=".dg-top"').replace('data-show-after=".ov-top"', 'data-show-after=".dg-top"')
    page = page.replace('data-search-scope=".ov-sections" data-hide-until=".ov-top"', 'data-search-scope="%s" data-hide-until=".dg-top"' % scope)
    # the diagrams' own style and script, and the font they are set in
    page = page.replace('&family=Inter:ital', '&family=Inter+Tight:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Inter:ital')
    page = page.replace('</head>', '  <link href="../assets/diagrams.css?v=%s" rel="stylesheet">\n</head>' % version('assets/diagrams.css'), 1)
    page = page.replace('  <script src="../assets/site.js', '  <script src="../assets/diagrams.js?v=%s"></script>\n%s  <script src="../assets/site.js' % (version('assets/diagrams.js'), SCRIPT), 1)
    if depth == 2:
        page = re.sub(r'((?:href|src|data-base)=")\.\./', r'\1../../', page)
        page = page.replace("new URL('../', location.href)", "new URL('../../', location.href)")
    # no footer on the diagram pages
    page = re.sub(r'  <footer class="site-footer">.*?</footer>\n', '', page, count=1, flags=re.S)
    # the page's own content last: its links are already written for its depth
    page = re.sub(r'  <main class="page-main">.*?</main>', lambda m: main_html, page, count=1, flags=re.S)
    return page


def main():
    shell = open('overviews/index.html', encoding='utf-8').read()
    article = open('index.html', encoding='utf-8').read()
    info = diagrams()
    missing = [k for k, _ in MENU if k not in info]
    if missing:
        raise SystemExit('Not in assets/diagrams.js: ' + ', '.join(missing))

    # the index
    cards = []
    for i, (key, _) in enumerate(SHOWN, 1):
        t, s = info[key]
        cards.append(
            '      <li class="dg-card"><a href="%s/">\n'
            '        <span class="dg-thumb" aria-hidden="true"><span class="wsd" data-diagram="%s" data-static data-compact data-headless></span></span>\n'
            '        <span class="dg-card-text"><span class="dg-num">Diagram %d</span><span class="dg-name">%s</span><span class="dg-sub">%s</span></span>\n'
            '      </a></li>' % (key, key, i, t, s))
    main_html = ('  <main class="page-main">\n'
                 '    <div class="dg-top wide-top">\n'
                 '    <h1 class="page-title"><a class="heading-link title-top" href="#">Diagrams</a></h1>\n'
                 '    <p class="page-intro">%s</p>\n'
                 '    </div>\n\n'
                 '    <div class="dg-body">\n'
                 '%s\n\n'
                 '    <ul class="dg-grid" aria-label="The diagrams">\n%s\n    </ul>\n'
                 '    </div>\n'
                 '  </main>') % (DESC, menu(None, None), '\n'.join(cards))
    page = frame(shell, 1, 'Diagrams', 'Eight diagrams from The Capitalist Self-Destruction Hypothesis.', 'diagram/', main_html, '.dg-grid')
    open('diagram/index.html', 'w', encoding='utf-8').write(page)

    # a page for each
    for key, _ in MENU:
        t, s = info[key]
        hidden = key in HIDDEN
        i = SHOWN.index((key, _)) if not hidden else None
        prev_k = SHOWN[i - 1][0] if i else None
        next_k = SHOWN[i + 1][0] if i is not None and i + 1 < len(SHOWN) else None
        pager = '    <nav class="dg-pager" aria-label="The other diagrams">\n'
        if prev_k:
            pager += '      <a class="dg-prev" href="../%s/"><span class="dg-pager-dir">← Diagram %d</span><span class="dg-pager-name">%s</span></a>\n' % (prev_k, i, info[prev_k][0])
        if next_k:
            pager += '      <a class="dg-next" href="../%s/"><span class="dg-pager-dir">Diagram %d →</span><span class="dg-pager-name">%s</span></a>\n' % (next_k, i + 2, info[next_k][0])
        pager += '    </nav>'
        if hidden:
            pager = ''
        in_article = ''
        if 'id="figure-%s"' % key in article:
            in_article = '    <p class="dg-in-article"><a href="../../#figure-%s">See it in the article →</a></p>\n\n' % key
        main_html = ('  <main class="page-main">\n'
                     '    <div class="dg-top wide-top">\n'
                     '    <p class="dg-kicker">%s</p>\n'
                     '    <h1 class="page-title"><a class="heading-link title-top" href="#">%s</a></h1>\n'
                     '    <p class="page-intro">%s</p>\n'
                     '    </div>\n\n'
                     '    <div class="dg-body">\n'
                     '%s\n\n'
                     '    <div class="dg-diagram wsd" data-diagram="%s" data-headless></div>\n\n'
                     '%s%s\n'
                     '    </div>\n'
                     '  </main>') % ('Diagram' if hidden else 'Diagram %d' % (i + 1), t, s, menu(key, '../'), key, in_article, pager)
        os.makedirs('diagram/%s' % key, exist_ok=True)
        page = frame(shell, 2, plain(t), plain(s), 'diagram/%s/' % key, main_html, '.dg-diagram')
        if hidden:
            page = page.replace('<meta charset="UTF-8">', '<meta charset="UTF-8">\n  <meta name="robots" content="noindex">', 1)
        open('diagram/%s/index.html' % key, 'w', encoding='utf-8').write(page)
    print('diagram/: the index and %d diagrams (%d hidden)' % (len(MENU), len(HIDDEN)))


if __name__ == '__main__':
    main()
