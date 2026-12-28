import contextlib
import io
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError, URLError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".dev_scripts"))
from check_external_links import check_url, extract_links, format_summary, report


class ExternalLinksTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.site = Path(self.temp_dir.name)
        (self.site / "posts").mkdir()
        (self.site / "index.html").write_text(
            '<a href="https://outside.test/page#first">first</a>'
            '<a href="//outside.test/page#second">second</a>'
            '<img src="https://images.test/a.png">'
            '<script src="https://scripts.test/a.js"></script>'
            '<link href="https://styles.test/a.css" rel="stylesheet">'
            '<a href="https://example.test/internal">internal</a>'
            '<a href="/relative">relative</a><a href="mailto:a@example.test">email</a>'
            '<a href="ttps://broken.test/">typo</a>',
            encoding="utf-8",
        )
        (self.site / "posts" / "index.html").write_text(
            '<iframe src="https://outside.test/page"></iframe>'
            '<source src="https://media.test/video.mp4" />'
            '<a href="http:/broken.test">malformed</a>',
            encoding="utf-8",
        )

    def test_extracts_and_deduplicates_external_links_across_pages(self):
        links, malformed, count = extract_links(self.site, "https://example.test/")
        self.assertEqual(count, 2)
        self.assertEqual(links["https://outside.test/page"], {"/", "/posts/"})
        self.assertEqual(
            set(links),
            {"https://outside.test/page", "https://images.test/a.png",
             "https://scripts.test/a.js", "https://styles.test/a.css",
             "https://media.test/video.mp4"},
        )
        self.assertEqual(malformed, {
            "ttps://broken.test/": {"/"},
            "http:/broken.test": {"/posts/"},
        })

    def test_check_url_classifies_failures(self):
        cases = [
            (HTTPError("https://x.test", 404, "Not Found", {}, None), "HTTP 404"),
            (HTTPError("https://x.test", 403, "Forbidden", {}, None), "HTTP 403 (possibly an automated-client restriction)"),
            (URLError(socket.gaierror("name not known")), "DNS: name not known"),
            (URLError(socket.timeout()), "timeout"),
            (TimeoutError(), "timeout"),
            (URLError("connection refused"), "network: connection refused"),
        ]
        for error, expected in cases:
            with self.subTest(expected=expected), patch("check_external_links.urlopen", side_effect=error):
                self.assertEqual(check_url("https://x.test", 1), expected)

    def test_check_url_accepts_success(self):
        with patch("check_external_links.urlopen") as opener:
            self.assertIsNone(check_url("https://x.test", 2))
        self.assertEqual(opener.call_args.kwargs["timeout"], 2)

    def test_report_lists_failures_and_all_affected_pages(self):
        output = io.StringIO()
        with patch("check_external_links.check_url", return_value="HTTP 404") as check:
            with contextlib.redirect_stdout(output):
                status = report(self.site, "https://example.test/", 2)
        self.assertEqual(status, 1)
        self.assertEqual(check.call_count, 5)
        self.assertIn("HTTP 404: https://outside.test/page\n  /\n  /posts/", output.getvalue())
        self.assertIn("Malformed URL: ttps://broken.test/\n  /", output.getvalue())
        self.assertIn("7 destinations need review", output.getvalue())

    def test_empty_site_is_an_error(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(ValueError, "No HTML pages"):
                extract_links(Path(directory), "https://example.test/")

    def test_successful_report(self):
        (self.site / "index.html").write_text('<a href="https://outside.test/">ok</a>')
        (self.site / "posts" / "index.html").write_text("")
        with patch("check_external_links.check_url", return_value=None):
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(report(self.site, "https://example.test/", 1), 0)

    def test_summary_escapes_untrusted_report(self):
        summary = format_summary('<script>&"test"</script>', 1)
        self.assertIn("&lt;script&gt;&amp;&quot;test&quot;&lt;/script&gt;", summary)
        self.assertNotIn("did not complete", summary)

    def test_summary_truncates_and_marks_incomplete(self):
        summary = format_summary("x" * 100_001, 124)
        self.assertIn("did not complete (exit 124)", summary)
        self.assertIn("<pre>" + "x" * 100_000 + "</pre>", summary)
        self.assertIn("Report truncated", summary)
        self.assertNotIn("Report truncated", format_summary("x" * 100_000, 0))

    def test_summary_cli_reads_saved_report(self):
        path = self.site / "report.txt"
        path.write_text("<bad>", encoding="utf-8")
        script = Path(__file__).resolve().parents[1] / ".dev_scripts/check_external_links.py"
        result = subprocess.run(
            [sys.executable, str(script), "--summary-report", str(path), "--check-status", "2"],
            capture_output=True, text=True, check=True,
        )
        self.assertIn("&lt;bad&gt;", result.stdout)
        self.assertIn("did not complete (exit 2)", result.stdout)


if __name__ == "__main__":
    unittest.main()
