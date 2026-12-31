# Editorial review history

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

## Consistency audit, 31 December 2026

Scanned 62 authored Markdown sources, including 48 published posts and
two drafts. The drafts were counted but excluded from publication checks.
This was a source scan with targeted close reading, not a full prose edit,
image inspection, rendered-site check or verification of external links and
technical claims.

- Two published posts were uncategorised:
  [the Chrome update](../../../docs/posts/2024-10-20-google-chrome-oct-15-update-break/index.md)
  and [the GROUP BY ALL article](../../../docs/posts/2025-05-29-group-by-all-solves-a-really-annoying-sql-problem/index.md).
  Existing category values passed the allow-list check. The scan found a
  unique description of 120 to 155 characters in each of the 60 non-draft
  sources; this was a front-matter check, not a rendered metadata test.
- Five posts from 2018 and 2019 lacked an excerpt marker. Standalone images
  were common, including the opening image labelled `hero image` in the
  GROUP BY ALL article. The post scaffold itself starts with placeholder
  imagery and omits the description and categories. These are checks for
  new work, not an instruction to normalise the archive.
- Title case appears in older posts such as
  [the laptop build introduction](../../../docs/posts/2024-02-27-automated-laptop-build-intro/index.md).
  Do not treat capitalised SQL, product names or literal messages as style
  errors. A later update in the BigQuery costs post contains a curly
  apostrophe; keep legacy punctuation nits separate from substantive issues.
