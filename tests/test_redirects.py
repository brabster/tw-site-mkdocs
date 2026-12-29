import shutil
import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"


class RedirectTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not shutil.which("zensical"):
            raise unittest.SkipTest("zensical is not installed")
        subprocess.run(["zensical", "build", "--strict", "--clean"], cwd=ROOT, check=True)

    def test_redirects_are_published_unchanged(self):
        self.assertEqual(
            (SITE / "_redirects").read_bytes(),
            (ROOT / "docs" / "_redirects").read_bytes(),
        )

    def test_redirects_are_permanent_and_target_live_pages(self):
        rules = [
            line.split()
            for line in (SITE / "_redirects").read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.startswith("#")
        ]
        targets = {
            "/posts/2024/06/12/breaking-cdc-with-primary-keys":
                "/posts/2024/06/12/breaking-change-data-capture-with-primary-keys/",
            "/posts/2020-05-23-helm-charts-for-argo-workflows":
                "/posts/2020/05/23/helm-charts-for-argo-workflows/",
            "/posts/2025-08-04-udafs-stored-procedures-and-more-in-dbt":
                "/posts/2025/08/04/udafs-stored-procedures-and-more-in-dbt/",
            "/contact": "/company/",
        }
        for source, target in targets.items():
            for suffix in ("", "/"):
                with self.subTest(source=source + suffix):
                    self.assertEqual(
                        [rule for rule in rules if rule[0] == source + suffix],
                        [[source + suffix, target, "301"]],
                    )
                    self.assertTrue((SITE / target.lstrip("/") / "index.html").is_file())

    def test_time_travelling_post_is_already_at_reported_url(self):
        page = SITE / "posts/2024/08/18/time-travelling-with-change-data-capture/index.html"
        self.assertTrue(page.is_file())
        self.assertIn(
            'href="https://tempered.works/posts/2024/08/18/time-travelling-with-change-data-capture/"',
            page.read_text(encoding="utf-8"),
        )


if __name__ == "__main__":
    unittest.main()
