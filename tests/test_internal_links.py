import shutil
import subprocess
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = dict(attrs).get("href")
            if href:
                self.links.append(href)


class InternalLinkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not shutil.which("zensical"):
            raise unittest.SkipTest("zensical is not installed")
        subprocess.run(["zensical", "build", "--strict", "--clean"], cwd=ROOT, check=True)

    def test_related_posts_link_to_live_targets(self):
        links = {
            "/posts/2023/05/27/consumer-driven-contracts-for-sql-data-products/":
                "/posts/2023/10/25/field-report-visualisation-contracts/",
            "/posts/2024/05/01/how-i-do-python-data-supply-chain-security/":
                "/posts/2024/03/23/irresponsible-expertise---python-packages/",
        }
        for source, target in links.items():
            with self.subTest(source=source, target=target):
                parser = LinkParser()
                parser.feed((SITE / source.lstrip("/") / "index.html").read_text(encoding="utf-8"))
                self.assertIn(target, [urljoin(source, href) for href in parser.links])
                self.assertTrue((SITE / target.lstrip("/") / "index.html").is_file())

    def test_post_notes_are_excluded_from_the_site(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            shutil.copy(ROOT / "zensical.toml", root)
            shutil.copytree(ROOT / "snippets", root / "snippets")
            shutil.copytree(ROOT / "overrides", root / "overrides")
            docs = root / "docs"
            docs.mkdir()
            (docs / "index.md").write_text("# Home\n", encoding="utf-8")
            post = docs / "posts" / "2027-01-01-test"
            notes = post / "_notes" / "nested"
            notes.mkdir(parents=True)
            (post / "index.md").write_text(
                "---\ntitle: Test post\ndate: 2027-01-01\n---\n\nPublished post.\n",
                encoding="utf-8",
            )
            (notes / "transcript.md").write_text("private transcript marker", encoding="utf-8")
            (notes / "attachment.txt").write_text("private attachment marker", encoding="utf-8")

            subprocess.run(["zensical", "build", "--strict"], cwd=root, check=True)
            output_files = [path for path in (root / "site").rglob("*") if path.is_file()]
            self.assertTrue(any("Published post." in path.read_text(encoding="utf-8")
                                for path in output_files if path.suffix == ".html"))
            for path in output_files:
                self.assertNotIn(b"private transcript marker", path.read_bytes())
                self.assertNotIn(b"private attachment marker", path.read_bytes())


if __name__ == "__main__":
    unittest.main()
