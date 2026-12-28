import shutil
import subprocess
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


if __name__ == "__main__":
    unittest.main()
