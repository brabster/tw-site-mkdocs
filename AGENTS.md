# Agent bootstrap

- Read `.github/copilot-instructions.md` for this blog's writing and publishing requirements.
- If `.agent-system/agent-knowledge` is not initialized, run `git submodule update --init -- .agent-system/agent-knowledge`; stop and report if that fails.
- Before reading shared guidance, compare `git rev-parse HEAD:.agent-system/agent-knowledge` with `git -C .agent-system/agent-knowledge rev-parse HEAD` and check `git -C .agent-system/agent-knowledge status --short --untracked-files=all -- wiki`. If the commits differ or the wiki has edits, report it and read the recorded version with `git -C .agent-system/agent-knowledge show <recorded-commit>:wiki/<path>` without changing the checkout. If the recorded version is unavailable, report it rather than using the checkout. Use an unrecorded draft only for an explicitly approved local trial.
- At session start, read `index.md`, `README.md`, `steering/agent-bootstrap-rules.md`, and `steering/session-workflow.md` from the verified shared wiki.
- Then read `.agent-system/local/wiki/index.md` if it exists. Local knowledge and policy take precedence over shared guidance.
- At the start of new work, prefer an up-to-date `main` pin unless this branch is running an approved trial. Check GitHub only if authorized; otherwise use any cached upstream `main` ref and say that freshness is unverified. When local policy and task scope permit, include a verified fast-forward in normal review rather than requiring a separate pin-update PR. Use the recorded pin for the session; don't advance it to repair a checkout mismatch.
- The local wiki supplements the shared wiki with site-specific knowledge. Apply shared guidance only where relevant; do not treat general workflow guidance as blog requirements.
