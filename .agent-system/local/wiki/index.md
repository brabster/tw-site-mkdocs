# Repository knowledge

This wiki holds knowledge specific to this site and complements the general workflow guidance in `.agent-system/xubuntu-workstation/docs/wiki`. Keep repository conventions here rather than in the shared submodule.

- [RSS feeds](rss.md): build, post-processing and feed requirements.

## Site link graph

Netlify writes `link-graph.json` into the published site after the build. To regenerate it locally, use Python 3.11 or later:

```sh
zensical build --strict
python3 .dev_scripts/postprocess_rss.py
python3 .dev_scripts/site_graph.py build --output site/link-graph.json
```

The graph is deterministic JSON. `pages` maps published paths to titles and category paths. Each entry in `links` has a source page, target, original `href`, kind (`link` or `resource`), query and fragment. Internal targets are site-relative paths; external targets are URLs. Links come from rendered article content, including images and embedded media, and category membership comes from post metadata. Repeated identical links are collapsed. Theme navigation, CSS, scripts, `srcset` and links generated only in the browser are not included. The graph reflects the last build, not unbuilt edits.

Check local files and HTML fragments without network access:

```sh
python3 .dev_scripts/site_graph.py check
```

To also request each distinct external HTTP(S) URL once, run `python3 .dev_scripts/site_graph.py check --external`. This makes live requests to third-party sites, can be slow, and can report temporary failures or sites that block automated requests. It does not check external fragments or non-HTTP schemes. Both checks exit nonzero when they report a problem; they do not run automatically during deployment.

For a starting point when reviewing a change, use the published path, for example:

```sh
python3 .dev_scripts/site_graph.py related /posts/2024/05/21/change-data-capture-with-aws-dms/
```

The result identifies incoming and outgoing article links and posts with shared categories. Categories are broad suggestions, not proof of a series, topic match or contradiction. Read the relevant posts and use their titles or dates to find their Markdown sources under `docs/posts` before editing. The graph alone cannot determine whether content is consistent or identify links not present in the rendered site.
