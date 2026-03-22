# Protocol: Integration

Aligns with abstract: **Integration** (`protocols/abstract/integration.md`).

## Project context

See [`project.md`](project.md). **Project-specific rules:** [`rules/project/README.md`](rules/project/README.md) ([integration expectations](rules/project/project-context.md#integration-expectations-this-repo), [persistence](rules/project/persistence-environments.md)).

## Applicable rules

[Design — infrastructure isolation](rules/design/infrastructure-isolation.md), [interface abstraction](rules/design/interface-abstraction.md), [explicit boundaries](rules/design/explicit-boundaries.md); [Testing — integration boundaries](rules/testing/integration-boundaries.md), [contract testing](rules/testing/contract-testing.md), [isolation first](rules/testing/isolation-first.md) vs real I/O where required. Indexes: [Design](rules/design/README.md), [Testing](rules/testing/README.md).

## When to use

The user wants **components wired together** and **verified end-to-end** within this repo (e.g. factories + adapters + storage + messaging), including integration-oriented config or tests.

## Steps

1. Identify components and contracts (env vars, DSNs, URLs, factory choices).
2. Implement or adjust **wiring** (composition, defaults, glue code); keep feature logic in **Coding** if it dominates the diff.
3. Run targeted tests or manual checks that exercise the combined path; document required env for local runs.
4. Summarize integration surface and any operational caveats.
