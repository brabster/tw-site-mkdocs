# Codespace handoff: Shared agent knowledge

Branch: `codespaces/agent-knowledge-permissions`. Remove this handoff and
its patch from the branch before merging it into the blog's main branch.

## What is ready

- The local wiki documents on-demand image optimisation, including ADR 0002
  and reviewed research findings. Leave published images alone. Do not restore
  the old Dockerfile, startup command or image hook for this work.
- The [shared draft patch](.agent-system/local/wiki/work/agent-knowledge-trial.patch)
  includes three guidance changes, three corresponding evaluation scenarios
  and a Python cache ignore rule. The four integrity tests passed; the scenarios
  have not been tested with a live agent.
- The blog still records shared commit `99f4015f146a59b0c6036e6ec7188ecc3e94bea2`.
  The shared draft is a local trial, not a change to that pin. The raw
  research uploads and generated Git LFS hook wrappers were not committed.

## Resume in the other Codespace

1. Update the blog branch and run these commands from its root. Start with a
   clean shared checkout and no existing `docs/consumer-knowledge-trial`
   branch. If that branch already exists, inspect it before applying anything.

   ```sh
   git submodule update --init -- .agent-system/agent-knowledge
   git -C .agent-system/agent-knowledge switch -c docs/consumer-knowledge-trial \
     99f4015f146a59b0c6036e6ec7188ecc3e94bea2
   git -C .agent-system/agent-knowledge am \
     "$(pwd)/.agent-system/local/wiki/work/agent-knowledge-trial.patch"
   (cd .agent-system/agent-knowledge && python3 -m unittest discover -s tests -v)
   ```

2. Verify Git write access without creating a branch on GitHub:

   ```sh
   git -C .agent-system/agent-knowledge push --dry-run --no-verify origin \
     HEAD:refs/heads/docs/consumer-knowledge-trial
   ```

   In the previous Codespace this returned HTTP 403, even though repository
   metadata reported `push: true`. That Codespace was created before the
   additional grant was committed. GitHub only offers the grant when creating
   a Codespace from a branch containing the configuration; rebuilding an
   existing Codespace does not grant access.

3. If the dry run passes and the draft is ready to publish, push
   `docs/consumer-knowledge-trial` to `brabster/agent-knowledge` and open its
   PR there. Do not stage the blog's changed submodule pointer. Advance the
   pin through a separate reviewed change after the shared PR merges.
