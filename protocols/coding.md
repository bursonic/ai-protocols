# Protocol: Coding

Aligns with abstract: **Coding** (`protocols/abstract/coding.md`).

## Project context

See [`project.md`](project.md). **Project-specific rules:** [`rules/project/README.md`](rules/project/README.md) (boundaries, persistence, layout).

## Applicable rules

**Python:** [README](rules/python/README.md) — [code style](rules/python/code-style.md), [typing](rules/python/typing.md), [imports](rules/python/imports.md), [structure](rules/python/structure.md), [immutability](rules/python/immutability.md), [error handling](rules/python/error-handling.md), [logging](rules/python/logging.md) (e.g. structlog), [configuration](rules/python/configuration.md), [documentation](rules/python/documentation.md), [security](rules/python/security.md), [tooling](rules/python/tooling.md).

**Design:** [README](rules/design/README.md) — [dependency direction](rules/design/dependency-direction.md), [domain purity](rules/design/domain-purity.md), [interface abstraction](rules/design/interface-abstraction.md), [infrastructure isolation](rules/design/infrastructure-isolation.md), [explicit boundaries](rules/design/explicit-boundaries.md), [no leakage](rules/design/no-leakage.md), [error propagation](rules/design/error-propagation.md).

**Project:** [rules/project/README.md](rules/project/README.md).

**Testing** (when adding/changing tests): [README](rules/testing/README.md) — [test pyramid](rules/testing/test-pyramid.md), [isolation first](rules/testing/isolation-first.md), [domain focus](rules/testing/domain-focus.md), [behavior over implementation](rules/testing/behavior-over-implementation.md), [determinism](rules/testing/determinism.md), [independent tests](rules/testing/independent-tests.md), [explicit fixtures](rules/testing/explicit-fixtures.md), [edge cases](rules/testing/edge-cases.md).

## When to use

The user wants **implementation**: features, bug **fixes** (code changes), or **adding/updating tests** to support behavior. Prefer a **narrower** concrete protocol when it applies:

- **refactor.md** — behavior-preserving structure-only changes.
- **debug.md** — isolate root cause **without** landing a fix yet.
- **documentation.md** — documentation only, no application source changes.
- **testing.md** — run tests and report only, no edits.
- **cursor-rules.md** — `.cursor/rules/` or workflow markdown under `protocols/`.
- **version-control.md** — stage, commit, or push with [commit conventions](rules/version-control/README.md) (not a substitute for code changes; pair with this protocol or others as needed).

## Steps

1. Read surrounding code first; match naming, layout, and patterns in the paths your [project context](rules/project/project-context.md) defines (template: `src/example_service/`, `src/main.py`).
2. Keep the diff minimal; avoid unrelated refactors.
3. Run the **test command** your repo documents (see [project context](rules/project/project-context.md); often `pytest`) when behavior or tests change; report results honestly.
4. Summarize changed files, rationale, and how to verify.
