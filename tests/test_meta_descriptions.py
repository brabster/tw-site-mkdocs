import collections
import shutil
import subprocess
import unittest
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"


class DescriptionParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.descriptions = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta" and attrs.get("name") == "description":
            self.descriptions.append(attrs.get("content", ""))


class MetaDescriptionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not shutil.which("zensical"):
            raise unittest.SkipTest("zensical is not installed")
        subprocess.run(["zensical", "build", "--strict", "--clean"], cwd=ROOT, check=True)
        cls.pages = {}
        for path in SITE.rglob("*.html"):
            parser = DescriptionParser()
            parser.feed(path.read_text(encoding="utf-8"))
            cls.pages[path.relative_to(SITE).as_posix()] = parser.descriptions

    def test_authored_pages_have_one_description_of_the_right_length(self):
        self.assertIn("index.html", self.pages)
        self.assertTrue(any(path.startswith("posts/") for path in self.pages))
        for path, descriptions in self.pages.items():
            generated = path == "404.html" or path.startswith("archive/") or "/page/" in f"/{path}"
            if not generated:
                with self.subTest(path=path):
                    self.assertEqual(len(descriptions), 1)
                    self.assertTrue(120 <= len(descriptions[0]) <= 155)

    def test_generated_listings_do_not_repeat_descriptions(self):
        for path, descriptions in self.pages.items():
            if path == "404.html" or path.startswith("archive/") or "/page/" in f"/{path}":
                with self.subTest(path=path):
                    self.assertEqual(descriptions, [])

    def test_descriptions_are_unique(self):
        counts = collections.Counter(
            description for descriptions in self.pages.values() for description in descriptions
        )
        self.assertEqual({description: count for description, count in counts.items() if count > 1}, {})


if __name__ == "__main__":
    unittest.main()
