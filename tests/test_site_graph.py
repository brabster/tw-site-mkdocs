import sys
import tempfile
import unittest
from http.client import InvalidURL
from pathlib import Path
from unittest.mock import patch
from urllib.error import URLError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".dev_scripts"))
from site_graph import build_graph, check_links, related_pages


class SiteGraphTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.site = Path(self.temp_dir.name)
        self.write("index.html", '<article><h1>Home</h1></article>')
        self.write(
            "posts/first/index.html",
            '<a href="https://navigation.example/">Navigation</a>'
            '<ul class="md-post__meta"><li><a href="/category/security/">security</a></li></ul>'
            '<article><h1>First <em>post</em></h1>'
            '<a href="../second/index.html?view=full#section">Second</a>'
            '<a href="https://example.test/posts/second/#section">Second again</a>'
            '<a href="https://outside.example/path?q=1#part">External</a>'
            '<a href="mailto:hello@example.test">Email</a>'
            '<img src="/images/photo.png">'
            '<a href="#here">Here</a><h2 id="here">Here</h2>'
            '</article>',
        )
        self.write(
            "posts/second/index.html",
            '<ul class="md-post__meta"><li><a href="/category/security/">security</a></li></ul>'
            '<article><h1>Second</h1><h2 id="section">Section</h2>'
            '<a href="../first/">First</a></article>',
        )
        self.write("posts/third/index.html", '<article><h1>Third</h1></article>')
        self.write("images/photo.png", "image")

    def write(self, name, content):
        path = self.site / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def graph(self):
        return build_graph(self.site, "https://example.test/")

    def test_graph_records_article_links_and_categories(self):
        graph, anchors = self.graph()
        first = graph["pages"]["/posts/first/"]
        self.assertEqual(first["title"], "First post")
        self.assertEqual(first["categories"], ["/category/security/"])
        links = graph["links"]
        self.assertNotIn("https://navigation.example/", {link["target"] for link in links})
        link = next(link for link in links if link["href"].startswith("../second"))
        self.assertEqual(
            (link["target"], link["query"], link["fragment"]),
            ("/posts/second/", "view=full", "section"),
        )
        self.assertIn("here", anchors["/posts/first/"])
        self.assertTrue(any(link["kind"] == "resource" and link["target"] == "/images/photo.png" for link in links))
        external = next(link for link in links if link["href"].startswith("https://outside"))
        self.assertEqual(external["target"], "https://outside.example/path?q=1")
        self.assertEqual(external["fragment"], "part")
        self.assertEqual(check_links(graph, anchors, self.site), [])

    def test_reports_missing_files_and_fragments_and_normalises_directory_links(self):
        self.write(
            "index.html",
            '<article><a href="/posts/second#absent">Missing fragment</a>'
            '<a href="/missing">Missing page</a><img src="/missing.png"></article>',
        )
        graph, anchors = self.graph()
        issues = check_links(graph, anchors, self.site)
        self.assertEqual(len(issues), 3)
        self.assertTrue(any("missing fragment /posts/second#absent" in issue for issue in issues))
        self.assertTrue(any("missing /missing.png" in issue for issue in issues))
        self.assertTrue(any("missing /missing" in issue for issue in issues))

    def test_decodes_local_paths_once_and_rejects_paths_outside_site(self):
        self.write("images/100%20complete.png", "image")
        self.write(
            "index.html",
            '<article><img src="/images/100%2520complete.png">'
            '<a href="/%2e%2e/outside">Outside</a></article>',
        )
        graph, anchors = self.graph()
        issues = check_links(graph, anchors, self.site)
        self.assertEqual(len(issues), 1)
        self.assertIn("outside", issues[0])

    def test_external_checks_are_optional_deduplicated_and_report_sources(self):
        self.write(
            "posts/second/index.html",
            '<article><h2 id="section">Section</h2>'
            '<a href="https://outside.example/path?q=1#other">External</a></article>',
        )
        graph, anchors = self.graph()
        with patch("site_graph.urlopen", side_effect=URLError("unavailable")) as request:
            self.assertEqual(check_links(graph, anchors, self.site), [])
            request.assert_not_called()
            issues = check_links(graph, anchors, self.site, external=True)
        self.assertEqual(request.call_count, 1)
        self.assertEqual(len(issues), 1)
        self.assertIn("/posts/first/", issues[0])
        self.assertIn("/posts/second/", issues[0])
        self.assertIn("unavailable", issues[0])

    def test_related_pages_explain_direct_links_and_shared_categories(self):
        graph, _ = self.graph()
        related = related_pages(graph, "/posts/first/")
        second = next(item for item in related if item["page"] == "/posts/second/")
        self.assertEqual(second["reasons"], [
            "incoming link", "outgoing link", "shared category: /category/security/"
        ])
        self.assertNotIn("/posts/third/", {item["page"] for item in related})
        with self.assertRaises(ValueError):
            related_pages(graph, "/unknown/")

    def test_external_check_reports_malformed_http_urls(self):
        graph, anchors = self.graph()
        with patch("site_graph.urlopen", side_effect=InvalidURL("invalid port")):
            issues = check_links(graph, anchors, self.site, external=True)
        self.assertEqual(len(issues), 1)
        self.assertIn("invalid port", issues[0])

    def test_requires_built_site(self):
        with self.assertRaises(ValueError):
            build_graph(self.site / "missing", "https://example.test/")


if __name__ == "__main__":
    unittest.main()
