# Testing rule: Isolation first

## Principle

**Test components in isolation** by default. **External dependencies** (network, database, clock, randomness, third-party APIs) should be **replaced** with **mocks, fakes, or in-memory implementations** of the same port contracts.

## Practice

- Depend on interfaces (ports); substitute test doubles in unit tests.
- Keep isolation meaningful: fake behavior should match the contract, not arbitrary stubs.

## Anti-patterns

- Unit tests that hit real remote services or shared databases.
- Mocks that don’t enforce the same invariants as the real adapter.
