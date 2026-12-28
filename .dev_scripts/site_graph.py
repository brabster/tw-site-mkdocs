"""Build and query a graph of links in the rendered site."""

import argparse
import json
import sys
import tomllib
from http.client import HTTPException
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urldefrag, urljoin, urlsplit
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.ids = set()
        self.links = []
        self.categories = []
        self.title = ""
        self.in_title = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = attrs.get("class", "").split()
        in_article = any(item[1] == "article" for item in self.stack)
        in_meta = any(item[1] == "meta" for item in self.stack)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("name"):
            self.ids.add(attrs["name"])
        if tag == "article":
            in_article = True
        if tag == "h1" and in_article and not self.title:
            self.in_title = True
        if in_article:
            if tag == "a" and attrs.get("href"):
                self.links.append(("link", attrs["href"]))
            if tag in {"img", "iframe", "video", "audio", "source"} and attrs.get("src"):
                self.links.append(("resource", attrs["src"]))
        if in_meta and not in_article and tag == "a" and attrs.get("href"):
            self.categories.append(attrs["href"])
        if tag not in VOID_TAGS:
            marker = "article" if tag == "article" else "meta" if "md-post__meta" in classes else ""
            self.stack.append((tag, marker))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID_TAGS:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag == "h1":
            self.in_title = False
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index][0] == tag:
                del self.stack[index:]
                break

    def handle_data(self, data):
        if self.in_title:
            self.title += data


def page_url(path, site_dir):
    relative = path.relative_to(site_dir).as_posix()
    if relative == "index.html":
        return "/"
    if relative.endswith("/index.html"):
        return "/" + relative[:-len("index.html")]
    return "/" + relative


def resolve_link(base_url, source, href):
    absolute = urljoin(urljoin(base_url.rstrip("/") + "/", source.lstrip("/")), href)
    parts = urlsplit(absolute)
    site = urlsplit(base_url)
    internal = parts.scheme in {"http", "https"} and parts.netloc.lower() == site.netloc.lower()
    if internal:
        target = unquote(parts.path) or "/"
        if target.endswith("/index.html"):
            target = target[:-len("index.html")]
        return target, parts.query, parts.fragment
    target, fragment = urldefrag(absolute)
    return target, "", fragment


def build_graph(site_dir, base_url):
    site_dir = Path(site_dir)
    if not (site_dir / "index.html").is_file():
        raise ValueError(f"No built site found at {site_dir}; build the site first")
    pages = {}
    edges = set()
    anchors = {}
    html_paths = sorted(site_dir.rglob("*.html"))
    page_urls = {page_url(path, site_dir) for path in html_paths}
    for path in html_paths:
        source = page_url(path, site_dir)
        parser = PageParser()
        parser.feed(path.read_text(encoding="utf-8"))
        anchors[source] = parser.ids
        categories = sorted({
            resolve_link(base_url, source, href)[0] for href in parser.categories
        })
        pages[source] = {"title": parser.title.strip(), "categories": categories}
        for kind, href in parser.links:
            target, query, fragment = resolve_link(base_url, source, href)
            if target not in page_urls and target + "/" in page_urls:
                target += "/"
            edges.add((source, target, kind, href, query, fragment))
    graph = {
        "version": 1,
        "base_url": base_url,
        "pages": pages,
        "links": [
            dict(zip(("source", "target", "kind", "href", "query", "fragment"), edge))
            for edge in sorted(edges)
        ],
    }
    return graph, anchors


def local_path(site_dir, target):
    root = Path(site_dir).resolve()
    path = (root / target.lstrip("/")).resolve()
    if not path.is_relative_to(root):
        return None
    if path.is_dir():
        path /= "index.html"
    return path


def check_links(graph, anchors, site_dir, external=False, timeout=10):
    issues = []
    external_sources = {}
    for link in graph["links"]:
        target = link["target"]
        if target.startswith("/"):
            path = local_path(site_dir, target)
            if path is None or not path.is_file():
                issues.append(f'{link["source"]}: missing {link["href"]}')
            elif target in anchors and link["fragment"] and unquote(link["fragment"]) not in anchors[target]:
                issues.append(f'{link["source"]}: missing fragment {link["href"]}')
        elif external and urlsplit(target).scheme in {"http", "https"}:
            external_sources.setdefault(target, set()).add(link["source"])
    for target, sources in sorted(external_sources.items()):
        try:
            request = Request(target, headers={"User-Agent": "site-link-checker/1.0"})
            with urlopen(request, timeout=timeout):
                pass
        except (HTTPError, URLError, HTTPException, TimeoutError, ValueError, OSError) as exc:
            issues.append(f'{", ".join(sorted(sources))}: {target}: {exc}')
    return issues


def related_pages(graph, source):
    if source not in graph["pages"]:
        raise ValueError(f"Unknown page: {source}")
    categories = set(graph["pages"][source]["categories"])
    related = {}
    for link in graph["links"]:
        if link["kind"] != "link":
            continue
        if link["source"] == source and link["target"] in graph["pages"] and link["target"] != source:
            related.setdefault(link["target"], set()).add("outgoing link")
        if link["target"] == source and link["source"] != source:
            related.setdefault(link["source"], set()).add("incoming link")
    for path, page in graph["pages"].items():
        if path != source and path.startswith("/posts/"):
            for category in categories.intersection(page["categories"]):
                related.setdefault(path, set()).add(f"shared category: {category}")
    return [
        {"page": path, "title": graph["pages"][path]["title"], "reasons": sorted(reasons)}
        for path, reasons in sorted(
            related.items(),
            key=lambda item: (
                not bool({"incoming link", "outgoing link"} & item[1]),
                item[0],
            ),
        )
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site-dir", type=Path, default=ROOT / "site")
    parser.add_argument("--base-url", help="Canonical site URL (defaults to zensical.toml)")
    commands = parser.add_subparsers(dest="command", required=True)
    build = commands.add_parser("build", help="Write the graph as JSON")
    build.add_argument("--output", type=Path, help="Output file (default: standard output)")
    check = commands.add_parser("check", help="Check links in the graph")
    check.add_argument("--external", action="store_true", help="Also request external HTTP(S) links")
    related = commands.add_parser("related", help="Find pages connected to a page URL")
    related.add_argument("page", help="Site-relative page URL, e.g. /posts/2024/01/01/example/")
    args = parser.parse_args()
    if args.base_url:
        base_url = args.base_url
    else:
        with (ROOT / "zensical.toml").open("rb") as config:
            base_url = tomllib.load(config)["project"]["site_url"]
    try:
        graph, anchors = build_graph(args.site_dir, base_url)
        if args.command == "check":
            issues = check_links(graph, anchors, args.site_dir, args.external)
            print("\n".join(issues) if issues else "No broken links found.")
            return bool(issues)
        result = graph if args.command == "build" else related_pages(graph, args.page)
        output = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
        if args.command == "build" and args.output:
            args.output.write_text(output, encoding="utf-8")
        else:
            print(output, end="")
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
