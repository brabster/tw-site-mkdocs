import shutil
import subprocess
import unittest
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "link":
            self.links.append(dict(attrs))


class StylesheetLoadingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not shutil.which("zensical"):
            raise unittest.SkipTest("zensical is not installed")
        subprocess.run(["zensical", "build", "--strict", "--clean"], cwd=ROOT, check=True)

    def test_preconnect_precedes_font_stylesheet_without_changing_styles(self):
        for page in ("index.html", "posts/2025/06/07/github-codespaces-one-year-later/index.html"):
            with self.subTest(page=page):
                parser = LinkParser()
                parser.feed((ROOT / "site" / page).read_text(encoding="utf-8"))
                links = parser.links
                preconnect = next(i for i, link in enumerate(links)
                                  if link.get("rel") == "preconnect"
                                  and link.get("href") == "https://fonts.googleapis.com")
                fonts = next(i for i, link in enumerate(links)
                             if link.get("href", "").startswith("https://fonts.googleapis.com/css?"))
                self.assertLess(preconnect, fonts)
                self.assertEqual(links[fonts].get("rel"), "stylesheet")
                self.assertIn("Inter:", links[fonts]["href"])
                self.assertIn("JetBrains+Mono:", links[fonts]["href"])
                self.assertIn("display=fallback", links[fonts]["href"])
                for name in ("main.", "palette.", "extra.css"):
                    self.assertTrue(any(link.get("rel") == "stylesheet" and name in link.get("href", "")
                                        for link in links), name)


if __name__ == "__main__":
    unittest.main()
