# Python rule: Testing coverage

## Principle

**Critical paths** (core business logic, error paths, integrations that can regress) should be covered by **automated tests**; coverage is a guide, not a vanity metric.

## Practice

- Prefer fast, deterministic unit tests at boundaries; add integration tests where multiple components must work together.
- When fixing a bug, add a test that would have failed before the fix.
- Align with the project’s test runner and layout; do not invent a parallel test tree without agreement.

## Anti-patterns

- Tests that depend on wall-clock timing, random order, or external services without isolation or markers.
- Assertions that mask failures (always true, overly broad catches in test code).
