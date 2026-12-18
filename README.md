# Aether — Schematic Style Guide

A schematic style guide for modern electronics designs, by Tom Merry.

- **Read it:** [`Aether.pdf`](Aether.pdf) (source: [`Aether.rst`](Aether.rst))
- **Use it with an AI agent:** [`skill/aether-schematic-style/`](skill/aether-schematic-style/) is a Claude agent skill built from the guide. Download `aether-schematic-style.zip` from the [latest release](../../releases/latest) and install it as a skill.

## Building

```sh
# PDF
uv run --no-project --with docutils --with weasyprint python build_pdf.py
# Agent skill
uv run --no-project --with docutils --with cairosvg python build_skill.py
# Figures
python3 tools/figures.py
```

## Licence

© Tom Merry 2026. Licensed under [CC BY-SA 4.0](LICENSE): anyone, including businesses, may use, share and adapt it, commercially or not, with attribution. Shared or adapted versions must use the same licence.

Contributions aren't being accepted; feel free to fork.
