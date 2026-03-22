# Design rule: Layered separation

## Principle

Organize the system into **clear layers** with distinct responsibilities. A common reference model separates **domain** (business rules), **application** (orchestration and use cases), **interface** (delivery: HTTP, CLI, messaging, UI), and **infrastructure** (persistence, external APIs, OS). The exact number of layers may vary; the point is **separation of concerns**, not a rigid template.

## Practice

- Assign each module a primary layer; avoid mixing orchestration and low-level I/O in the same unit without an explicit boundary.
- Keep inner layers unaware of outer layers; outer layers coordinate and delegate inward.

## Anti-patterns

- A single package that simultaneously encodes business rules, HTTP details, and SQL.
- Renaming folders “domain” without actually moving business rules inward.
