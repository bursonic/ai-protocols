# Testing rule: Integration boundaries

## Principle

**Infrastructure adapters** (databases, queues, HTTP clients) should be **tested separately** from **domain logic**: unit tests for domain with fakes; **focused integration tests** for real I/O at the adapter boundary.

## Practice

- Domain tests never require a running server or network.
- Adapter tests use real or containerized dependencies only where the project mandates, with clear scope.

## Anti-patterns

- Domain tests that require a full environment because ports were not introduced.
- Mocking the database so heavily that the adapter never proves SQL or mapping correctness.
