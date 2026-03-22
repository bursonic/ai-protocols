# Protocol: Research

Aligns with abstract: **Research** (`protocols/abstract/research.md`).

## Project context

See [`project.md`](project.md). **Project-specific rules:** [`rules/project/README.md`](rules/project/README.md).

## Applicable rules

Use rules as **read-only** guidance when explaining the codebase: [Python — structure](rules/python/structure.md), [Python — imports](rules/python/imports.md); [Design — layered separation](rules/design/layered-separation.md), [Design — dependency direction](rules/design/dependency-direction.md). Full indexes: [Python](rules/python/README.md), [Design](rules/design/README.md).

## When to use

The user wants information gathered and analyzed **without modifying any project artifacts** (no file creates/edits/deletes anywhere in the repo).

## Steps

1. Restate the question in one sentence; note assumptions if scope is implicit.
2. Search and read under the source tree, tests, and `docs/` / `README.md` as relevant ([project context](rules/project/project-context.md); template uses `src/example_service/`, `src/main.py`).
3. Answer with evidence: paths, symbols, or short citations; mark uncertainties.
4. Do not change the repository; do not apply drive-by fixes.
