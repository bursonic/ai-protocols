# Testing rule: Independent tests

## Principle

Each test must **run independently**: any order, any subset. It must **not depend** on another test having run first or on **shared mutable state** left behind by previous tests.

## Practice

- Create fresh fixtures per test or use explicit transactional rollback where the framework supports it.
- Avoid static singletons or global registries mutated by tests without reset.

## Anti-patterns

- Suite passes only when run in alphabetical order.
- Tests that “fix up” state for the next test.
