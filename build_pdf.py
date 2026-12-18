"""Build Aether.pdf from Aether.rst.

Run with:  uv run --no-project --with docutils --with weasyprint python build_pdf.py
"""
import pathlib

from docutils.core import publish_string
from weasyprint import HTML

here = pathlib.Path(__file__).resolve().parent
html = publish_string(
    (here / "Aether.rst").read_text(encoding="utf-8"),
    source_path=str(here / "Aether.rst"),
    writer_name="html5",
    settings_overrides={
        "stylesheet_path": str(here / "pdf.css"),
        "embed_stylesheet": True,
        "report_level": 2,
        "halt_level": 2,
    },
)
HTML(string=html.decode("utf-8"), base_url=str(here) + "/").write_pdf(here / "Aether.pdf")
print("wrote", here / "Aether.pdf")
