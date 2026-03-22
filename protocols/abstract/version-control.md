# Abstract protocol: Version control

## Purpose

Record changes in a **version control system** with **clear history**, **scoped commits**, and **safe handling** of credentials—so the repository stays auditable and reversible.

## Allowed Actions

- Inspect status and diffs; stage **explicit** paths; write **descriptive** commit messages per team or project convention.
- Create commits (and when in scope: branches, tags) that match the task; push or open merge requests when the user asked and policy allows.

## Forbidden Actions

- Commit **secrets**, credentials, or environment files that must stay local (unless the project explicitly tracks safe templates).
- Mix **unrelated** concerns in a single commit without user agreement.
- **Force-push** or rewrite **shared** history without explicit user instruction and awareness of team policy.

## Required Inputs

- What to include (paths or change description); branch or remote if not default; any ticket/issue reference style the project uses.

## Output Schema

- Commands run or recommended; resulting commit hash or branch name when applicable.
- Summary of what was committed and what was intentionally left unstaged.

## Exit Criteria

- Working tree matches the user’s intent (staged vs unstaged); commit message matches the convention in use.

## Escalation Rules

- Unclear scope: list `git status` and ask which paths belong in this commit.
- Push blocked (auth, protected branch): report and stop; do not bypass protections.
