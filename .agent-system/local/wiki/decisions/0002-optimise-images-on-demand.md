---
{
  "type": "Decision",
  "title": "Optimise images on demand",
  "description": "Optimise individual blog images when needed instead of running a bulk converter or enforcing one format with a Git hook.",
  "tags": ["decisions", "adr", "images", "performance"],
  "generated": {"by": "github-copilot-cli/1.0.129", "at": "2026-12-31T09:54:06Z"}
}
---

# ADR 0002: Optimise images on demand

## Context

The [Codespaces retrospective](../../../../docs/posts/2025-06-07-my-year-with-github-codespaces/index.md#example-setup)
describes the Dockerfile and Git hook used during the MkDocs era. It records
why those tools were added, not how to set up the current Zensical site.

A 31 December 2026 inventory found 164 tracked images under `docs`, including
154 WebP files. Only four images were 500 KiB or larger, all GIFs. The
[old converter](../../../../.dev_scripts/optimise_images.sh) only handles
PNG and JPG files, and deletes the originals without updating references.
The [pre-commit hook](../../../../.githooks/pre-commit) scans the whole
`docs` tree for text matching JPG or PNG patterns, rather than checking
changed images or how they affect a page.

## Decision

Optimise individual images as needed. For a new or changed image, choose its
format and dimensions for the page it appears on, check that it stays legible,
and verify the rendered page. Keep existing regression checks for image
dimensions and loading behaviour.

Do not run the bulk converter or enable the old image hook. Keep the current
Codespace setup rather than restoring the Dockerfile or startup command for
image tooling. This decision does not change repository access permissions.

## Alternatives

- Restore the old converter and hook. Rejected because neither addresses the
  largest existing images, and the converter can leave broken references.
- Add an automatic conversion step to the site build. Deferred because the
  inventory does not show a broad need that justifies extra build tooling.

## Consequences

There is no new build dependency or automatic format enforcement. Authors
must check images when they add or replace them. Investigate individual GIFs
if their pages show a loading problem; revisit automation if oversized images
become a recurring problem that individual checks do not catch.
