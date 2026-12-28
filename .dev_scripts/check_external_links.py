#!/usr/bin/env python3

import argparse
from collections import defaultdict
import html
from html.parser import HTMLParser
import http.client
from pathlib import Path
import socket
import tomllib
from urllib.error import HTTPError, URLError
from urllib.parse import urldefrag, urljoin, urlsplit
from urllib.request import Request, urlopen


ATTRIBUTES = {
    "a": ("href",), "area": ("href",), "link": ("href",),
    "audio": ("src",), "embed": ("src",), "iframe": ("src",),
    "img": ("src",), "script": ("src",), "source": ("src",),
    "track": ("src",), "video": ("src", "poster"),
}


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        for name in ATTRIBUTES.get(tag, ()):
            if attributes.get(name):
                self.urls.append(attributes[name].strip())

    handle_startendtag = handle_starttag


def extract_links(site_dir, site_url):
    pages = sorted(site_dir.rglob("*.html"))
    if not pages:
        raise ValueError(f"No HTML pages found in {site_dir}; build the site first")
    links = defaultdict(set)
    malformed = defaultdict(set)
    site_host = urlsplit(site_url).hostname
    for path in pages:
        relative = path.relative_to(site_dir).as_posix()
        page = "/" + (relative[:-len("index.html")] if relative.endswith("index.html") else relative)
        parser = LinkParser()
        parser.feed(path.read_text(encoding="utf-8"))
        parser.close()
        for value in parser.urls:
            try:
                parts = urlsplit(value)
                if parts.scheme.lower() in ("hthttps", "ttps") or (
                    parts.scheme.lower() in ("http", "https") and not parts.netloc
                ):
                    malformed[value].add(page)
                    continue
                if parts.scheme and parts.scheme.lower() not in ("http", "https"):
                    continue
                url = urldefrag(urljoin(urljoin(site_url, page.lstrip("/")), value)).url
                target = urlsplit(url)
                if target.scheme in ("http", "https") and target.hostname != site_host:
                    links[url].add(page)
            except ValueError:
                malformed[value].add(page)
    return links, malformed, len(pages)


def check_url(url, timeout):
    request = Request(url, headers={"User-Agent": "TemperedWorksLinkChecker/1.0"})
    try:
        with urlopen(request, timeout=timeout):
            return None
    except HTTPError as error:
        restriction = " (possibly an automated-client restriction)" if error.code in (401, 403, 405, 429) else ""
        result = f"HTTP {error.code}{restriction}"
        error.close()
        return result
    except (TimeoutError, socket.timeout):
        return "timeout"
    except URLError as error:
        reason = error.reason
        if isinstance(reason, socket.gaierror):
            return f"DNS: {reason}"
        if isinstance(reason, (TimeoutError, socket.timeout)):
            return "timeout"
        return f"network: {reason}"
    except (OSError, http.client.HTTPException, ValueError) as error:
        return f"network: {error}"


def report(site_dir, site_url, timeout):
    links, malformed, page_count = extract_links(site_dir, site_url)
    print(f"Checking {len(links)} external URLs on {page_count} pages (timeout {timeout:g}s).")
    failures = 0
    for url, pages in sorted(malformed.items()):
        failures += 1
        print(f"\nMalformed URL: {url}")
        for page in sorted(pages):
            print(f"  {page}")
    for url, pages in sorted(links.items()):
        failure = check_url(url, timeout)
        if failure:
            failures += 1
            print(f"\n{failure}: {url}")
            for page in sorted(pages):
                print(f"  {page}")
    print(f"\n{failures} destinations need review; failures do not necessarily mean broken links.")
    return 1 if failures else 0


def format_summary(text, status):
    summary = (
        "# External link check\n\n"
        "Failures need review and do not necessarily mean a link is broken. "
        "The full report is available as a workflow artifact.\n\n"
    )
    if status not in (0, 1):
        summary += f"The check did not complete (exit {status}); results may be incomplete.\n\n"
    summary += "<pre>" + html.escape(text[:100_000]) + "</pre>\n"
    if len(text) > 100_000:
        summary += "\nReport truncated; download the artifact for the complete results.\n"
    return summary


def main():
    parser = argparse.ArgumentParser(description="Check external URLs in a built Zensical site.")
    parser.add_argument("--site-dir", type=Path, default=Path("site"))
    parser.add_argument("--config", type=Path, default=Path("zensical.toml"))
    parser.add_argument("--timeout", type=float, default=10)
    parser.add_argument("--summary-report", type=Path, help="Format a saved report for a GitHub job summary")
    parser.add_argument("--check-status", type=int, help="Exit status of the check being summarised")
    args = parser.parse_args()
    if args.summary_report is not None:
        if args.check_status is None:
            parser.error("--summary-report requires --check-status")
        try:
            text = args.summary_report.read_text(encoding="utf-8", errors="replace")
            print(format_summary(text, args.check_status), end="")
            return 0
        except OSError as error:
            parser.exit(2, f"error: {error}\n")
    if args.check_status is not None:
        parser.error("--check-status requires --summary-report")
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    try:
        with args.config.open("rb") as config:
            site_url = tomllib.load(config)["project"]["site_url"]
        return report(args.site_dir, site_url, args.timeout)
    except (OSError, ValueError, KeyError) as error:
        parser.exit(2, f"error: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
