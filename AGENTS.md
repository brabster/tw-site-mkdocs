# Agent bootstrap

- Read `.github/copilot-instructions.md` for this blog's writing and publishing requirements.
- If `.agent-system/agent-knowledge` is not initialized, run `git submodule update --init -- .agent-system/agent-knowledge`; stop and report if that fails.
- At session start, read `index.md`, `README.md`, `steering/agent-bootstrap-rules.md`, and `steering/session-workflow.md` under `.agent-system/agent-knowledge/wiki/`.
- Then read `.agent-system/local/wiki/index.md` if it exists. Local knowledge and policy take precedence over shared guidance.
- Once per work session, check whether the shared wiki pin can advance. Check GitHub only if authorized; otherwise use any cached upstream `main` ref and say that freshness is unverified. If a newer descendant is known, suggest a pin-update PR and summarize relevant changes if available. Keep working from the existing pin unless the user approves an update.
- The local wiki supplements the shared wiki with site-specific knowledge. Apply shared guidance only where relevant; do not treat general workflow guidance as blog requirements.
