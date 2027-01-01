# Blog editorial guide

The blog uses Zensical with a Material-style theme. Posts live in `docs/posts`
and site configuration lives in [`zensical.toml`](../../../zensical.toml).

## Start with the requested scope

- For proofreading, return the highest-impact findings first. Give the
  location, why it matters to readers, and a suggested edit where useful.
  Separate factual or accessibility issues from optional style preferences
  and questions that need the author's knowledge. Do not silently rewrite
  unrelated published material.
- For a new post or a substantive revision, check the opening, technical
  claims, front matter, excerpt, images and links. Use the content discovery
  workflow below when writing or updating a post or reviewing relationships
  across posts. A scoped proofread is not a corpus review; state what was
  reviewed rather than implying broader coverage.
- For a consistency audit, use source scans to find candidates and reread
  examples in context. A matching string alone cannot establish that a title
  uses the wrong case, an image is inaccessible, or a historical claim is
  wrong today. Report which findings were confirmed and which checks were
  not run.

## Writing and proofreading

- Write in British English and follow AP style where it does not conflict
  with this guide. Use sentence case for titles. Do not introduce em dashes
  or smart quotes. When proofreading, leave existing hyphens and single or
  double quotes alone unless the author asks for those changes. Preserve
  product names, acronyms and the exact casing of code, commands and error
  messages (for example, `BigQuery`, `SQL` and `GROUP BY ALL`). Do not
  silently edit quoted material.
- Write for a general audience in a conversational voice. Lead with the
  useful point, avoid unnecessary jargon or repetition, and use headings,
  lists and formatting that help the reader. Ground advice in real experience
  and use examples or anecdotes when they clarify the point. Keep the
  author's first-person observations and explain unfamiliar terms where
  readers need them, rather than removing the technical detail.
- Check spelling, grammar and factual claims. Distinguish what the author
  observed or tested from what documentation establishes and what remains
  uncertain. Label prices, limits, compatibility and workarounds with the
  relevant date, version or setup. Do not turn a single result into a
  guarantee or update a claim without evidence. Use relevant search terms
  naturally, link to useful sources and invite feedback where it fits.
- For benchmark posts, check individual results and failure logs, round from
  raw measurements, and distinguish incomplete runs or possible causes from
  established outcomes.
- Act as an editor: suggest changes that preserve the author's voice and
  preferences. Look for useful cross-references in both directions. For
  older advice that is still useful in context, suggest a dated update
  pointing readers to the newer post, as in the
  [BigQuery costs post](../../../docs/posts/2024-02-08-pypi-downloads-danger/index.md).

## Front matter, excerpts and images

- Give authored pages a unique, useful `description` of 120 to 155
  characters, the range enforced by the
  [description tests](../../../tests/test_meta_descriptions.py). Tell readers
  what they will learn instead of repeating the title or listing keywords.
- Choose one or more categories from `categories_allowed` in `zensical.toml`.
  Category descriptions live in [`docs/category`](../../../docs/category/).
  If none fits, suggest a new category rather than adding one unasked.
- Put `<!-- more -->` after an introduction that makes sense by itself in
  listings and feeds. See [RSS feeds](rss.md) for excerpt behaviour. Some
  older posts have no marker; do not truncate them as an incidental edit.
- Follow [Adding blog images](images.md) for new or replaced images,
  including the opening image. Alt text should explain what the image
  contributes, not just say `hero image`. The caption gives all readers
  context; put essential data or conclusions in text as well. Flag legacy
  images separately rather than bulk-converting them.
- Treat [`new_post.py`](../../../new_post.py) as scaffolding, not a finished
  post. Replace its placeholder prose and images, remove unused placeholders
  and fill in missing front matter before publication.
- Working notes can stay in a post's `_notes/` directory. The site build
  excludes that directory and its contents; this does not keep them out of Git.

## Content discovery and editorial review

Use the Markdown sources as the starting point, not just categories, existing
links or rendered HTML. Categories are for browsing, not assumed series. The
prototype in PR #82 only suggests existing links and shared categories, so it
cannot find an unlinked relationship between differently categorised posts.
See the [editorial review history](editorial-review-history.md) for prior
coverage and examples, not as evidence of current coverage.

1. Before writing or updating a post, list the current sources with
   `find docs -type f -name '*.md' | sort`. Include relevant topic pages and
   check `docs/posts` for `draft: true` metadata. Normally compare published
   posts across all categories; include drafts in the private review when
   useful, but label them and do not link readers to them before publication.
   Record the files covered, exclusions and date or revision of the review.
2. Read every post in scope, in manageable batches. Record each source path,
   date, topics, main claims and supporting passages. Compare the records across
   the whole scope for shared problems, follow-ups, gaps and changed advice.
   Reconcile the records with the inventory so no file is silently omitted.
   If a batch fails or a source read is truncated, retry in smaller batches or
   report the unreviewed files; an inventory alone is not a content review.
   Search the sources for topic terms and existing links as an additional check,
   not as a filter for which posts can be related.
3. For each candidate, identify both source passages, the proposed link
   direction or reading order, existing links and why it helps. Flag possible
   inconsistencies as questions, not established contradictions. Reread the
   full relevant passages and check context and current facts before editing.
   Summaries and model output can omit nuance and cannot prove completeness.
   Check existing links in both directions before proposing a missing one.
   Verify date-sensitive claims against primary sources where possible; if using
   a secondary source, verify it is accessible and disclose that limitation.
4. Propose a short curated page only where it gives readers a useful journey:
   explain the goal, suggest an order and mark optional detours. Contextual
   links may be sufficient for a smaller thread. Keep suggestions for author
   approval; make approved reader-facing edits separately from link checking.
5. On each post change, refresh its record and compare it with the corpus;
   periodically repeat the inventory and cross-corpus comparison to catch
   additions, deletions and relationships missed earlier. Record what was
   reviewed and what remains uncertain instead of treating a stale index as
   authoritative. A temporary set of source-based summaries is enough to start;
   add a persistent index or dependency only if this becomes impractical.
6. Record substantive changes to published content or reading guides in
   [the change log](../../../docs/change-log.md), dated and linked to the
   affected pages and, where useful, the change diff. Keep routine typo fixes
   out of the log.

An external model such as Gemini can help compare batches, but check its current
context and upload limits, terms, retention, access controls and permitted use
before sending anything. Do not upload drafts, private material or analytics
without the author's approval; even public content should be checked against
the service's terms. Retrieval or summaries do not establish full coverage.
Google Search Console data for a verified site can suggest searches and pages
readers find, but omits unindexed or low-traffic content and cannot replace
source review. Check access and privacy before sharing search data externally.

## Publishing and checking links

- The change log is a published page, not a blog post. `zensical.toml` keeps
  `change-log.md` out of navigation with `not_in_nav` and links to
  `/change-log/` from the copyright footer. Preserve both properties when
  changing site navigation; hiding a page from navigation does not make it
  private.
- Link to post Markdown sources using relative paths, as in the change log.
  Post directory dates can differ from front-matter dates, which Zensical
  uses in post URLs. Do not construct a published URL from a directory name.
  When retitling a published post, check its existing URL, keep its
  publication date and retain or set `slug` to the existing URL segment.
  Verify that the existing URL still renders after the change. See the
  [dbt 1.8 post](../../../docs/posts/2024-05-12-dbt-1.8-breaks-on-update/index.md)
  for a title and slug that deliberately differ.
- Use a commit permalink for a repository file that illustrates a historical
  example. If a change renames or removes a file, search unchanged content
  for references to the old path, including GitHub links. The
  [Codespaces retrospective](../../../docs/posts/2025-06-07-my-year-with-github-codespaces/index.md#example-setup)
  shows how to keep a historical example readable after the live files change.
- After editing links or navigation, run the build sequence in [RSS feeds](rss.md)
  and check the rendered pages and link targets, including the footer and a
  nested post where relevant. Check that external links reach the intended
  sources; report links that could not be verified rather than claiming they
  work. A successful build alone is not proof that every destination works.
  See [External link checks](../../../README.md#checking-external-links) for
  checker coverage and CI reports. A failed request needs investigation, not
  automatic treatment as a broken link.
- When formatting conveys meaning, verify the structure in the generated HTML
  or deploy preview. For example, check that grouped portfolio links render
  as child list items rather than top-level bullets. A passing build and
  correct link targets do not verify nesting.
- For inline table graphics, use consistent scales and aligned baselines,
  retain readable values and accessible labels, and explain ordering. Check
  alignment in the rendered table at normal and narrow widths; variable-width
  labels can shift right-aligned bars.
