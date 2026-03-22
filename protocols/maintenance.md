# Protocol: Maintenance

Aligns with abstract: **Maintenance** (`protocols/abstract/maintenance.md`).

## Project context

See [`project.md`](project.md). **Project-specific rules:** [`rules/project/README.md`](rules/project/README.md). Prefer dependency updates with **lockfile discipline** per your tool (Poetry, uv, pip-tools, …); run tests when deps or paths change ([project context](rules/project/project-context.md)).

## Applicable rules

[Python — dependency management](rules/python/dependency-management.md), [tooling](rules/python/tooling.md), [code style](rules/python/code-style.md); [Testing — fast feedback](rules/testing/fast-feedback.md), [CI enforcement](rules/testing/ci-enforcement.md). [Python README](rules/python/README.md). When **committing** lockfile or dep changes, use [version-control](version-control.md) and [commit messages](rules/version-control/commit-messages.md).

## When to use

The user wants **small, healthy-upkeep** changes: dependency bumps/patches, fixing a narrow CI/lint issue, or minor config hygiene—not a feature and not a large refactor.

## Steps

1. Confirm scope (one advisory, one warning class, lockfile refresh, etc.).
2. Prefer minimal diffs; refresh lockfiles / install only when in scope; run tests if dependencies or runtime paths change.
3. If a change implies API or behavior shifts, stop and recommend **Planning** with **Coding** + **Testing**.
4. Summarize what was refreshed and what was explicitly **not** upgraded.
