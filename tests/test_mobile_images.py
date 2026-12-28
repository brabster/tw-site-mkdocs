import shutil
import subprocess
import unittest
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
POSTS = {
    "2025/06/07/github-codespaces-one-year-later": [
        ("codespaces_hero.webp", "304", "155", False),
        ("local_insecurity.svg", "558", "719", True),
        ("codespaces_security.svg", "888", "841", True),
        ("codespaces_usage_example.webp", "881", "141", True),
    ],
    "2025/03/23/rethinking-the-guest-network-to-improve-my-home-network-security": [
        ("schematic_guest_network.webp", "635", "308", False),
        ("schematic_guest_network.webp", "635", "308", True),
        ("schematic_trusted_network.webp", "840", "346", True),
        ("home_setup.webp", "701", "667", True),
    ],
    "2025/01/18/testing-stored-procedures": [
        ("hero.webp", "603", "152", False),
        ("sp_bq_call.webp", "1024", "290", True),
        ("sp_bq_fail.webp", "1024", "258", True),
    ],
    "2024/11/18/avoiding-cast-row-in-aws-athena-sql": [
        ("row_subqueries.webp", "611", "188", False),
    ],
    "2020/06/07/bashing-alpine": [
        ("bradley-howington-P6rYiIgGT6k-unsplash.webp", "1024", "603", False),
    ],
}


class ImageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []

    def handle_starttag(self, tag, attrs):
        if tag == "img":
            self.images.append(dict(attrs))


class MobileImageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not shutil.which("zensical"):
            raise unittest.SkipTest("zensical is not installed")
        subprocess.run(["zensical", "build", "--strict", "--clean"], cwd=ROOT, check=True)

    def test_post_images_have_expected_loading_and_dimensions(self):
        for post, expected in POSTS.items():
            with self.subTest(post=post):
                parser = ImageParser()
                parser.feed((ROOT / "site" / "posts" / post / "index.html").read_text(encoding="utf-8"))
                names = {name for name, _, _, _ in expected}
                images = [image for image in parser.images if Path(image.get("src", "")).name in names]
                self.assertEqual(len(images), len(expected))
                for image, (name, width, height, lazy) in zip(images, expected):
                    self.assertEqual(Path(image["src"]).name, name)
                    self.assertEqual(image.get("width"), width)
                    self.assertEqual(image.get("height"), height)
                    self.assertEqual(image.get("loading") == "lazy", lazy)


if __name__ == "__main__":
    unittest.main()
