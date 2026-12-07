#!/usr/bin/env node
// Render the article as article.pdf, the file the PDF icon on the Article
// page downloads.
//
// Usage (from the repository root): node tools/make-pdf.js
// Needs Playwright (NODE_PATH=$(npm root -g) where it is installed globally)
// and a Chromium (PLAYWRIGHT_BROWSERS_PATH, or CHROMIUM=/path/to/chromium).
//
// The article's header and sections are lifted out of index.html into a
// plain document set for print: one column, the site's typefaces, no bands,
// buttons or menus, the site's name and page numbers in the margins. Run it again whenever the
// article changes (after each import from the doc: tools/doc-import.py).
const path = require('path');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..');
const OUT = path.join(ROOT, 'article.pdf');

const CSS = `
  @font-face { font-family: 'ET Bembo'; src: url('fonts/ETBembo-RomanOSF.woff2') format('woff2'); font-weight: 400; font-style: normal; }
  @font-face { font-family: 'ET Bembo'; src: url('fonts/ETBembo-SemiBoldOSF.woff2') format('woff2'); font-weight: 600; font-style: normal; }
  @font-face { font-family: 'ET Bembo'; src: url('fonts/et-book-bold-line-figures.woff') format('woff'); font-weight: 700; font-style: normal; }
  @font-face { font-family: 'ET Bembo'; src: url('fonts/ETBembo-DisplayItalic.woff2') format('woff2'); font-weight: 400; font-style: italic; }
  /* the site's name and page numbers in the page margins, in IBM Plex as
     on the site; on the first page its name in the top right corner too */
  @page {
    size: A4;
    margin: 24mm 24mm 22mm;
    @bottom-left { content: 'world-system dynamics'; font-family: 'IBM Plex Sans', sans-serif; font-size: 8pt; color: #1a3a9c; vertical-align: middle; }
    @bottom-right { content: counter(page); font-family: 'IBM Plex Sans', sans-serif; font-size: 8pt; color: #777; vertical-align: middle; }
  }
  @page :first {
    @top-right { content: 'World-System\\A Dynamics'; white-space: pre; font-family: 'IBM Plex Sans', sans-serif; font-weight: 500; font-size: 10pt; line-height: 1.15; letter-spacing: 0.06em; text-transform: uppercase; text-align: right; vertical-align: bottom; padding-bottom: 2mm; color: #000; }
  }
  html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
  body { margin: 0; font-family: 'ET Bembo', Georgia, serif; font-size: 13.5pt; line-height: 1.42; color: #000; }
  a { color: #1a3a9c; text-decoration: none; }
  .amp { font-style: normal; }
  /* the title on a page of its own, a little below the middle */
  .title-page { padding-top: 92mm; break-after: page; }
  /* set as on the site, in proportion: the author in grey IBM Plex, the
     title in Inter Bold (its second line the width of the text), the
     subtitle in semibold ET Bembo */
  .author { margin: 0 0 18pt; font-family: 'IBM Plex Sans', sans-serif; font-size: 10pt; color: #8c8c8c; }
  .author a { color: inherit; }
  h1 { margin: 0 0 14pt; font-family: 'Inter', sans-serif; font-weight: 700; letter-spacing: -0.02em; font-size: 29pt; line-height: 1.08; }
  h1 .title-line { display: block; white-space: nowrap; }
  h1 .title-wrap { white-space: normal; }
  .subtitle { margin: 0; font-weight: 600; font-size: 14.5pt; line-height: 1.3; }
  section { margin: 0 0 8pt; }
  h2 { margin: 28pt 0 9pt; font-size: 20pt; font-weight: 600; line-height: 1.2; break-after: avoid; }
  h3 { margin: 20pt 0 7pt; font-size: 15.5pt; font-weight: 600; font-style: italic; break-after: avoid; }
  h4, h5 { margin: 16pt 0 5pt; font-size: 13.5pt; font-weight: 600; break-after: avoid; }
  p { margin: 0 0 9pt; orphans: 3; widows: 3; }
  /* the sections in the site's band (the Overview, then Basis and Contents
     together) on pages of their own in its midnight blue, edge to edge,
     their text centred on the page */
  @page band { margin: 0; background: #0d1330; @bottom-left { content: none; } @bottom-right { content: none; } }
  .band-page {
    page: band; break-before: page; break-inside: avoid;
    box-sizing: border-box; min-height: 296.5mm; padding: 24mm;
    display: flex; flex-direction: column; justify-content: center;
    background: #0d1330; color: #fbf6ec;
  }
  .band-page a { color: #8ab4f8; }
  .band-page section + section { margin-top: 26pt; }
  .band-page h2 { margin-top: 0; }
  .band-page section > :last-child { margin-bottom: 0; }
  /* the darker band of the site (Basis): edge to edge across its page, in
     the darker shade of the midnight blue */
  .band-page section.band-alt { margin: 0 -24mm; padding: 16mm 24mm; background: #0a0f26; }
  /* first on its page, it runs up to the top edge: the top of the page, not
     a band across it, and what follows sits below it rather than centred */
  .band-page:has(> section.band-alt:first-child) { justify-content: flex-start; }
  .band-page > section.band-alt:first-child { margin-top: -24mm; padding-top: 30mm; padding-bottom: 20mm; }
  .band-page section.band-alt + section { margin-top: 38pt; }
  /* the article proper starts on a page of its own */
  .article-start { break-before: page; }
  .article-start > h2:first-child { margin-top: 0; }
  .overview-keywords { margin-top: 26pt; font-family: 'IBM Plex Sans', sans-serif; font-size: 9pt; letter-spacing: 0.02em; }
  ul { margin: 6pt 0 10pt; padding: 0; list-style: none; }
  li { margin: 0 0 4pt; padding-left: 1.3em; text-indent: -1.3em; }
  .live-list > li::before { content: '\\2014\\00a0\\00a0'; }
  .live-sub { margin: 4pt 0 0; }
  .live-sub li::before { content: '\\25CB\\00a0\\00a0'; font-size: 0.75em; vertical-align: 0.1em; }
  #contents .live-list:not(.live-sub) { font-family: 'IBM Plex Sans', sans-serif; font-size: 10.5pt; }
  #contents .live-sub { font-size: 9pt; }
  /* each diagram on a page of its own, black edge to edge, the diagram in
     its dark theme (as in the article, where they are dark by default),
     centred on the page */
  @page diagram { margin: 0; background: #000; @bottom-left { content: none; } @bottom-right { content: none; } }
  .article-figure {
    page: diagram; break-before: page; break-after: page; break-inside: avoid;
    box-sizing: border-box; min-height: 296.5mm; margin: 0; padding: 20mm 18mm;
    display: flex; flex-direction: column; justify-content: center;
    background: #000; color: #fff;
    --canvas-bg: #000; --canvas-ink: #fff;
  }
  /* drawn by assets/diagrams.js, set a little small to fit the page */
  .article-figure .wsd { zoom: 0.78; }
  /* the paragraphs set with a diagram (Four Worlds), in its type */
  .article-figure .diagram-text { margin-top: 14pt; font-family: 'Inter Tight', 'Inter', sans-serif; font-size: 9.5pt; line-height: 1.45; color: rgba(255, 255, 255, 0.82); }
  .article-figure .diagram-text p { margin: 0 0 7pt; }
  .article-figure .world-a { color: #e8604d; } .article-figure .world-bc { color: #e9ac3f; } .article-figure .world-d { color: #55b877; }
  .article-figure .diagram-more { display: none; }
  .block-quote { margin: 12pt 0 12pt 1.2em; padding-left: 0.9em; border-left: 0.75pt solid #999; }
  .block-quote p { font-size: 0.9em; line-height: 1.35; }
  .label-list > li::before { content: '\\2014\\00a0\\00a0'; }
  .world-a { color: #c8402f; } .world-bc { color: #b87c12; } .world-d { color: #3a8f55; }
  sup.note-ref { font-family: 'IBM Plex Sans', sans-serif; font-size: 0.55em; line-height: 0; color: #1a3a9c; }
  .endnotes { break-before: page; }
  .endnotes ol { margin: 0; padding-left: 1.6em; font-size: 10.5pt; line-height: 1.4; }
  .endnotes li { padding: 0; text-indent: 0; margin: 0 0 6pt; }
  hr { border: 0; border-top: 0.75pt solid #999; margin: 16pt 0; }
`;

(async () => {
  const exe = process.env.CHROMIUM || (process.env.PLAYWRIGHT_BROWSERS_PATH ? path.join(process.env.PLAYWRIGHT_BROWSERS_PATH, 'chromium') : undefined);
  const browser = await chromium.launch(exe ? { executablePath: exe } : {});
  const page = await browser.newPage();
  // read the article out of the page as it is written, before any script runs
  await page.goto('file://' + path.join(ROOT, 'index.html'), { waitUntil: 'domcontentloaded' });
  const parts = await page.evaluate(() => {
    const q = (s) => document.querySelector(s);
    const body = q('.article-body').cloneNode(true);
    body.querySelectorAll('button, .sidenote-label, .fig-dark').forEach((n) => n.remove());
    // the sidenotes become endnotes: a number in the text, the notes at the end
    const notes = [];
    body.querySelectorAll('.sidenote').forEach((note) => {
      notes.push(note.innerHTML);
      note.remove();
    });
    body.querySelectorAll('.sidenote-ref').forEach((ref, i) => {
      const sup = document.createElement('sup');
      sup.className = 'note-ref';
      sup.textContent = i + 1;
      ref.replaceWith(sup);
    });
    // the diagrams without their links to their pages (they are drawn again
    // in the PDF's page, by their own script)
    body.querySelectorAll('.diagram-more, .see-diagram, [data-wordcount]').forEach((n) => n.remove());
    // the diagrams in their dark theme, on black pages of their own
    body.querySelectorAll('[data-theme]').forEach((n) => n.removeAttribute('data-theme'));
    body.querySelectorAll('.article-figure').forEach((n) => n.setAttribute('data-theme', 'dark'));
    // headings lose their self-links, keeping their text
    body.querySelectorAll('.heading-link').forEach((a) => a.replaceWith(...a.childNodes));
    const sections = Array.from(body.children);
    // the Introduction runs over several pages: no band page; the article
    // starts straight after the title page
    const n = 0;
    const html = (els) => els.map((e) => e.outerHTML).join('\n');
    const title = q('.article-title').cloneNode(true);
    title.querySelectorAll('.heading-link').forEach((a) => a.replaceWith(...a.childNodes));
    return {
      author: q('.article-author').innerHTML,
      title: title.innerHTML,
      titleText: q('.article-title').textContent.replace(/\s+/g, ' ').trim(),
      subtitle: q('.article-subtitle').innerHTML,
      // the Overview on one page, the sections after it in the band on another
      bandPages: n ? [html(sections.slice(0, 1))].concat(n > 1 ? [html(sections.slice(1, n))] : []) : [],
      rest: html(sections.slice(n)) + (notes.length ? '<section class="endnotes"><h2>Endnotes</h2><ol>' + notes.map((h) => '<li>' + h + '</li>').join('') + '</ol></section>' : ''),
    };
  });
  const doc = '<!doctype html><html><head><meta charset="utf-8"><base href="file://' + ROOT + '/">' +
    '<title>' + parts.titleText + '</title>' +
    '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=Inter:wght@700&family=Inter+Tight:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">' +
    '<link href="assets/diagrams.css" rel="stylesheet">' +
    '<style>' + CSS + '</style></head><body>' +
    '<div class="title-page"><p class="author">' + parts.author + '</p><h1>' + parts.title + '</h1><p class="subtitle">' + parts.subtitle + '</p></div>' +
    parts.bandPages.map((h) => '<div class="band-page">' + h + '</div>').join('') +
    parts.rest.replace('<section', '<section class="article-start"') +
    '<script src="assets/diagrams.js"></script></body></html>';
  await page.setContent(doc, { waitUntil: 'load', timeout: 20000 }).catch(() => page.setContent(doc, { waitUntil: 'domcontentloaded' }));
  // the margins' type is not in the page itself, so load it by name
  await page.waitForFunction(() => document.querySelectorAll('[data-diagram]:not([data-ready])').length === 0);
  await page.evaluate(() => Promise.all(['400 15px "Inter Tight"', '600 15px "Inter Tight"', '400 8pt "IBM Plex Sans"', '500 10pt "IBM Plex Sans"', '700 29pt "Inter"'].map((f) => document.fonts.load(f))).then(() => document.fonts.ready));
  await page.pdf({
    path: OUT,
    format: 'A4',
    preferCSSPageSize: true,
    printBackground: true,
  });
  await browser.close();
  console.log('Wrote ' + path.relative(ROOT, OUT));
})().catch((e) => { console.error(e); process.exit(1); });
