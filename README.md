# world-system-dynamics
https://maxramsahoye.github.io/world-system-dynamics/

## Updating the site

From the repository root:

- `python3 tools/doc-import.py <Google Doc export>.html` — rebuilds the article (index.html) from the Doc: text, sidenotes, and the diagrams in the places the Doc sets them.
- `python3 tools/make-diagram-page.py` — rebuilds the Diagrams index (diagram/) and each diagram's own page (diagram/&lt;name&gt;/).
- `node tools/make-pdf.js` — rebuilds article.pdf.

The diagrams are drawn on the page, not images: `assets/diagrams.js` (their content, layout and interactions) and `assets/diagrams.css` (their style, in the theme's colours). The original SVG/PNG masters they were redrawn from are kept in `tools/diagrams`.
