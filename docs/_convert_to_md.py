"""Convert docx and pdf files in the same directory to markdown."""
import os
import re
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
import fitz  # pymupdf


def docx_to_md(path: str) -> str:
    doc = Document(path)
    lines: list[str] = []

    for para in doc.paragraphs:
        style = para.style.name if para.style else ""

        # Heading styles
        if style.startswith("Heading"):
            m = re.search(r"\d+", style)
            level = int(m.group()) if m else 1
            lines.append(f"{'#' * level} {para.text}")
            lines.append("")
            continue

        # List detection
        text = para.text.strip()
        if not text:
            lines.append("")
            continue

        # Check for bullet / numbering via paragraph format
        fmt = para.paragraph_format
        left_indent = fmt.left_indent
        if style.lower().startswith("list") or left_indent is not None:
            lines.append(f"- {text}")
            continue

        # Bold / italic runs
        md_runs: list[str] = []
        for run in para.runs:
            rtext = run.text
            if run.bold and run.italic:
                md_runs.append(f"***{rtext}***")
            elif run.bold:
                md_runs.append(f"**{rtext}**")
            elif run.italic:
                md_runs.append(f"*{rtext}*")
            else:
                md_runs.append(rtext)
        line = "".join(md_runs) if md_runs else text
        lines.append(line)
        lines.append("")

    # Tables
    for table in doc.tables:
        rows = table.rows
        if not rows:
            continue
        # Header row
        headers = [cell.text.strip().replace("\n", " ") for cell in rows[0].cells]
        lines.append("| " + " | ".join(headers) + " |")
        lines.append("| " + " | ".join(["---"] * len(headers)) + " |")
        # Data rows
        for row in rows[1:]:
            cells = [cell.text.strip().replace("\n", " ") for cell in row.cells]
            lines.append("| " + " | ".join(cells) + " |")
        lines.append("")

    return "\n".join(lines).strip() + "\n"


def pdf_to_md(path: str) -> str:
    doc = fitz.open(path)
    lines: list[str] = []

    for page_num, page in enumerate(doc):
        if page_num > 0:
            lines.append("")
            lines.append("---")
            lines.append("")

        # Try structured text blocks first
        blocks = page.get_text("dict", flags=fitz.TEXT_PRESERVE_WHITESPACE)["blocks"]
        for block in blocks:
            if block["type"] == 0:  # text block
                for line in block["lines"]:
                    spans_text: list[str] = []
                    for span in line["spans"]:
                        stext = span["text"].strip()
                        if not stext:
                            continue
                        size = span["size"]
                        flags = span.get("flags", 0)
                        # Heuristic: larger font => heading
                        is_bold = flags & 2**4  # bit 4 = bold
                        if size >= 18:
                            spans_text.append(f"# {stext}")
                        elif size >= 14:
                            spans_text.append(f"## {stext}")
                        elif size >= 12:
                            spans_text.append(f"### {stext}")
                        elif is_bold:
                            spans_text.append(f"**{stext}**")
                        else:
                            spans_text.append(stext)
                    if spans_text:
                        lines.append(" ".join(spans_text))
                lines.append("")
            elif block["type"] == 1:  # image block
                lines.append("<!-- image -->")
                lines.append("")

    return "\n".join(lines).strip() + "\n"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    for fname in os.listdir(script_dir):
        fpath = os.path.join(script_dir, fname)
        if not os.path.isfile(fpath):
            continue
        base, ext = os.path.splitext(fname)
        ext = ext.lower()
        if ext == ".docx":
            print(f"Converting {fname} ...")
            md = docx_to_md(fpath)
            out = os.path.join(script_dir, base + ".md")
            with open(out, "w", encoding="utf-8") as f:
                f.write(md)
            print(f"  -> {base}.md")
        elif ext == ".pdf":
            print(f"Converting {fname} ...")
            md = pdf_to_md(fpath)
            out = os.path.join(script_dir, base + ".md")
            with open(out, "w", encoding="utf-8") as f:
                f.write(md)
            print(f"  -> {base}.md")


if __name__ == "__main__":
    main()
