# Testing rule: Fast feedback

## Principle

The default test suite should be **fast enough** to run **often** during development and on **every change** in CI. Slow tests are grouped, parallelized, or marked so they don’t block the tight loop.

## Practice

- Keep the bulk of tests unit-level and in-memory.
- Move heavy tests behind labels or stages if the project supports it; do not abandon them.

## Anti-patterns

- Developers skipping tests locally because “they take too long.”
- No distinction between fast PR checks and full nightly runs when both are needed.
