---
{
  "type": "Decision",
  "title": "Knowledge base without Copilot memory",
  "description": "Disable Copilot cross-session memory for this repository and keep durable agent guidance in the shared and local wikis.",
  "tags": ["decisions", "adr", "memory", "knowledge"],
  "generated": {"by": "human:brabster", "at": "2026-12-30T17:15:00Z"},
  "stale_after": "2027-06-30T00:00:00Z"
}
---

# ADR 0001: Knowledge base without Copilot memory

## Context

This repository adopted the shared `brabster/agent-knowledge` wiki as a
submodule at `.agent-system/agent-knowledge`, replacing the earlier pilot pin
to `xubuntu-workstation`. The shared
[memory governance](../../../agent-knowledge/wiki/steering/memory-governance.md)
page recommends that consumers decide explicitly whether Copilot memory remains
a second, unreviewed channel for durable guidance alongside the wikis.

Before this decision, Copilot memory held repository conventions (for example
RSS feed rules and post URL behaviour) that were not all mirrored in the local
wiki and could not be reviewed or versioned with the content they described.

## Decision

Disable Copilot memory for this repository by setting `"memory": false` in
`.github/copilot/settings.json`. The shared wiki and `.agent-system/local/wiki/`
are the only durable sources of agent guidance. Knowledge worth keeping is
proposed at session close and added to the local wiki by pull request.

This applies to the repository settings file only. It does not delete memories
already stored, and memory text already loaded into an open conversation
remains there until that conversation ends.

## Alternatives

- Keep memory enabled and treat it as a convenience cache. Rejected because
  stored facts drift from the wiki and bypass the review that other guidance
  receives.
- Disable memory per session with a command-line flag. Rejected because it is
  easy to forget and does not travel with the repository.

## Consequences

- Durable guidance is reviewable through diffs and git history.
- Agents must read the relevant wiki pages instead of relying on recall, and
  the session-close capture step becomes the main way knowledge persists.
- Reconsider if memory gains an approval-gated workflow tied to the pinned
  wiki revision, or if evidence shows wiki-only retrieval materially harms
  task quality.
