# WIP: Codespace write access to the shared agent-knowledge wiki

Branch: `codespaces/agent-knowledge-permissions` (one commit ahead of `main`,
`7dc1058`). Delete this file before merging.

## Goal

Let agents working in this repository's Codespaces propose changes back to the
shared wiki at `brabster/agent-knowledge` (push a branch, open a PR), instead
of only consuming it as a read-only submodule.

## Done so far (commit 7dc1058)

- `.devcontainer/devcontainer.json`: added
  `customizations.codespaces.repositories["brabster/agent-knowledge"]` with
  `contents`, `issues` and `pull_requests` set to `write`.
- `.gitmodules`: replaced the `.agent-system/xubuntu-workstation` submodule
  (pinned to a `copilot/...` branch) with `.agent-system/agent-knowledge`,
  pinned to `99f4015` (upstream `main` at the time of writing, PR
  brabster/agent-knowledge#7 "Migrate the wiki bundles to OKF 0.3").
- `.github/copilot/settings.json`: `{"memory": false}`, with rationale in
  `.agent-system/local/wiki/decisions/0001-knowledge-base-without-copilot-memory.md`.
- `.agent-system/local/wiki/index.md`: points at the new submodule path, links
  the ADR, adds a "plan first, wait for approval" rule.
- `AGENTS.md`: rewritten bootstrap for the new submodule, including a
  once-per-session check for whether the pin can advance.

## Observed state (Codespace `ideal-umbrella-749r9gqqcpp4`, 2026-12-30)

- `gh auth status` shows `gh` is using the Codespace `GITHUB_TOKEN`.
- `gh api repos/brabster/agent-knowledge --jq .permissions` returns
  `push: true`, so the permission grant appears to be in effect. A real push
  to agent-knowledge from this Codespace has not yet been attempted.
- The submodule was not initialised when the Codespace started (see the
  `postCreateCommand` regression below); it was initialised manually with
  `git submodule update --init -- .agent-system/agent-knowledge`.
- Upstream agent-knowledge has no open PRs and no unmerged branches; nothing
  from this repository has been pushed there yet.

## Known regressions introduced by 7dc1058

The `devcontainer.json` rewrite replaced the whole file rather than adding to
it, so two things from `main` were dropped and need restoring:

1. `"build": { "dockerfile": "Dockerfile" }` and the `Dockerfile` itself,
   which installed `webp`, `imagemagick` and `bash-completion` for the image
   optimisation plugin. `cwebp` and `convert` are absent in this Codespace.
2. `"postCreateCommand": "git submodule update --init --recursive && git config --local core.hooksPath .githooks/"`.
   Without it the submodule is not initialised and the `.githooks/pre-commit`
   hook is not active (`git config --local core.hooksPath` is unset).

## Next steps

1. Restore the `build` block, `Dockerfile` and `postCreateCommand` in
   `.devcontainer/devcontainer.json` alongside the new `customizations` block.
2. Rebuild the Codespace and confirm: submodule initialised, hooks path set,
   `cwebp`/`convert` present, `gh api .../permissions` still shows
   `push: true`.
3. Prove the write path end to end: from `.agent-system/agent-knowledge`,
   create a throwaway branch, push it, open and then close a PR with `gh`.
   Delete the branch afterwards.
4. Decide and document (in the local wiki or shared wiki) the workflow for
   proposing knowledge back: branch naming, PR expectations, and that the
   submodule pin in this repository is only advanced by a separate reviewed PR.
5. Remove this file, then open the PR for this branch against `main`.
