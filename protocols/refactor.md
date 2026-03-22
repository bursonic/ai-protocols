# Protocol: Refactor

Aligns with abstract: **Refactor** (`protocols/abstract/refactor.md`).

## Project context

See [`project.md`](project.md). **Project-specific rules:** [`rules/project/README.md`](rules/project/README.md).

## Applicable rules

[Python — code style](rules/python/code-style.md), [structure](rules/python/structure.md); [Design — single responsibility](rules/design/single-responsibility.md), [dependency direction](rules/design/dependency-direction.md); [Testing — behavior over implementation](rules/testing/behavior-over-implementation.md), [independent tests](rules/testing/independent-tests.md). Indexes: [Python](rules/python/README.md), [Design](rules/design/README.md), [Testing](rules/testing/README.md).

## When to use

The user wants **internal structure improved** with **no intentional change to external behavior** (APIs, outputs, semantics). Not for bug fixes that change behavior—use **Coding**.

## Steps

1. Lock scope (files/modules) and confirm “behavior unchanged” as the bar.
2. Restructure using existing tests as guardrails; update tests only to follow moves/renames, not to change expectations unless exposing a pre-existing spec bug (then flag **Planning**).
3. Run tests for affected areas using the project’s documented command ([project context](rules/project/project-context.md)); report results.
4. Summarize structural changes; avoid mixing in features or drive-by behavior tweaks.
