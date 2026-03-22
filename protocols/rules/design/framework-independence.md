# Design rule: Framework independence

## Principle

**Frameworks are tools** at the **delivery and infrastructure** edges, not the **foundation** of the domain model. The core design should survive swapping the web stack, ORM, or job runner if needed.

## Practice

- Keep framework entrypoints thin: parse, validate, call use cases, map responses.
- Avoid framework-specific base classes or decorators in domain code.

## Anti-patterns

- Business rules expressed only as framework hooks or configuration with no testable domain core.
- Domain entities inheriting from persistence or web framework base classes.
