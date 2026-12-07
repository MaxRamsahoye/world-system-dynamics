# Diagrams – The Capitalist Self-Destruction Hypothesis

- `png/`, `svg/` – the nine chapter diagrams (PNG at 3× resolution; SVG with Inter Tight embedded)
- `scripts/` – Python scripts that generate them (`common.py` holds shared colours, text wrapping and export)
- `four-worlds/` – the Four Possible World-Systems diagram in all versions (simple, tinted, tinted-mono, dark), with scripts

## Regenerating

Requirements: Python 3 with Pillow, `rsvg-convert` (librsvg), and the Inter Tight variable font.

The scripts expect the font at `/root/.fonts/InterTight.ttf`. Change that path in `scripts/common.py` (and in the four-worlds scripts) to wherever Inter Tight is installed, then run e.g.

    cd scripts && python3 transition.py

Each script writes `<name>.svg` and `<name>.png` to the current folder.

| Script | Diagram |
|---|---|
| typology.py | A Typology of Existential Risk |
| shifts.py | Three Perspective-Shifts |
| anatomy.py | Anatomy of the Capitalist World-System |
| phases.py | Five Phases of the Capitalist World-System |
| coupled.py | Coupled Races in World A |
| hypothesis.py | The CWS Self-Destruction Hypothesis |
| fermi.py | Two Solutions to the Fermi Paradox |
| objections.py | Objections and Replies |
| transition.py | Transition Risk |
