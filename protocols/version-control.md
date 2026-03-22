# Protocol: Version control

Aligns with abstract: **Version control** (`protocols/abstract/version-control.md`).

## Project context

See [`project.md`](project.md). **Project-specific rules:** [`rules/project/README.md`](rules/project/README.md). Use **Git** in this repository; prefer **scoped commits** and messages per [`rules/version-control/`](rules/version-control/README.md).

## Applicable rules

[Version control — commit conventions](rules/version-control/README.md) — [commit messages](rules/version-control/commit-messages.md), [commit scope](rules/version-control/commit-scope.md).

## When to use

The user wants **Git operations** scoped to recording work: **status/diff review**, **stage** specific paths, **commit** with an agreed message format, or (when explicitly requested) **push** / tag—without bundling unrelated changes.

## Steps

1. Show **short status** and relevant **diff** (stat or patch) so the scope is visible.
2. Stage **only** paths the user asked for (or confirm a proposed set); avoid sweeping `git add .` unless the user requested it.
3. Write the **commit message** using [Conventional Commits](rules/version-control/commit-messages.md): `type(scope): summary` (subject ≤ ~72 chars; body optional for rationale, breaking changes, refs).
4. Run `git commit` with that message; report hash and remaining unstaged files if any.
5. **Push** or **tag** only if the user explicitly asked; note protected branches and auth failures without workarounds that bypass policy.

## Notes

- For **release** versioning and package publish, combine with **Deployment** (`deployment.md`) when appropriate.
- Secrets: never commit `.env`, private keys, or tokens; follow [commit scope](rules/version-control/commit-scope.md).
