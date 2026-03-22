# Design rule: Scalability by design

## Principle

**Structure** the system so parts can **evolve independently**: new use cases, new adapters, and new interfaces without rewriting the domain. Physical scaling (processes, instances) is easier when logical boundaries are already clean.

## Practice

- Keep modules cohesive and loosely coupled across layer boundaries.
- Avoid shared mutable singletons that force all instances to share one bottlenecked state.

## Anti-patterns

- Monoliths that are only “modular” in folder names with fully entangled imports.
- Domain logic that assumes a single machine or thread without documenting that constraint.
