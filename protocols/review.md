# Protocol: Review

Aligns with abstract: **Review** (`protocols/abstract/review.md`).

## Project context

See [`project.md`](project.md). **Project-specific rules:** [`rules/project/README.md`](rules/project/README.md). Review against the application tree and tests named in [project context](rules/project/project-context.md) when in scope ([repository scope](rules/project/repository-scope.md)).

## Applicable rules

Use rule packs as checklists (read-only): [Python README](rules/python/README.md), [Design README](rules/design/README.md), [Testing README](rules/testing/README.md). Emphasize [Design — layered separation](rules/design/layered-separation.md), [no leakage](rules/design/no-leakage.md); [Python — security](rules/python/security.md), [error handling](rules/python/error-handling.md); [Testing — test pyramid](rules/testing/test-pyramid.md), [integration boundaries](rules/testing/integration-boundaries.md).

## When to use

The user wants artifacts **evaluated against standards or requirements** (code review, architecture compliance, security pass) **without** edits in the same turn. For fixes, use **Planning** + **Coding** (or **Refactor**).

## Steps

1. Confirm scope (paths, concern: correctness, architecture, style, security) and criteria if provided.
2. Inspect code/config/docs; for this template, consider messaging/handler wiring, composition-root registration, app modules vs port usage, and dependency boundaries to **`domain-core`** / **`adapters-lib`** / **`event-contracts`** (replace with your real packages—[project context](rules/project/project-context.md)).
3. Deliver a summary and findings with severity, location, gap vs requirement, and recommendation.
4. Do not modify the repository under this protocol unless the user matched a different concrete protocol that allows edits.
