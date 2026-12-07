#!/usr/bin/env python3
"""Build the Diagrams page (diagram/index.html) from the Overviews page's
frame and the diagrams in tools/diagrams.

Usage (from the repository root): python3 tools/make-diagram-page.py
Run it after tools/make-diagrams.js, and again whenever a diagram's title
or subtitle changes (they are read from its SVG).

The page: an index of cards, one for each diagram in the order the article
sets them, then each diagram whole (with its closing paragraphs), with a
link to its place in the article. The dark theme shows the dark versions.
"""
import html
import re

from PIL import Image

ORDER = ['typology-existential-risk', 'three-perspective-shifts', 'anatomy-world-system', 'five-phases',
         'four-worlds', 'coupled-races', 'transition-risk', 'hypothesis-chain', 'fermi-two-solutions',
         'objections-replies']
SVG = {'four-worlds': 'tools/diagrams/four-worlds/svg/four-worlds-tinted.svg'}

DESC = ('Ten diagrams from <a class="plain-link" href="../"><em>The Capitalist Self-Destruction Hypothesis</em></a>: '
        'the source of existential risk relocated from humanity to the world-system, the races it runs, '
        'the four possible world-systems, and the hypothesis and its objections.')

STYLE = '''  <style>
    /* a band from the top of the window to just below the intro */
    .dg-top {
      position: relative;
      z-index: 0;
      margin-bottom: 160px;
    }

    .dg-top::before {
      content: '';
      position: absolute;
      top: -180px;
      bottom: -96px;
      left: 50%;
      width: 100vw;
      transform: translateX(-50%);
      background: var(--band-bg);
      z-index: -1;
    }

    .dg-top .page-intro {
      margin-bottom: 0;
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

    /* the light diagrams in the light theme, the dark ones in the dark */
    .fig-dark,
    html[data-theme="dark"] .fig-light {
      display: none;
    }

    html[data-theme="dark"] .fig-dark {
      display: block;
    }

    /* the index: a card for each diagram */
    .dg-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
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
      display: block;
      aspect-ratio: 4 / 3;
      overflow: hidden;
      border-bottom: 1px solid color-mix(in srgb, var(--canvas-ink) 12%, transparent);
    }

    .dg-thumb img {
      width: 100%;
      height: 100%;
      object-fit: contain;
      background: #fff;
    }

    html[data-theme="dark"] .dg-thumb img {
      background: #000;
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

    /* each diagram whole */
    .dg-list {
      margin: 0;
      padding: 0;
      list-style: none;
    }

    .dg-item {
      padding: 0 0 128px;
      scroll-margin-top: 40px;
    }

    .dg-item img {
      display: block;
      width: 100%;
      height: auto;
      border-radius: 6px;
    }

    .dg-item-head {
      display: flex;
      align-items: baseline;
      justify-content: space-between;
      gap: 24px;
      margin-bottom: 20px;
    }

    .dg-item-head .dg-num {
      margin: 0;
    }

    .dg-item-head a {
      font-family: Inter, sans-serif;
      font-size: 15px;
      color: var(--muted);
      text-decoration: none;
    }

    .dg-item-head a:hover {
      color: var(--canvas-ink);
      text-decoration: underline;
      text-underline-offset: 3px;
    }

    @media (max-width: 600px) {
      .dg-grid {
        grid-template-columns: 1fr;
        gap: 24px;
      }
    }
  </style>'''


def info(name):
    path = SVG.get(name, 'tools/diagrams/svg/%s.svg' % name)
    s = re.sub(r'base64,[^)]*\)', '', open(path, encoding='utf-8').read())
    texts = [html.unescape(re.sub(r'<[^>]+>', '', t)).strip() for t in re.findall(r'<text[^>]*>(.*?)</text>', s, re.S)]
    return texts[0], texts[1]


def main():
    page = open('overviews/index.html', encoding='utf-8').read()

    page = re.sub(r'(<meta name="description" content=")[^"]*', r'\1Ten diagrams from The Capitalist Self-Destruction Hypothesis.', page, count=1)
    page = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\1Ten diagrams from The Capitalist Self-Destruction Hypothesis.', page, count=1)
    page = page.replace('<title>Overviews — ', '<title>Diagrams — ').replace('content="Overviews — ', 'content="Diagrams — ')
    page = page.replace('world-system-dynamics/overviews/', 'world-system-dynamics/diagram/')
    page = re.sub(r'  <style>.*?</style>', lambda m: STYLE, page, count=1, flags=re.S)

    # only the diagrams the article sets have a place in it to link to
    article = open('index.html', encoding='utf-8').read()
    cards, items = [], []
    for i, name in enumerate(ORDER, 1):
        title, sub = info(name)
        t, s = html.escape(title), html.escape(sub)
        fw, fh = Image.open('assets/diagrams/%s.webp' % name).size
        tw, th = Image.open('assets/diagrams/%s-fig.webp' % name).size
        cards.append(
            '      <li class="dg-card"><a href="#%s">\n'
            '        <span class="dg-thumb"><img class="fig-light" src="../assets/diagrams/%s-fig.webp" width="%d" height="%d" loading="lazy" alt=""><img class="fig-dark" src="../assets/diagrams/%s-fig-dark.webp" width="%d" height="%d" loading="lazy" alt=""></span>\n'
            '        <span class="dg-card-text"><span class="dg-num">Diagram %d</span><span class="dg-name">%s</span><span class="dg-sub">%s</span></span>\n'
            '      </a></li>' % (name, name, tw // 2, th // 2, name, tw // 2, th // 2, i, t, s))
        items.append(
            '      <li class="dg-item" id="%s">\n'
            '        <div class="dg-item-head"><p class="dg-num">Diagram %d</p>%s</div>\n'
            '        <img class="fig-light" src="../assets/diagrams/%s.webp" width="%d" height="%d" loading="lazy" alt="%s: %s">\n'
            '        <img class="fig-dark" src="../assets/diagrams/%s-dark.webp" width="%d" height="%d" loading="lazy" alt="%s: %s">\n'
            '      </li>' % (name, i, ('<a href="../#figure-%s">In the article</a>' % name) if 'id="figure-%s"' % name in article else '', name, fw // 2, fh // 2, t, s, name, fw // 2, fh // 2, t, s))

    main_html = ('  <main class="page-main">\n'
                 '    <div class="dg-top wide-top on-band">\n'
                 '    <h1 class="page-title"><a class="heading-link title-top" href="#">Diagrams</a></h1>\n'
                 '    <p class="page-intro">%s</p>\n'
                 '    </div>\n\n'
                 '    <ul class="dg-grid" aria-label="The diagrams">\n%s\n    </ul>\n\n'
                 '    <ol class="dg-list">\n%s\n    </ol>\n'
                 '  </main>') % (DESC, '\n'.join(cards), '\n'.join(items))
    page = re.sub(r'  <main class="page-main">.*?</main>', lambda m: main_html, page, count=1, flags=re.S)
    # the Overviews page's script, which builds it from the article, is not needed
    page = re.sub(r'  <script>\n    // built from the article.*?</script>\n\n', '', page, count=1, flags=re.S)
    page = page.replace('data-start=".ov-top"', 'data-start=".dg-top"').replace('data-show-after=".ov-top"', 'data-show-after=".dg-top"')
    page = page.replace('data-search-scope=".ov-sections" data-hide-until=".ov-top"', 'data-search-scope=".dg-grid" data-hide-until=".dg-top"')
    open('diagram/index.html', 'w', encoding='utf-8').write(page)
    print('diagram/index.html: %d diagrams' % len(ORDER))


if __name__ == '__main__':
    main()
