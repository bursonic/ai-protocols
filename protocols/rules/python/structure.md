# Python rule: Structure

## Principle

Organize code into **modules and packages** with **single, clear responsibility** per unit.

## Practice

- Keep related types and functions together; split when a module serves multiple unrelated concerns.
- Place boundaries (I/O, external APIs, persistence) at the edges; keep domain-oriented logic independent of transport details where possible.
- Follow the existing package layout when extending a project; add new top-level areas only when the domain truly differs.

## Anti-patterns

- Large “kitchen sink” modules mixing unrelated features.
- Deep cycles between packages without an explicit layering rule.
