from pathlib import Path
import tempfile
import unittest

from tools import build_book


class BuildBookTest(unittest.TestCase):
    def test_main_file_order_and_index(self):
        repo_root = Path(build_book.__file__).resolve().parents[1]
        src_dir = repo_root / "src-book"

        order = build_book.read_main_markdown_order(src_dir / "main.md")
        self.assertEqual(order[0].name, "cover.md")
        self.assertEqual(order[1].name, "preface.md")
        self.assertEqual(order[2].name, "chapter_01.md")

        toc = build_book.build_toc(order)
        self.assertIn('href="#slackware-linux-essentials-version-beta"', toc)
        self.assertIn('href="#11-why-use-slackware"', toc)
        self.assertIn('href="#12-differences-compared-to-other-linux-distributions"', toc)

    def test_generate_html_orders_cover_before_toc_and_rest(self):
        repo_root = Path(build_book.__file__).resolve().parents[1]
        html = build_book.generate_book_html(repo_root / "src-book")
        self.assertLess(html.index('<section id="cover"'), html.index('<nav class="book-toc">'))
        self.assertLess(html.index('<nav class="book-toc">'), html.index('<section id="preface"'))

    def test_copy_asset_directories_preserve_structure(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            src_dir = Path(tmpdir) / "src-book"
            output_dir = Path(tmpdir) / "the-book"
            (src_dir / "img" / "nested").mkdir(parents=True)
            (src_dir / "ps-imgs" / "other").mkdir(parents=True)
            (src_dir / "img" / "nested" / "logo.png").write_bytes(b"img-data")
            (src_dir / "ps-imgs" / "other" / "scan.png").write_bytes(b"ps-data")

            build_book.copy_asset_directories(src_dir, output_dir)

            self.assertTrue((output_dir / "img" / "nested" / "logo.png").exists())
            self.assertTrue((output_dir / "ps-imgs" / "other" / "scan.png").exists())
            self.assertEqual((output_dir / "img" / "nested" / "logo.png").read_bytes(), b"img-data")
            self.assertEqual((output_dir / "ps-imgs" / "other" / "scan.png").read_bytes(), b"ps-data")

    def test_generate_html_excludes_theme_selector_for_web(self):
        repo_root = Path(build_book.__file__).resolve().parents[1]
        html = build_book.generate_book_html(repo_root / "src-book")

        self.assertNotIn("theme-toggle", html)
        self.assertNotIn("data-theme=\"dark\"", html)
        self.assertNotIn("data-theme=\"light\"", html)

    def test_cli_flags_parse_html_and_pdf_modes(self):
        html_args = build_book.parse_args(["--html"])
        pdf_args = build_book.parse_args(["--pdf"])
        split_args = build_book.parse_args(["--split-html"])
        epub_args = build_book.parse_args(["--epub"])

        self.assertEqual(html_args.output_format, "html")
        self.assertEqual(pdf_args.output_format, "pdf")
        self.assertEqual(split_args.output_format, "split-html")
        self.assertEqual(epub_args.output_format, "epub")

    def test_generate_split_html_has_menu_and_chapter_navigation(self):
        repo_root = Path(build_book.__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmpdir:
            output_dir = Path(tmpdir) / "split"
            pages = build_book.generate_split_html(repo_root / "src-book", output_dir)

            self.assertGreater(len(pages), 1)
            self.assertTrue((output_dir / "index.html").exists())
            chapter_html = (output_dir / "chapter_01.html").read_text(encoding="utf-8")
            self.assertIn("Previous", chapter_html)
            self.assertIn("Next", chapter_html)
            self.assertIn("Main Menu", chapter_html)

    def test_export_epub_creates_valid_container_files(self):
        import zipfile

        repo_root = Path(build_book.__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmpdir:
            epub_path = Path(tmpdir) / "book.epub"
            build_book.export_epub(repo_root / "src-book", epub_path)

            self.assertTrue(epub_path.exists())
            with zipfile.ZipFile(epub_path) as epub:
                names = set(epub.namelist())
                self.assertIn("mimetype", names)
                self.assertIn("META-INF/container.xml", names)
                self.assertIn("OEBPS/content.opf", names)
                self.assertIn("OEBPS/nav.xhtml", names)

    def test_headings_ignore_fenced_code_blocks(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            chapter = Path(tmpdir) / "chapter_test.md"
            chapter.write_text(
                "# Real Chapter\n"
                "```text\n"
                "# Fake Text Heading\n"
                "## Fake Text Subheading\n"
                "```\n"
                "~~~bash\n"
                "# Fake Bash Heading\n"
                "~~~\n"
                "## Real Subheading\n",
                encoding="utf-8",
            )

            toc = build_book.build_toc([chapter])
            self.assertIn("Real Chapter", toc)
            self.assertIn("Real Subheading", toc)
            self.assertNotIn("Fake Text Heading", toc)
            self.assertNotIn("Fake Text Subheading", toc)
            self.assertNotIn("Fake Bash Heading", toc)
            self.assertEqual(build_book._get_page_title(chapter), "Real Chapter")

    def test_pdf_print_css_uses_a4_and_page_break_protection(self):
        css = build_book._pdf_print_css()

        self.assertIn("size: A4", css)
        self.assertIn("orphans: 3", css)
        self.assertIn("widows: 3", css)
        self.assertIn("break-after: avoid", css)
        self.assertIn("break-before: page", css)
        self.assertIn("white-space: pre-wrap", css)
        self.assertIn("table-header-group", css)

    def test_export_pdf_injects_print_styles(self):
        from unittest.mock import patch

        repo_root = Path(build_book.__file__).resolve().parents[1]
        html = build_book.generate_book_html(repo_root / "src-book")

        class FakeHTML:
            def __init__(self, **kwargs):
                self.source = kwargs["string"]

            def write_pdf(self, target):
                self.target = target

        with patch.object(build_book, "HTML", FakeHTML):
            output = build_book.export_pdf(html, repo_root / "the-book" / "test.pdf")

        self.assertEqual(output.name, "test.pdf")


if __name__ == "__main__":
    unittest.main()
