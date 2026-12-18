"""Build the Aether agent skill from the tagged parts of Aether.rst.

Content between ``.. agent-start`` and ``.. agent-end`` comments is converted
to Markdown and written to skill/aether-schematic-style/SKILL.md. Every image
that content references is copied alongside it, with SVGs rendered to PNG so
agents can view them.

Run with:  uv run --no-project --with docutils --with cairosvg python build_skill.py
"""
import pathlib
import re
import shutil

import cairosvg
from docutils import nodes
from docutils.core import publish_doctree

HERE = pathlib.Path(__file__).resolve().parent
SKILL_DIR = HERE / "skill" / "aether-schematic-style"

HEADER = """\
---
name: aether-schematic-style
description: Tom Merry's Aether schematic style guide. Use when drawing, generating, laying out or reviewing electronic schematics (KiCad, Altium or any other tool), including symbol choice, net and power naming, designators, signal flow, compartments, notes and review checklists.
---

# Aether Schematic Style Guide

Apply these rules when creating or editing a schematic, and use them as the
standard when reviewing one. When reviewing, cite the section name for each
finding, describe the problem, and suggest the fix. The final section is a
checklist to work through before handing a schematic over.

Images referenced below are in the `images/` folder next to this file. In the
Examples section, a green border marks a good example and a red border marks a
bad one.
"""


class Converter:
    def __init__(self):
        self.out = []
        self.including = False
        self.pending = []          # section titles waiting for their first content
        self.images = []

    # ---- inline -------------------------------------------------------
    def inline(self, node):
        if isinstance(node, nodes.Text):
            return node.astext().replace("\n", " ")
        if isinstance(node, (nodes.generated, nodes.target, nodes.substitution_definition,
                             nodes.system_message)):
            return ""
        inner = "".join(self.inline(c) for c in node.children)
        if isinstance(node, nodes.strong):
            return f"**{inner}**"
        if isinstance(node, nodes.emphasis):
            return f"*{inner}*"
        if isinstance(node, nodes.literal):
            return f"`{node.astext()}`"
        if isinstance(node, nodes.reference):
            if node.get("refuri"):
                return f"[{inner}]({node['refuri']})"
            return f"*{inner}*"  # internal cross-reference: keep the section name
        return inner

    def para(self, node):
        return re.sub(r" +", " ", "".join(self.inline(c) for c in node.children)).strip()

    # ---- blocks -------------------------------------------------------
    def emit(self, text):
        for depth, title in self.pending:
            self.out.append(f"{'#' * depth} {title}\n")
        self.pending = []
        self.out.append(text + "\n")

    def list_block(self, node, indent=0):
        lines = []
        for i, item in enumerate(node.children, 1):
            marker = f"{i}." if isinstance(node, nodes.enumerated_list) else "-"
            first = True
            for child in item.children:
                if isinstance(child, (nodes.bullet_list, nodes.enumerated_list)):
                    lines.append(self.list_block(child, indent + 2))
                    continue
                text = self.para(child)
                if first:
                    if text.startswith("☐"):
                        text = "[ ] " + text[1:].lstrip()
                    lines.append(f"{' ' * indent}{marker} {text}")
                    first = False
                else:
                    lines.append(f"{' ' * (indent + 2)}{text}")
        return "\n".join(lines)

    def table(self, node):
        lines = []
        title = node.next_node(nodes.title)
        if title is not None:
            lines.append(f"**{self.para(title)}**\n")
        rows = [
            [self.para(e.next_node(nodes.paragraph)) if e.next_node(nodes.paragraph) else "" for e in row.children]
            for row in node.findall(nodes.row)
        ]
        header, body = rows[0], rows[1:]
        lines.append("| " + " | ".join(header) + " |")
        lines.append("|" + "|".join("---" for _ in header) + "|")
        lines += ["| " + " | ".join(r) + " |" for r in body]
        return "\n".join(lines)

    def figure(self, node):
        img = node.next_node(nodes.image)
        src = pathlib.Path(img["uri"])
        self.images.append(src)
        dest = f"images/{src.stem}.png"
        cap = node.next_node(nodes.caption)
        text = f"![{img.get('alt', '')}]({dest})"
        if cap is not None:
            text += f"\n\nFigure: {self.para(cap)}"
        return text

    def block(self, node, depth):
        if isinstance(node, nodes.comment):
            marker = node.astext().strip()
            if marker == "agent-start":
                self.including = True
            elif marker == "agent-end":
                self.including = False
            return
        if isinstance(node, nodes.section):
            title = self.para(node.next_node(nodes.title))
            self.pending.append((depth, title))
            for child in node.children[1:]:
                self.block(child, depth + 1)
            self.pending = [p for p in self.pending if p[0] < depth]
            return
        if isinstance(node, nodes.system_message) or not self.including:
            return
        if isinstance(node, nodes.paragraph):
            self.emit(self.para(node))
        elif isinstance(node, (nodes.bullet_list, nodes.enumerated_list)):
            self.emit(self.list_block(node))
        elif isinstance(node, nodes.table):
            self.emit(self.table(node))
        elif isinstance(node, nodes.figure):
            self.emit(self.figure(node))
        elif isinstance(node, (nodes.target, nodes.substitution_definition, nodes.topic,
                               nodes.decoration, nodes.docinfo, nodes.pending,
                               nodes.system_message)):
            return
        else:
            raise SystemExit(f"unhandled node in agent content: {node.tagname}")


def main():
    doctree = publish_doctree(
        (HERE / "Aether.rst").read_text(encoding="utf-8"),
        source_path=str(HERE / "Aether.rst"),
        settings_overrides={"report_level": 2, "halt_level": 2},
    )
    conv = Converter()
    for child in doctree.children:
        if not isinstance(child, (nodes.title, nodes.subtitle)):
            conv.block(child, 2)

    if SKILL_DIR.exists():
        shutil.rmtree(SKILL_DIR)
    (SKILL_DIR / "images").mkdir(parents=True)
    (SKILL_DIR / "SKILL.md").write_text(HEADER + "\n" + "\n".join(conv.out), encoding="utf-8")

    for src in dict.fromkeys(conv.images):
        dest = SKILL_DIR / "images" / f"{src.stem}.png"
        if src.suffix == ".svg":
            cairosvg.svg2png(url=str(HERE / src), write_to=str(dest), scale=2)
        else:
            shutil.copy(HERE / src, dest)
    print(f"wrote {SKILL_DIR / 'SKILL.md'} with {len(set(conv.images))} images")


if __name__ == "__main__":
    main()
