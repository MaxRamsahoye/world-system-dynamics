#!/usr/bin/env python3
"""Rebuild the article (index.html) from the Google Doc, saved as a web page.

Usage: python3 tools/doc-import.py doc.html
       (File > Download > Web page (.html, zipped): the .html inside)

Only the article is replaced: the title, subtitle and author in the
article header, and every section of the article body. Everything else in
index.html (styles, scripts, menus, footer) is left as it is.

How the doc becomes the site:
- the title is split at its colon: before it the title on two lines, after it
  a third, wrapping; the subtitle is SUBTITLE
- the sections before the first Heading 1 become the Introduction, the
  article's opening band, each of them a subsection of it
- a Heading 1 starts a section, a Heading 2 a subsection, a Heading 3 a
  sub-subsection; "Objections", set large in the doc as a paragraph, starts
  a section of its own; headings drop the doc's bold and italics
- the doc's footnotes become sidenotes, beside the text on a wide screen and
  gathered as endnotes on a narrow one
- links lose Google's redirect and open in a new tab
- the indented paragraphs become quotations; the paragraphs and list items
  that open with a bold label become a labelled list
- the doc's red, amber and green worlds keep their colours (the diagrams')
- the doc's images are diagrams of tools/diagrams; each is set where the doc
  has it, in its light and dark versions, linking to the Diagrams page (the
  diagrams the doc does not show are on the Diagrams page only)
"""
import html
import re
import sys
from html.parser import HTMLParser

ARTICLE = 'index.html'

ARROW = ('<svg viewBox="0 0 28 28" fill="none" stroke="currentColor" stroke-width="1" stroke-linejoin="round">\n'
         '                <polygon points="14,19.469 21.031,8.531 14,11.813 6.969,8.531"/>\n'
         '              </svg>')

# the doc's character styles: italic, bold, and the worlds' colours
ITALIC = {'c10', 'c5', 'c8'}
BOLD = {'c19'}
COLOUR = {'c60': 'world-a', 'c51': 'world-bc', 'c61': 'world-d'}

# the doc's images, by file, and the diagrams they are. The article shows
# these and only these, each where the doc has it.
IMAGES = {'image2.png': 'typology-existential-risk', 'image4.png': 'four-worlds',
          'image1.png': 'transition-risk', 'image5.png': 'hypothesis-chain',
          'image3.png': 'fermi-two-solutions'}

# the diagrams to place (None: where the doc has its image; otherwise after
# the paragraph that begins with the words given)
FIGURES = {name: None for name in IMAGES.values()}

# diagrams not set in the article, only linked to, from above the heading of
# the section the Doc places them in
LINK_ONLY = {'hypothesis-chain'}

# the paragraphs straight after a diagram that belong to it (on the diagram
# rather than in the argument): set within its figure, in its type
FIGURE_TEXT = {'four-worlds': 2}

# the subsections of the Introduction set on a band of colour
BANDED = {'overview'}

# notes the site sets elsewhere than the doc: the text before the note's
# mark in the doc, and the text it goes after instead (in the same section)
MOVE_NOTES = []

# notes the site leaves out (by how they begin): their substance is in the
# text instead (Precedent, below)
DROP_NOTES = ['A techno-determinist variation']

# a subsection the site adds after the Overview, in the same band: the
# hypothesis's precedents (the first from a note of the doc's, dropped above)
PRECEDENT = (
    'The hypothesis has two precedents. The first is a '
    '<em>techno-determinist</em> variation of the <em>Technological Self-Destruction Hypothesis</em>: Garrett asks '
    '<a href="https://arxiv.org/abs/2405.00042" target="_blank" rel="noopener"><em>Is Artificial Intelligence the '
    'great filter that makes advanced technical civilisations rare in the universe?</em></a> (2024), locating the filter in AI '
    'itself. The second is Sears’ '
    '<a href="https://www.tandfonline.com/doi/full/10.1080/02604027.2020.1819116" target="_blank" rel="noopener">'
    '<em>Anarchy, Technology, and the Self-Destruction Hypothesis</em></a> (2020), which locates it in the political '
    'structure within which technology develops: the ‘anarchy-technology dilemma’ of an interstate system without an '
    'overarching authority. Its historical precursor is <em>Posadism</em>: in 1968 J. Posadas argued that any '
    'civilisation advanced enough to cross interstellar space must already have passed beyond capitalism to '
    'socialism. On Earth, by contrast, he held a nuclear war between capitalism and the workers’ states to be '
    'inevitable, and welcomed it, as clearing the way for socialism to be built from its ruins.')
ADDED_AFTER = {'overview': [('h', (3, 'precedent', 'Precedent')), ('p', PRECEDENT)]}
# headings that carry on the band before them rather than closing it
BAND_KEEP = {'precedent'}

# the subtitle, the site's own (the Doc's subtitle joins the title)
SUBTITLE = ('A complex sociological solution to the <em>Fermi Paradox</em> drawing on <em>world-systems theory</em>, '
            'critical political economy and science &amp; technology studies.')

# the diagrams' sizes and titles, for the figures' dimensions and alt text
DIAGRAM_SVG = {
    'four-worlds': 'tools/diagrams/four-worlds/svg/four-worlds-tinted.svg',
}

# short addresses and contents-menu labels for the sections
SECTIONS = {
    'The (Capitalist) World-System: Analysis of the AI Race': ('world-system', 'The World-System'),
    'Four Possible World-Systems: Modal Thought Experiment': ('four-worlds', 'Four World-Systems'),
    'Implications: From World A to World D': ('implications', 'Implications'),
    'The Capitalist World-System Self-Destruction Hypothesis': ('hypothesis', 'The Hypothesis'),
}

# paragraphs of the doc left out: an unfinished line
SKIP = {'2. Furthermore,'}


def diagram_info(name):
    path = DIAGRAM_SVG.get(name, 'tools/diagrams/svg/%s.svg' % name)
    s = re.sub(r'base64,[^)]*\)', '', open(path, encoding='utf-8').read())
    texts = [html.unescape(re.sub(r'<[^>]+>', '', t)) for t in re.findall(r'<text[^>]*>(.*?)</text>', s, re.S)]
    return texts[0].strip(), texts[1].strip()


def slug(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower().replace('&', ' ')).strip('-') or 'section'


def text_of(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', h))).strip()


def unredirect(href):
    m = re.match(r'https://www\.google\.com/url\?q=([^&]+)', href)
    if m:
        from urllib.parse import unquote
        return unquote(m.group(1))
    return href


class Doc(HTMLParser):
    """The doc as a list of blocks: (kind, classes, inline html, images)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks, self.cur, self.stack, self.notes = [], None, [], {}
        self.in_note = None
        self.link = None
        self.ref = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = set((a.get('class') or '').split())
        if tag in ('p', 'li', 'h1', 'h2', 'h3', 'h4'):
            self.cur = {'t': tag, 'cls': cls, 'h': [], 'img': []}
            return
        if self.cur is None:
            return
        if tag == 'span':
            self.stack.append(cls)
        elif tag == 'img':
            self.cur['img'].append(a.get('src', '').split('/')[-1])
        elif tag == 'a':
            href = a.get('href', '')
            if href.startswith('#ftnt_ref'):        # the number before a footnote
                self.in_note = href[len('#ftnt_ref'):]
                self.link = 'skip'
            elif href.startswith('#ftnt'):          # a footnote's mark in the text
                self.ref = href[len('#ftnt'):]
                self.link = 'skip'
            else:
                url = html.escape(unredirect(href))
                self.cur['h'].append('<a href="%s" target="_blank" rel="noopener">' % url)
                self.link = 'open'

    def handle_endtag(self, tag):
        if tag == 'span' and self.stack:
            self.stack.pop()
        elif tag == 'a' and self.cur is not None:
            if self.link == 'open':
                self.cur['h'].append('</a>')
            elif self.ref:
                self.cur['h'].append('\x00NOTE%s\x00' % self.ref)
                self.ref = None
            self.link = None
        elif tag in ('p', 'li', 'h1', 'h2', 'h3', 'h4') and self.cur is not None:
            b = self.cur
            b['h'] = re.sub(r'\s+', ' ', ''.join(b['h'])).replace('</em><em>', '').replace('</strong><strong>', '')
            if self.in_note:
                self.notes.setdefault(self.in_note, []).append(b['h'].strip())
            else:
                self.blocks.append(b)
            self.cur = None
            self.stack = []

    def handle_data(self, data):
        if self.cur is None or self.link == 'skip':
            return
        cls = set().union(*self.stack) if self.stack else set()
        t = html.escape(data, quote=False)
        if not data.strip():
            self.cur['h'].append(t)
            return
        if cls & ITALIC:
            t = '<em>%s</em>' % t
        if cls & BOLD:
            t = '<strong>%s</strong>' % t
        for c, name in COLOUR.items():
            if c in cls:
                t = '<span class="%s">%s</span>' % (name, t)
        self.cur['h'].append(t)


def tidy(h):
    h = h.strip()
    # spaces and punctuation outside the emphasis
    for tag in ('em', 'strong'):
        h = re.sub(r'<%s>(\s+)' % tag, r'\1<%s>' % tag, h)
        h = re.sub(r'(\s+)</%s>' % tag, r'</%s>\1' % tag, h)
        h = h.replace('<%s></%s>' % (tag, tag), '')
    return h.strip()


def main(path):
    doc = Doc()
    doc.feed(open(path, encoding='utf-8').read())
    notes = {k: tidy(' '.join(v)) for k, v in doc.notes.items()}
    blocks = doc.blocks

    title = subtitle = None
    sections = []          # {id, title, items: [(kind, value)]}
    used = set()
    intro = {'id': 'introduction', 'title': 'Introduction', 'items': []}
    sections.append(intro)
    used.add('introduction')
    seen_h1 = False
    note_order = []

    def uid(t):
        sid, n = slug(t), 2
        base = sid
        while sid in used:
            sid, n = '%s-%d' % (base, n), n + 1
        used.add(sid)
        return sid

    def figure(name):
        sections[-1]['items'].append(('fig', name))
        FIGURES.pop(name, None)

    for b in blocks:
        t, h = b['t'], tidy(b['h'])
        # the doc speaks of a chapter: on the site it is a research article,
        # and its heading is the Overview (#overview; the Introduction is
        # #introduction)
        if h == 'Chapter':
            h = 'Overview'
        h = h.replace('In this chapter,', 'In this research article,')
        txt = text_of(h.replace('\x00', ' '))
        if t == 'p' and 'title' in b['cls']:
            title = txt
            continue
        if title and txt.startswith('By ') and not sections[0]['items']:
            continue
        for img in b['img']:
            if IMAGES.get(img) in FIGURES:
                figure(IMAGES[img])
        if not txt or txt in SKIP:
            continue
        if t == 'h1' and txt == 'Endnotes':
            break
        if t == 'h1' or (t == 'p' and txt == 'Objections'):
            seen_h1 = True
            sid, toc = SECTIONS.get(txt, (None, None))
            sections.append({'id': uid(sid or txt), 'title': txt, 'toc': toc, 'items': []})
            continue
        if t in ('h2', 'h3', 'h4') and len(txt) < 140:
            level = {'h2': 3, 'h3': 4, 'h4': 5}[t]
            # addressed by the words before a colon, without a number
            short = re.sub(r'^\d+\.\s*', '', txt.split(':')[0])
            sections[-1]['items'].append(('h', (level, uid(short), txt)))
            continue
        kind = 'p'
        if t == 'li' or re.match(r'<strong>[^<]{2,80}</strong>\s', h + ' ') and t == 'p' and not h.startswith('<strong>1.'):
            kind = 'label' if h.startswith('<strong>') else 'li'
        elif 'c21' in b['cls']:
            kind = 'quote'
        sections[-1]['items'].append((kind, h))
        for name, start in list(FIGURES.items()):
            if start and txt.startswith(start):
                figure(name)

    if FIGURES:
        sys.exit('Diagrams not placed: ' + ', '.join(FIGURES))

    # notes moved from where the doc has them: (the text just before the
    # mark, the text the mark goes after, later in the same section)
    for before, after in MOVE_NOTES:
        for sec in sections:
            items = sec['items']
            src = next((i for i, (k, v) in enumerate(items) if isinstance(v, str) and re.search(re.escape(before) + r'\x00NOTE\d+\x00', v)), None)
            if src is None:
                continue
            mark = re.search(re.escape(before) + r'(\x00NOTE\d+\x00)', items[src][1]).group(1)
            dst = next((i for i in range(src, len(items)) if isinstance(items[i][1], str) and after in items[i][1].replace(mark, '')), None)
            if dst is None:
                sys.exit('Note not moved: no %r after %r' % (after, before))
            k, v = items[src]
            items[src] = (k, v.replace(before + mark, before, 1))
            k, v = items[dst]
            items[dst] = (k, v.replace(after, after + mark, 1))
            break
        else:
            sys.exit('Note not moved: no note after %r' % before)

    # notes dropped
    for start in DROP_NOTES:
        keys = [k for k, v in notes.items() if re.sub(r'<[^>]+>', '', v).strip().startswith(start)]
        if not keys:
            sys.exit('Note not dropped: none begins %r' % start)
        for sec in sections:
            sec['items'] = [(k, v.replace('\x00NOTE%s\x00' % keys[0], '') if isinstance(v, str) else v) for k, v in sec['items']]

    # subsections added: after the last item of the subsection named
    for after, added in ADDED_AFTER.items():
        for sec in sections:
            items = sec['items']
            at = next((i for i, (k, v) in enumerate(items) if k == 'h' and v[1] == after), None)
            if at is None:
                continue
            end = next((i for i in range(at + 1, len(items)) if items[i][0] in ('h', 'fig')), len(items))
            sec['items'] = items[:end] + added + items[end:]
            used.add(added[0][1][1])
            break
        else:
            sys.exit('Not added: no subsection %r' % after)

    # the footnote marks: a sidenote at each, numbered in order
    def notes_in(h):
        def rep(m):
            k = m.group(1)
            note_order.append(k)
            n = len(note_order)
            body = notes.get(k, '')
            body = re.sub(r'^\s*', '', body)
            return ('<a class="sidenote-ref" id="ref-%d" href="#note-%d" aria-label="Note %d"></a>'
                    '<span class="sidenote" id="note-%d" role="note"><a class="sidenote-label" href="#ref-%d" '
                    'aria-label="Back to note %d in the text"></a>%s</span>') % (n, n, n, n, n, n, body)
        return re.sub(r'\x00NOTE(\d+)\x00', rep, h)

    I = ' ' * 14
    out = []
    for i, s in enumerate(sections):
        nxt = sections[i + 1]['id'] if i + 1 < len(sections) else None
        out.append('            <section id="%s">' % s['id'])
        if s['id'] == 'introduction' and nxt:
            out.append(I + '<button class="next-screen next-screen-overview" type="button" data-target="%s" aria-label="Continue to the next section">' % nxt)
            out.append('                ' + ARROW)
            out.append(I + '</button>')
            out.append('')
        toc = ' data-toc="%s"' % html.escape(s['toc']) if s.get('toc') else ''
        for name in [v for k, v in s['items'] if k == 'fig' and v in LINK_ONLY]:
            # (the figure's id, so the diagram's page can link back here)
            out.append(I + '<p class="see-diagram" id="figure-%s"><a href="diagram/%s/">See diagram</a></p>' % (name, name))
        out.append(I + '<h2%s><a class="heading-link" href="#%s">%s</a></h2>' % (toc, s['id'], html.escape(s['title'], quote=False)))
        items, j = s['items'], 0
        band = [False]

        def close_band():
            if band[0]:
                # the article's length at the foot of the band (counted by
                # the page's script)
                out.append('')
                out.append(I + '  <p class="band-wordcount" data-wordcount></p>')
                out.append(I + '</div>')
                band[0] = False
        while j < len(items):
            k, v = items[j]
            out.append('')
            if k == 'h':
                level, sid, ht = v
                if sid not in BAND_KEEP:
                    close_band()
                if sid in BANDED:
                    # this subsection of the Introduction in the band's colour
                    out.append(I + '<div class="in-band chapter-band">')
                    band[0] = True
                out.append(I + '<h%d id="%s"><a class="heading-link" href="#%s">%s</a></h%d>' % (level, sid, sid, html.escape(ht, quote=False), level))
            elif k == 'fig' and v in LINK_ONLY:
                out.pop()  # (its blank line)
                j += 1
                continue
            elif k == 'fig':
                # the diagram itself, drawn by assets/diagrams.js, without
                # its closing paragraphs; its own page has those
                t1, _ = diagram_info(v)
                close_band()
                out.append(I + '<figure class="article-figure diagram-figure" id="figure-%s">' % v)
                out.append(I + '  <div class="wsd" data-diagram="%s" data-compact></div>' % v)
                # the Doc's paragraphs on the diagram itself go with it, in its type
                n_text = FIGURE_TEXT.get(v, 0)
                if n_text:
                    out.append(I + '  <div class="diagram-text">')
                    for _ in range(n_text):
                        j += 1
                        assert items[j][0] == 'p', (v, items[j])
                        out.append(I + '    <p>%s</p>' % notes_in(items[j][1]))
                    out.append(I + '  </div>')
                out.append(I + '  <figcaption class="diagram-more"><a href="diagram/%s/">%s, on its own page</a></figcaption>' % (v, html.escape(t1)))
                out.append(I + '</figure>')
            elif k == 'quote':
                lines = []
                while j < len(items) and items[j][0] == 'quote':
                    lines.append('<p>%s</p>' % notes_in(items[j][1]))
                    j += 1
                out.append(I + '<blockquote class="block-quote">%s</blockquote>' % ''.join(lines))
                continue
            elif k in ('label', 'li'):
                cls = 'dash-list label-list' if k == 'label' else 'dash-list live-list'
                out.append(I + '<ul class="%s">' % cls)
                while j < len(items) and items[j][0] == k:
                    out.append(I + '  <li>%s</li>' % notes_in(items[j][1]))
                    j += 1
                out.append(I + '</ul>')
                continue
            else:
                out.append(I + '<p>%s</p>' % notes_in(v))
            j += 1
        close_band()
        out.append('            </section>')
        out.append('')
    body = '\n'.join(out).rstrip() + '\n'

    site = open(ARTICLE, encoding='utf-8').read()
    start = site.index('<div class="article-body">')
    end = site.rindex('</div>', start, site.index('</article>'))
    site = site[:start] + '<div class="article-body">\n' + body + '          ' + site[end:]

    if title:
        main_t, _, sub = title.partition(':')
        # the title on two lines, broken at the space nearest its middle, then
        # the rest of the Doc's title after its colon, wrapping as it needs
        words = main_t.split()
        cut = min(range(1, len(words)), key=lambda k: abs(len(' '.join(words[:k])) - len(' '.join(words[k:])))) if len(words) > 1 else 1
        parts = [' '.join(p) for p in (words[:cut], words[cut:]) if p]
        if sub.strip():
            parts[-1] += ':'
        lines = ' '.join('<span class="title-line">%s</span>' % html.escape(p, quote=False) for p in parts)
        if sub.strip():
            lines += ' <span class="title-line title-wrap">%s</span>' % html.escape(sub.strip(), quote=False)
        site = re.sub(r'(<h1 class="article-title"><a class="heading-link title-top" href="#">).*?(</a></h1>)',
                      lambda m: m.group(1) + lines + m.group(2),
                      site, count=1, flags=re.S)
    site = re.sub(r'(<p class="article-subtitle">).*?(</p>)',
                  lambda m: m.group(1) + SUBTITLE + m.group(2), site, count=1, flags=re.S)
    open(ARTICLE, 'w', encoding='utf-8').write(site)
    print('%d sections, %d notes: %s' % (len(sections), len(note_order), ', '.join(s['id'] for s in sections)))
    dropped = {k for k, v in notes.items() if any(re.sub(r'<[^>]+>', '', v).strip().startswith(d) for d in DROP_NOTES)}
    missing = set(notes) - set(note_order) - dropped
    if missing:
        print('Footnotes without a mark in the text:', ', '.join(sorted(missing, key=int)))


if __name__ == '__main__':
    main(sys.argv[1])
