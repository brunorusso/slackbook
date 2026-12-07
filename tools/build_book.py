#!/usr/bin/env python3
from __future__ import annotations

import argparse
import html
import re
import shutil
import uuid
import zipfile
from pathlib import Path
from typing import Iterable, Sequence

import markdown
from markdown.extensions.toc import slugify

try:
    from weasyprint import HTML
except ImportError:  # pragma: no cover - optional dependency for PDF rendering.
    HTML = None

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_BOOK_DIR = REPO_ROOT / "src-book"
OUTPUT_DIR = REPO_ROOT / "the-book"
OUTPUT_FILE = OUTPUT_DIR / "book.html"
OUTPUT_PDF_FILE = OUTPUT_DIR / "book.pdf"
OUTPUT_SPLIT_DIR = OUTPUT_DIR / "split"
OUTPUT_EPUB_FILE = OUTPUT_DIR / "book.epub"
ASSET_DIRECTORIES = ("img", "ps-imgs")


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Builds the book in HTML, PDF, split HTML, or EPUB format.")
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--html",
        dest="output_format",
        action="store_const",
        const="html",
        help="Build the book in HTML format (default).",
    )
    group.add_argument(
        "--pdf",
        dest="output_format",
        action="store_const",
        const="pdf",
        help="Build the book in PDF format using A4 paper.",
    )
    group.add_argument(
        "--split-html",
        dest="output_format",
        action="store_const",
        const="split-html",
        help="Build one HTML page per chapter with navigation.",
    )
    group.add_argument(
        "--epub",
        dest="output_format",
        action="store_const",
        const="epub",
        help="Build the book in EPUB format.",
    )
    parser.set_defaults(output_format="html")
    return parser.parse_args(argv)


def copy_asset_directories(src_dir: Path, output_dir: Path) -> None:
    if not src_dir.exists():
        return

    output_dir.mkdir(parents=True, exist_ok=True)
    for relative_dir in ASSET_DIRECTORIES:
        source_dir = src_dir / relative_dir
        if not source_dir.exists():
            continue

        for source_path in sorted(source_dir.rglob("*")):
            if source_path.is_dir():
                continue

            relative_path = source_path.relative_to(src_dir)
            destination = output_dir / relative_path
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_path, destination)


def strip_front_matter(text: str) -> str:
    if text.startswith("---\n"):
        parts = text.split("\n---\n", 1)
        if len(parts) == 2:
            return parts[1].lstrip("\n")
    return text


def _clean_heading(title: str) -> str:
    title = re.sub(r"`([^`]*)`", r"\1", title)
    title = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", title)
    title = re.sub(r"[*_~]", "", title)
    return re.sub(r"\s+", " ", title).strip()


def _make_anchor(title: str, used: dict[str, int]) -> str:
    base = slugify(_clean_heading(title), "-")
    count = used.get(base, 0)
    used[base] = count + 1
    return f"{base}-{count}" if count else base


def read_main_markdown_order(main_file: Path) -> list[Path]:
    if not main_file.exists():
        raise FileNotFoundError(f"Main Markdown file not found: {main_file}")

    text = main_file.read_text(encoding="utf-8")
    targets = re.findall(r"\[[^\]]+\]\(([^)]+)\)", text)
    order: list[Path] = []
    seen: set[Path] = set()

    for target in targets:
        if not target.lower().endswith(".md"):
            continue
        candidate = (main_file.parent / target).resolve()
        if candidate.exists() and candidate.is_file() and candidate.name != "main.md":
            if candidate not in seen:
                order.append(candidate)
                seen.add(candidate)

    if not order:
        order = [
            path for path in sorted(SRC_BOOK_DIR.glob("*.md")) if path.name != "main.md"
        ]

    return order


def _render_toc_items(nodes: list[dict[str, object]]) -> str:
    if not nodes:
        return ""

    html = ["<ul>"]
    for node in nodes:
        title = str(node["title"])
        href = str(node["href"])
        children = node.get("children", [])
        html.append(f'<li><a href="{href}">{title}</a>')
        if children:
            html.append(_render_toc_items(children))
        html.append("</li>")
    html.append("</ul>")
    return "".join(html)


def _iter_markdown_headings(text: str) -> Iterable[tuple[int, str]]:
    """Yield Markdown headings outside fenced or inline code blocks."""
    fence_char: str | None = None
    fence_length = 0

    for line in text.splitlines():
        if fence_char is not None:
            closing = re.match(r"^\s{0,3}(" + re.escape(fence_char) + r"{3,})\s*$", line)
            if closing and len(closing.group(1)) >= fence_length:
                fence_char = None
                fence_length = 0
            continue

        opening = re.match(r"^\s{0,3}(`{3,}|~{3,})(.*)$", line)
        if opening:
            fence_char = opening.group(1)[0]
            fence_length = len(opening.group(1))
            continue

        match = re.match(r"^(#{1,6})\s+(.*)$", line.strip())
        if match:
            level = len(match.group(1))
            title = _clean_heading(match.group(2).strip())
            if title:
                yield level, title


def build_toc(files: Iterable[Path]) -> str:
    roots: list[dict[str, object]] = []
    for file_path in files:
        text = strip_front_matter(file_path.read_text(encoding="utf-8"))
        headings: list[tuple[int, str]] = list(_iter_markdown_headings(text))

        if not headings:
            continue

        used: dict[str, int] = {}
        first_level, first_title = headings[0]
        first_anchor = _make_anchor(first_title, used)
        root = {"title": first_title, "href": f"#{first_anchor}", "children": []}
        stack: list[tuple[int, list[dict[str, object]]]] = [(first_level - 1, root["children"])]

        for level, title in headings[1:]:
            anchor = _make_anchor(title, used)
            node = {"title": title, "href": f"#{anchor}", "children": []}
            while stack and level <= stack[-1][0]:
                stack.pop()
            parent = stack[-1][1]
            parent.append(node)
            stack.append((level, node["children"]))

        roots.append(root)

    if not roots:
        return "<nav class=\"book-toc\"><h2>Table of Contents</h2><p>No chapters found.</p></nav>"

    toc_html = [
        "<nav class=\"book-toc\">",
        "<h2>Table of Contents</h2>",
        _render_toc_items(roots),
        "</nav>",
    ]
    return "\n".join(toc_html)


def render_markdown_file(file_path: Path) -> str:
    text = strip_front_matter(file_path.read_text(encoding="utf-8"))
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    html_content = markdown.markdown(
        text,
        extensions=[
            "extra",
            "fenced_code",
            "sane_lists",
            "tables",
            "toc",
            "md_in_html",
        ],
        output_format="html5",
    )
    section_id = slugify(file_path.stem, "-")
    return f'<section id="{section_id}" class="book-section">{html_content}</section>'


def _get_page_title(file_path: Path) -> str:
    text = strip_front_matter(file_path.read_text(encoding="utf-8"))
    headings = _iter_markdown_headings(text)
    for _, title in headings:
        return title
    return file_path.stem.replace("_", " ").title()


def _shared_page_css() -> str:
    return """
    :root { --page-bg: #faf8f4; --panel-bg: #ffffff; --border: #d8d3c6; --text: #1f2933; --accent: #005a9c; --code-bg: #f3f4f6; }
    body { margin: 0; background: var(--page-bg); color: var(--text); font-family: Arial, Helvetica, sans-serif; line-height: 1.7; }
    main { max-width: 1100px; margin: 0 auto; padding: 2rem 1.25rem 4rem; }
    .book-section, .book-menu { background: var(--panel-bg); border: 1px solid var(--border); border-radius: 8px; padding: 1.5rem 1.5rem 2rem; }
    .book-section img { max-width: 100%; height: auto; display: block; margin: 1rem auto; }
    .book-section pre { background: var(--code-bg); border: 1px solid var(--border); border-radius: 6px; padding: 1rem; overflow-x: auto; }
    table { border-collapse: collapse; width: 100%; } th, td { border: 1px solid var(--border); padding: 0.55rem; }
    .chapter-nav { display: flex; justify-content: space-between; gap: 1rem; margin-top: 2rem; }
    .chapter-nav a { color: var(--accent); text-decoration: none; border: 1px solid var(--border); border-radius: 6px; padding: 0.6rem 0.9rem; }
    .chapter-nav a:hover { background: #eef6fb; }
"""


def _page_document(title: str, body: str) -> str:
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(title)}</title>
  <style>{_shared_page_css()}</style>
</head>
<body>
  <main>{body}</main>
</body>
</html>
'''


def generate_split_html(src_dir: Path, output_dir: Path) -> list[Path]:
    ordered_files = read_main_markdown_order(src_dir / "main.md")
    output_dir.mkdir(parents=True, exist_ok=True)

    for relative_dir in ASSET_DIRECTORIES:
        source_dir = src_dir / relative_dir
        if source_dir.exists():
            shutil.copytree(source_dir, output_dir / relative_dir, dirs_exist_ok=True)

    menu_items: list[str] = []
    generated: list[Path] = []
    for index, file_path in enumerate(ordered_files):
        page_name = f"{slugify(file_path.stem, '-')}.html"
        title = _get_page_title(file_path)
        menu_items.append(f'<li><a href="{page_name}">{html.escape(title)}</a></li>')

        previous_link = '<a href="index.html">Main Menu</a>' if index == 0 else f'<a href="{slugify(ordered_files[index - 1].stem, "-")}.html">&larr; Previous</a>'
        next_link = '<a href="index.html">Main Menu</a>' if index == len(ordered_files) - 1 else f'<a href="{slugify(ordered_files[index + 1].stem, "-")}.html">Next &rarr;</a>'
        body = render_markdown_file(file_path)
        body += f'<nav class="chapter-nav" aria-label="Chapter navigation">{previous_link}<a href="index.html">Main Menu</a>{next_link}</nav>'

        page_path = output_dir / page_name
        page_path.write_text(_page_document(title, body), encoding="utf-8")
        generated.append(page_path)

    menu = '<section class="book-menu"><h1>SlackBook</h1><h2>Table of Contents</h2><ol>' + "".join(menu_items) + "</ol></section>"
    (output_dir / "index.html").write_text(_page_document("SlackBook", menu), encoding="utf-8")
    return generated


def export_epub(src_dir: Path, output_path: Path) -> Path:
    ordered_files = read_main_markdown_order(src_dir / "main.md")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    identifier = str(uuid.uuid4())
    chapter_entries: list[tuple[str, str, str]] = []
    for file_path in ordered_files:
        name = f"{slugify(file_path.stem, '-')}.xhtml"
        title = _get_page_title(file_path)
        chapter_entries.append((name, title, render_markdown_file(file_path)))

    with zipfile.ZipFile(output_path, "w") as epub:
        epub.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)

        epub.writestr("META-INF/", "")
        epub.writestr("META-INF/container.xml", '''<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles>
</container>
''')

        manifest_items = []
        spine_items = []
        nav_items = []
        for name, title, body in chapter_entries:
            escaped_title = html.escape(title)
            section_body = body.replace('class="book-section"', 'class="book-section"')
            xhtml = f'''<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head>
<meta charset="utf-8"/><title>{escaped_title}</title>
<link rel="stylesheet" type="text/css" href="styles.css"/></head>
<body>{section_body}</body></html>
'''
            epub.writestr(f"OEBPS/{name}", xhtml)
            manifest_items.append(f'<item id="{name[:-6]}" href="{name}" media-type="application/xhtml+xml"/>')
            spine_items.append(f'<itemref idref="{name[:-6]}"/>')
            nav_items.append(f'<li><a href="{name}">{escaped_title}</a></li>')

        epub.writestr("OEBPS/styles.css", _shared_page_css())
        manifest_items.append('<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>')
        manifest_items.append('<item id="css" href="styles.css" media-type="text/css"/>')

        asset_manifest: list[str] = []
        for relative_dir in ASSET_DIRECTORIES:
            source_dir = src_dir / relative_dir
            if not source_dir.exists():
                continue
            for source_path in sorted(source_dir.rglob("*")):
                if source_path.is_dir():
                    continue
                relative_path = source_path.relative_to(src_dir)
                archive_path = f"OEBPS/{relative_path.as_posix()}"
                epub.write(source_path, archive_path)
                suffix = source_path.suffix.lower()
                media_type = "image/jpeg" if suffix in (".jpg", ".jpeg") else "image/png" if suffix == ".png" else "image/gif" if suffix == ".gif" else "image/svg+xml" if suffix == ".svg" else "application/octet-stream"
                asset_id = "asset-" + str(uuid.uuid4()).replace("-", "")
                asset_manifest.append(f'<item id="{asset_id}" href="{relative_path.as_posix()}" media-type="{media_type}"/>')

        nav_xhtml = '''<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en"><head>
<meta charset="utf-8"/><title>Table of Contents</title><link rel="stylesheet" type="text/css" href="styles.css"/></head>
<body><nav epub:type="toc" id="toc"><h1>Table of Contents</h1><ol>''' + "".join(nav_items) + "</ol></nav></body></html>\n"
        epub.writestr("OEBPS/nav.xhtml", nav_xhtml)

        ncx_items = []
        for position, (name, title, _) in enumerate(chapter_entries, start=1):
            ncx_items.append(f'<navPoint id="navpoint-{position}" playOrder="{position}"><navLabel><text>{html.escape(title)}</text></navLabel><content src="{name}"/></navPoint>')
        ncx = '''<?xml version="1.0" encoding="UTF-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head>
<meta name="dtb:uid" content="''' + identifier + '''"/><meta name="dtb:depth" content="1"/><meta name="dtb:totalPageCount" content="0"/><meta name="dtb:maxPageNumber" content="0"/></head>
<docTitle><text>SlackBook</text></docTitle><navMap>''' + "".join(ncx_items) + "</navMap></ncx>\n"
        epub.writestr("OEBPS/toc.ncx", ncx)
        manifest_items.append('<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>')

        opf = '''<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf" unique-identifier="book-id" version="3.0">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="book-id">''' + identifier + '''</dc:identifier><dc:title>SlackBook</dc:title><dc:language>en</dc:language><meta property="dcterms:modified">2026-12-01T00:00:00Z</meta></metadata>
<manifest>''' + "".join(manifest_items) + "".join(asset_manifest) + '''</manifest>
<spine toc="ncx">''' + "".join(spine_items) + '''</spine>
</package>
'''
        epub.writestr("OEBPS/content.opf", opf)

    return output_path


def _pdf_print_css() -> str:
    return """
    @page {
      size: A4;
      margin: 18mm 16mm 20mm;
    }
    @media print {
      html, body {
        width: 100%;
        background: #ffffff;
        orphans: 3;
        widows: 3;
        hyphens: none;
      }
      main {
        max-width: none;
        width: 100%;
        margin: 0;
        padding: 0;
      }
      .book-toc {
        break-after: page;
        page-break-after: always;
        border: 0;
        margin: 0;
        padding: 0;
      }
      .book-section {
        break-inside: auto;
        page-break-inside: auto;
        border: 0;
        border-radius: 0;
        margin: 0;
        padding: 0;
        background: #ffffff;
      }
      .book-section:not(#cover) {
        break-before: page;
        page-break-before: always;
      }
      .book-section pre {
        overflow: visible;
        white-space: pre-wrap;
        overflow-wrap: anywhere;
        word-break: break-word;
      }
      .book-section table {
        table-layout: fixed;
        width: 100%;
        overflow-wrap: anywhere;
      }
      .book-section h1,
      .book-section h2,
      .book-section h3,
      .book-section h4,
      .book-section h5,
      .book-section h6 {
        break-after: avoid;
        page-break-after: avoid;
        break-inside: avoid;
        page-break-inside: avoid;
      }
      .book-section p,
      .book-section li,
      .book-section blockquote,
      .book-section dt,
      .book-section dd {
        orphans: 3;
        widows: 3;
        overflow-wrap: break-word;
        word-break: normal;
      }
      .book-section blockquote,
      .book-section figure,
      .book-section pre,
      .book-section table,
      .book-section img {
        break-inside: avoid;
        page-break-inside: avoid;
      }
      .book-section tr,
      .book-section thead,
      .book-section tfoot {
        break-inside: avoid;
        page-break-inside: avoid;
      }
      .book-section thead {
        display: table-header-group;
      }
      .book-section tfoot {
        display: table-footer-group;
      }
      a {
        text-decoration: none;
      }
    }
"""


def export_pdf(html_content: str, output_path: Path = OUTPUT_PDF_FILE) -> Path:
    if HTML is None:
        raise RuntimeError(
            "PDF generation requires the 'weasyprint' library. Install it with: pip install weasyprint"
        )

    print_css = _pdf_print_css()
    if "</head>" in html_content:
        html_content = html_content.replace(
            "</head>", f'<style media="print">{print_css}</style></head>', 1
        )
    else:
        html_content = f'<html><head><style media="print">{print_css}</style></head><body>{html_content}</body></html>'

    HTML(string=html_content, base_url=str(OUTPUT_DIR)).write_pdf(target=str(output_path))
    return output_path


def generate_book_html(src_dir: Path = SRC_BOOK_DIR) -> str:
    ordered_files = read_main_markdown_order(src_dir / "main.md")
    cover_html = ""
    rest_html: list[str] = []

    for file_path in ordered_files:
        if not file_path.exists() or file_path.suffix.lower() != ".md":
            continue

        rendered = render_markdown_file(file_path)
        if file_path.name == "cover.md":
            cover_html = rendered
        else:
            rest_html.append(rendered)

    toc = build_toc(ordered_files)
    title = "SlackBook"

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{title}</title>
  <style>
    @page {{
      size: A4;
      margin: 1.5cm;
    }}
    :root {{
      --page-bg: #faf8f4;
      --panel-bg: #ffffff;
      --border: #d8d3c6;
      --text: #1f2933;
      --muted: #52606d;
      --accent: #005a9c;
      --code-bg: #f3f4f6;
    }}
    body {{ margin: 0; background: var(--page-bg); color: var(--text); font-family: Arial, Helvetica, sans-serif; line-height: 1.7; }}
    main {{ max-width: 1100px; margin: 0 auto; padding: 2rem 1.25rem 4rem; }}
    .book-toc {{ background: var(--panel-bg); border: 1px solid var(--border); border-radius: 8px; padding: 1rem 1.25rem; margin-bottom: 2rem; }}
    .book-toc ul {{ margin: 0.5rem 0 0 1.25rem; padding-left: 1rem; }}
    .book-toc li {{ margin: 0.2rem 0; }}
    .book-toc a, a {{ color: var(--accent); text-decoration: none; }}
    .book-toc a:hover, a:hover {{ text-decoration: underline; }}
    .book-section {{ background: var(--panel-bg); border: 1px solid var(--border); border-radius: 8px; padding: 1.5rem 1.5rem 2rem; margin-bottom: 2rem; }}
    .book-section h1, .book-section h2, .book-section h3 {{ color: #111827; margin-top: 1.5rem; margin-bottom: 0.75rem; }}
    .book-section img {{ max-width: 100%; height: auto; display: block; margin: 1rem auto; border: 1px solid var(--border); border-radius: 6px; }}
    .book-section pre {{ background: var(--code-bg); border: 1px solid var(--border); border-radius: 6px; padding: 1rem; overflow-x: auto; }}
    .book-section code {{ background: var(--code-bg); padding: 0.1rem 0.35rem; border-radius: 4px; }}
    .book-section blockquote {{ border-left: 4px solid var(--accent); padding-left: 1rem; color: var(--muted); }}
    table {{ border-collapse: collapse; width: 100%; margin: 1rem 0; }}
    th, td {{ border: 1px solid var(--border); padding: 0.55rem 0.75rem; text-align: left; vertical-align: top; }}
  </style>
</head>
<body>
  <main>
    {cover_html}
    {toc}
    {''.join(rest_html)}
  </main>
</body>
</html>
'''


def main(argv: Sequence[str] | None = None) -> None:
    args = parse_args(argv)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    copy_asset_directories(SRC_BOOK_DIR, OUTPUT_DIR)

    if args.output_format == "split-html":
        split_dir = OUTPUT_SPLIT_DIR
        generate_split_html(SRC_BOOK_DIR, split_dir)
        print(f"Split HTML book generated at: {split_dir}")
        return

    if args.output_format == "epub":
        epub_path = OUTPUT_EPUB_FILE
        export_epub(SRC_BOOK_DIR, epub_path)
        print(f"EPUB book generated at: {epub_path}")
        return

    html_content = generate_book_html(SRC_BOOK_DIR)
    OUTPUT_FILE.write_text(html_content, encoding="utf-8")
    print(f"Book generated at: {OUTPUT_FILE}")

    if args.output_format == "pdf":
        pdf_path = export_pdf(html_content, OUTPUT_PDF_FILE)
        print(f"PDF book generated at: {pdf_path}")


if __name__ == "__main__":
    main()
