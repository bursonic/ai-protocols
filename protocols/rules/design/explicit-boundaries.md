# Design rule: Explicit boundaries

## Principle

**Contracts between layers** must be **explicit**: stable shapes for data (DTOs, commands, events, read models) and clear operations (ports). Boundaries are where translation and validation belong.

## Practice

- Pass structured values across boundaries; avoid passing opaque framework objects inward.
- Version or document public contracts when multiple teams or services consume them.

## Anti-patterns

- Leaking internal persistence shapes as “the API” of the application layer.
- Implicit conventions (“everyone knows this dict has these keys”) at layer edges.
