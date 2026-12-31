# Repository knowledge

This wiki holds knowledge specific to this site and complements the general workflow guidance in `.agent-system/agent-knowledge/wiki`. Keep repository conventions here rather than in the shared submodule.

- [RSS feeds](rss.md): build, post-processing and feed requirements.
- [Adding blog images](images.md): follow this when the author adds an image file or asks to add one to a post.
- [Decisions](decisions/index.md): local decisions about Copilot memory and image optimisation.

## Planning and interaction

Before implementation, offer a plan for review and wait for approval unless
the user has explicitly authorised implementation. Apply this to straightforward
tasks as well as complex ones. This takes precedence over shared guidance that
permits proceeding immediately for narrow tasks.

## Content discovery and editorial review

Use the Markdown sources as the starting point, not just categories, existing
links or rendered HTML. Categories are for browsing, not assumed series. The
prototype in PR #82 only suggests existing links and shared categories, so it
cannot find an unlinked relationship between differently categorised posts.

### Workflow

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

### Publishing and checking links

- The change log is a published page, not a blog post. `zensical.toml` keeps
  `change-log.md` out of navigation with `not_in_nav` and links to
  `/change-log/` from the copyright footer. Preserve both properties when
  changing site navigation; hiding a page from navigation does not make it
  private.
- Link to post Markdown sources using relative paths, as in
  [the change log](../../../docs/change-log.md). Post directory dates can differ
  from front-matter dates, which Zensical uses in post URLs. Do not construct a
  published URL from a directory name.
- After editing links or navigation, run the build sequence in [RSS feeds](rss.md)
  and check the rendered pages and link targets, including the footer and a
  nested post where relevant. Check external sources separately; report links
  that could not be verified rather than claiming they work. A successful build
  alone is not proof that every destination works.

### Editorial review history

The [earlier inventory](https://github.com/brabster/tw-site-mkdocs/pull/82#issuecomment-8012980693)
reported reading 48 published posts. On 28 December 2026 its 48 filenames
matched the current `docs/posts/*/index.md` inventory; the two excluded files
were the Gradle draft and the `TBC` dbt field-report draft. This check verifies
the file list, not the completeness of that earlier reading or every semantic
relationship. The suggestions below were targeted source checks, not a new
full-corpus review. Refresh the inventory when content changes. The CDC guide,
forward links, primary-key introduction and security, Codespaces and cloud-cost
connections described below were subsequently added.

1. **CDC journey and forward links.** The
   [DMS setup](../../../docs/posts/2024-05-21-cdc-with-aws-dms/index.md)
   promises transaction examples (lines 201-203), followed by
   [exploring transactions](../../../docs/posts/2024-05-28-exploring-transactions-in-cdc/index.md)
   and [disambiguation](../../../docs/posts/2024-06-04-disambiguating-transactions-in-change-data-capture/index.md).
   [Latest and historical state](../../../docs/posts/2024-06-30-cdc-latest-and-historical/index.md)
   raises the historical-query problem (lines 186-188), addressed in
   [time travelling](../../../docs/posts/2024-08-15-time-travel-change-data-capture/index.md)
   (lines 284-290). The [CDC guide](../../../docs/guides/change-data-capture.md)
   provides the reading order and forward links connect the posts. It offers
   [primary-key changes](../../../docs/posts/2024-06-12-breaking-cdc-with-primary-keys/index.md)
   as a detour. Its introduction now acknowledges the before-image columns
   discussed later, without claiming they solve every use case.
2. **Security follow-up.** The
   [2024 pip assessment](../../../docs/posts/2024-05-18-handling-cve-2018-20225/index.md)
   says the author does not use a private index or `--extra-index-url`
   (lines 61-65). The
   [2025 demonstration](../../../docs/posts/2025-12-06-how-to-get-pwned-with---extra-index-url/index.md)
   (lines 14-16) discusses the risk in another setup. A forward update connects
   them without presenting the original assessment as a contradiction.
3. **Development environments.** The
   [Codespaces introduction](../../../docs/posts/2024-04-23-codespaces/index.md)
   ends with early impressions (lines 119-121); the
   [one-year review](../../../docs/posts/2025-06-07-my-year-with-github-codespaces/index.md)
   already links back and adds practical drawbacks (lines 11-17). A forward
   update now connects them. Separately, the
   [laptop-build introduction](../../../docs/posts/2024-02-27-automated-laptop-build-intro/index.md)
   could point forward to its [conclusion](../../../docs/posts/2024-03-01-automated-laptop-build-conclusion/index.md)
   (lines 11-12). A broader page could compare local and cloud environments
   without implying one replaces the other.
4. **Cloud costs.** The
   [BigQuery cost story](../../../docs/posts/2024-02-08-pypi-downloads-danger/index.md),
   [quotas follow-up](../../../docs/posts/2024-02-16-bigquery-quotas/index.md)
   and [2025 defaults](../../../docs/posts/2025-07-17-bigquery-will-be-safer-by-default/index.md)
   already link to one another. A cost-control journey now includes the distinct
   [AWS billing investigation](../../../docs/posts/2025-02-09-using-aws-billing-to-track-down-lost-resources/index.md)
   (lines 14-23), which also links to the CDC setup. Check current provider
   guidance before repeating dated prices or defaults. That investigation
   promises a separate post about CDC costs (line 16), a possible content gap
   to check against newer sources before commissioning it.
- [External link checks](../../../README.md#checking-external-links): coverage, review and CI reports. A failed request needs investigation, not automatic treatment as a broken link.
- [Dependency updates](../../../README.md#checking-external-links): CI, Netlify and development setup upgrade Python dependencies and log resolved versions; Dependabot proposes GitHub Actions updates. Auto-merge depends on repository settings and required branch-protection checks.
