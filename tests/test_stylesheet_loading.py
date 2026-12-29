import shutil
import subprocess
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.in_noscript = False

    def handle_starttag(self, tag, attrs):
        if tag == "noscript":
            self.in_noscript = True
        if tag == "link":
            self.links.append((dict(attrs), self.in_noscript))

    def handle_endtag(self, tag):
        if tag == "noscript":
            self.in_noscript = False


class StylesheetLoadingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not shutil.which("zensical"):
            raise unittest.SkipTest("zensical is not installed")
        cls.tempdir = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tempdir.cleanup)
        cls.root = Path(cls.tempdir.name)
        for directory in ("docs", "overrides", "snippets"):
            shutil.copytree(ROOT / directory, cls.root / directory)
        shutil.copy(ROOT / "zensical.toml", cls.root)
        subprocess.run(["zensical", "build", "--strict", "--clean"], cwd=cls.root, check=True)

    def test_fonts_are_non_blocking_and_other_styles_are_unchanged(self):
        for page, canonical in (
            ("index.html", "https://tempered.works/"),
            ("posts/2025/06/07/github-codespaces-one-year-later/index.html",
             "https://tempered.works/posts/2025/06/07/github-codespaces-one-year-later/"),
        ):
            with self.subTest(page=page):
                parser = LinkParser()
                parser.feed((self.root / "site" / page).read_text(encoding="utf-8"))
                links = parser.links
                fonts = [(i, link, noscript) for i, (link, noscript) in enumerate(links)
                         if link.get("href", "").startswith("https://fonts.googleapis.com/css?")]
                self.assertEqual(len(fonts), 2)
                index, async_font, noscript = fonts[0]
                fallback = fonts[1][1]
                self.assertFalse(noscript)
                self.assertTrue(fonts[1][2])
                self.assertEqual(async_font.get("rel"), "stylesheet")
                self.assertEqual(async_font.get("media"), "print")
                self.assertEqual(async_font.get("onload"), "this.media='all'")
                self.assertEqual(fallback, {"rel": "stylesheet", "href": async_font["href"]})
                self.assertIn("Inter:", async_font["href"])
                self.assertIn("JetBrains+Mono:", async_font["href"])
                self.assertIn("display=fallback", async_font["href"])
                for host in ("https://fonts.googleapis.com", "https://fonts.gstatic.com"):
                    preconnects = [(i, link) for i, (link, _) in enumerate(links)
                                   if link.get("rel") == "preconnect" and link.get("href") == host]
                    self.assertEqual(len(preconnects), 1, host)
                    self.assertLess(preconnects[0][0], index)
                    if host == "https://fonts.gstatic.com":
                        self.assertIn("crossorigin", preconnects[0][1])
                self.assertTrue(any(link.get("rel") == "canonical" and link.get("href") == canonical
                                    for link, _ in links))
                for name in ("main.", "palette.", "extra.css"):
                    self.assertTrue(any(link.get("rel") == "stylesheet" and name in link.get("href", "")
                                        and not link.get("media") and not link.get("onload")
                                        for link, _ in links), name)


if __name__ == "__main__":
    unittest.main()
