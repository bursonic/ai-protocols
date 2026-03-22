# Protocol: Testing

Aligns with abstract: **Testing** (`protocols/abstract/testing.md`).

## Project context

See [`project.md`](project.md). **Project-specific rules:** [`rules/project/README.md`](rules/project/README.md) ([testing expectations](rules/project/project-context.md#testing-expectations)). This protocol is **execution-only** (no edits). Use the test runner documented in [project context](rules/project/project-context.md) (e.g. `pytest`).

## Applicable rules

[Testing README](rules/testing/README.md) — [test pyramid](rules/testing/test-pyramid.md), [fast feedback](rules/testing/fast-feedback.md), [determinism](rules/testing/determinism.md), [failure clarity](rules/testing/failure-clarity.md), [CI enforcement](rules/testing/ci-enforcement.md), [independent tests](rules/testing/independent-tests.md).

## When to use

The user wants tests **run** and **results reported** with **no code or config changes** (validation only). For fixing failing tests, adding tests, or changing implementation, use **Coding** (or **Planning** to chain Testing → Coding).

## Steps

1. Use the project’s documented test command and environment ([project context](rules/project/project-context.md)).
2. Scope to `tests/` or a single file/node if the user asked.
3. Report pass/fail/skip, failures with test name and traceback pointers; note blocks (e.g. sibling-package import or API drift vs **`domain-core`** / **`adapters-lib`** / **`event-contracts`**) without modifying the repo.
