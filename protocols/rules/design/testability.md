# Design rule: Testability first

## Principle

Design components so they can be **tested in isolation**: deterministic, with dependencies **injected** or passed explicitly, and **without** real networks or databases unless the test is explicitly an integration test.

## Practice

- Prefer pure domain logic where possible; use ports for time, randomness, and I/O.
- Keep use cases testable with in-memory fakes implementing the same ports as production.

## Anti-patterns

- Static calls to external services from deep inside domain code.
- Tests that require a full environment for every unit assertion.
