# Protocol: Planning (meta)

Aligns with abstract: **Plan** (`protocols/abstract/plan.md`).

## Project context

See [`project.md`](project.md). **Project-specific rules:** [`rules/project/README.md`](rules/project/README.md).

## Applicable rules

Order phases using [Testing — test pyramid](rules/testing/test-pyramid.md) (unit before integration/E2E) and [Design — scalability](rules/design/scalability.md) / [layered separation](rules/design/layered-separation.md). [Testing README](rules/testing/README.md), [Design README](rules/design/README.md).

## When to use

The task clearly needs **more than one** concrete protocol (e.g. research then coding then testing), or step order and dependencies must be decided before any execution.

## Steps

1. **Task** — One sentence; confirm scope with the user if ambiguous.
2. **Decompose** — List sub-goals; for each, name the **concrete** protocol file under `protocols/` (not `abstract/`).
3. **Order** — Sequence steps; note dependencies and which steps can run in parallel.
4. **Hand off** — Execute or recommend executing one protocol at a time; declare protocol per phase.
5. **Verify** — After each phase, check exit criteria for that protocol before starting the next.

## Notes

- This protocol orchestrates; concrete steps still satisfy their abstract contracts in `protocols/abstract/`.
- Full taxonomy: `docs/agent_protocol_spec.md` and `protocols/README.md`. A final **Version control** phase (`version-control.md`) is common after Coding/Document when the user wants commits.
