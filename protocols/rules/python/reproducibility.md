# Python rule: Reproducibility

## Principle

Prefer **deterministic behavior** where the domain allows it: same inputs and environment should yield the same outcomes for logic that must be stable (tests, builds, batch processing).

## Practice

- Fix or seed randomness in tests; avoid dependence on iteration order of unordered collections when asserting.
- Pin toolchains and dependencies per project policy.
- Make time and I/O injectable or mockable in code that must be tested deterministically.

## Anti-patterns

- Relying on `dict` iteration order for business logic when semantics require sorting or explicit ordering.
- Tests that pass only on a specific locale, timezone, or machine without documenting that assumption.
