# Protocol: Documentation

Aligns with abstract: **Document** (`protocols/abstract/document.md`).

## Project context

See [`project.md`](project.md). **Project-specific rules:** [`rules/project/README.md`](rules/project/README.md). Touch `README.md`, `docs/`, and similar; not application source under `src/` (unless the user explicitly widens scope).

## Applicable rules

[Python — documentation](rules/python/documentation.md), [code style](rules/python/code-style.md) for readable prose/examples; [Python README](rules/python/README.md). For architecture docs, align with [Design README](rules/design/README.md) (use **design.md** protocol for design-only specs). **Project:** [rules/project/README.md](rules/project/README.md).

## When to use

The user wants **documentation** created or updated **without altering** application **source code** (`src/`). For design specs without user-guide intent, **design.md** may be narrower.

## Steps

1. Align docs with current code and project config (e.g. `pyproject.toml`, `Makefile`); do not document commands that do not exist unless you add them in the same doc pass.
2. After edits, reread changed sections for consistency.
3. If behavior is unclear from code, say so in the doc or ask briefly—do not change application source to “make the doc true” here.
