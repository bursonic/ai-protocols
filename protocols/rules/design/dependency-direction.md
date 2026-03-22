# Design rule: Dependency direction

## Principle

**Dependencies point inward** toward the **domain core**. Outer layers depend on inner abstractions; the domain does not depend on frameworks, databases, or transport details.

## Practice

- Express needs of the domain as interfaces or ports defined in or owned by inner layers; outer layers provide implementations (adapters).
- Invert control: infrastructure implements contracts that the application or domain declares.

## Anti-patterns

- Domain types importing delivery or persistence frameworks.
- Circular dependencies between layers “fixed” by shared globals or implicit singletons.
