# Design rule: Domain purity

## Principle

**Business logic** stays **independent** of delivery mechanisms, persistence technology, vendor SDKs, and other **external systems**. The domain expresses rules and invariants in its own terms.

## Practice

- Model entities and domain services without reference to HTTP status codes, ORM session objects, or message broker client types.
- Push technical concerns to the edges via ports and adapters.

## Anti-patterns

- Domain methods that require a specific database connection type or web request object.
- Business rules duplicated in controllers or repositories with no single authoritative place.
