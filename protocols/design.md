# Protocol: Design

Aligns with abstract: **Design** (`protocols/abstract/design.md`).

## Project context

See [`project.md`](project.md). **Project-specific rules:** [`rules/project/README.md`](rules/project/README.md). Design artifacts may live under `docs/`; do not edit application `src/` under this protocol ([repository scope](rules/project/repository-scope.md)).

## Applicable rules

[Design README](rules/design/README.md) — especially [layered separation](rules/design/layered-separation.md), [dependency direction](rules/design/dependency-direction.md), [domain purity](rules/design/domain-purity.md), [use case isolation](rules/design/use-case-isolation.md), [interface abstraction](rules/design/interface-abstraction.md), [infrastructure isolation](rules/design/infrastructure-isolation.md), [explicit boundaries](rules/design/explicit-boundaries.md), [framework independence](rules/design/framework-independence.md). **Project:** [rules/project/README.md](rules/project/README.md) (service vs **`domain-core`**, **`adapters-lib`**, **`event-contracts`** — illustrative names). For written specs: [Python — documentation](rules/python/documentation.md) (docstrings/Docs style).

## When to use

The user wants **architecture, interfaces, or data structures** specified **without** implementing them in application `src/`. Optional: capture the design under `docs/` (e.g. ADR, design note) when asked.

## Steps

1. Restate goals and constraints; list stakeholders or non-goals if relevant.
2. Propose boundaries, interfaces, data shapes, and flows; note tradeoffs and alternatives.
3. Do **not** edit application `src/` or change runtime behavior; if persisting, use `docs/` only and keep scope design-specific.
4. Call out open questions and what **Coding** / **Integration** would implement next; scope for this repo is defined in [project rules](rules/project/README.md).
