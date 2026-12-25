# Git safeguards

1. Inspect `git status --short --branch`, `git diff --stat` and `git diff --cached --stat`. Identify pre-existing edits and untracked work. Stop on overlap that cannot be safely reconciled. Avoid reset, clean, restore, stash or checkout that could hide or discard work.
2. Work on an isolated topic branch under team policy. For a clean worktree use `git switch -c feature/REQ-123-checkout` with a unique name when authorized. Never move another person's edits across branches without agreement.
3. Review path-scoped diffs, staged changes and new files. Run `git diff --check`, `git diff --cached --check`, `scripts/check-secrets` and `scripts/check-git`. The latter checks the current branch, merge conflicts and tracked sensitive paths. Set `SDLC_PROTECTED_BRANCHES` to additional comma-separated exact names.
4. Stage named, related paths only when requested. Include the requirement ID in commit subjects and PRs, plus evidence, migration order and rollback in the PR body. Recommend independent PR review. Never commit or push automatically. Require explicit authorization for force pushes, protected branch changes or shared history rewrites. Prefer a corrective commit.

Local checks cannot enforce remote branch policy. Require host-side protections and CI for shared branches.
