# Protocol: Cursor rules and agent protocols

Aligns with abstract: **Coding** (`protocols/abstract/coding.md`) for file edits; **Document** when the change is prose-only in `protocols/`.

## Project context

See [`project.md`](project.md). **Project-specific rules:** [`rules/project/README.md`](rules/project/README.md). Edits target `.cursor/rules/*.mdc` and `protocols/**/*.md` workflows.

## Applicable rules

[Python — code style](rules/python/code-style.md), [documentation](rules/python/documentation.md) for clarity; keep consistency with [`protocol-first-workflow.mdc`](../.cursor/rules/protocol-first-workflow.mdc). [protocols/README.md](README.md) for layout. [Python README](rules/python/README.md). **Project rules:** [rules/project/README.md](rules/project/README.md).

## When to use

The user wants to create, update, or remove Cursor rules (`.cursor/rules/*.mdc`) or workflow files under `protocols/`.

## Steps

1. Follow skill or user spec for frontmatter (`description`, `alwaysApply`, `globs` as needed); keep rules concise.
2. Put rules in `.cursor/rules/` as `.mdc`; use `protocols/` for task workflow markdown as in `protocols/README.md`.
3. Do not duplicate conflicting global rules; one concern per rule file when possible.
