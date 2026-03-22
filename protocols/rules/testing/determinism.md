# Testing rule: Determinism

## Principle

Tests must be **repeatable**: same code and same test inputs yield the **same pass/fail** outcome. **No reliance** on wall-clock time, randomness, locale, filesystem order, or **external mutable state** unless the test explicitly controls that environment.

## Practice

- Inject or fake time, randomness, and IDs; use fixed seeds only when randomness is truly required.
- Isolate environment (locale, timezone) in tests that depend on formatting or dates.

## Anti-patterns

- Flaky tests that pass or fail based on load or timing.
- Tests that assume database row order without `ORDER BY` or stable sorting.
