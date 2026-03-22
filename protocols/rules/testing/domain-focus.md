# Testing rule: Domain focus

## Principle

**Core business logic** should be **thoroughly covered** by **fast, deterministic unit tests** that do not require infrastructure. Domain rules are the highest-value, cheapest-to-run checks.

## Practice

- Encode invariants and business rules as tests that run entirely in memory.
- Refactor domain tests when rules change; they are the safety net for correctness.

## Anti-patterns

- Domain coverage only indirectly through integration tests, making failures hard to diagnose.
- Skipping domain tests because “integration tests cover it” without explicit equivalence.
