# Design rule: Stateless use cases

## Principle

**Application services and use cases** should be **stateless** between invocations: behavior follows from **inputs** and **injected collaborators**, not from hidden mutable fields on the service instance.

## Practice

- Pass context and identity as arguments or through scoped request objects, not accumulated instance state.
- Keep outcomes **deterministic** given the same inputs and port behavior.

## Anti-patterns

- Multi-step workflows that rely on mutable fields on a singleton service between requests.
- Hidden caching on use case instances that makes behavior order-dependent without documentation.
