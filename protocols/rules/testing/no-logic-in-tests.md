# Testing rule: No logic in tests

## Principle

**Tests should be simple**: minimal branching, loops, and abstraction. **Complex logic** in tests hides bugs and duplicates production mistakes. **Production code** should own the behavior; tests should **invoke** and **assert**.

## Practice

- Extract repeated setup into helpers; keep control flow in tests obvious.
- If test code needs heavy logic, reconsider whether the production API is testable.

## Anti-patterns

- Copy-pasted algorithms from production into tests to compute expected values.
- Nested conditionals that make it unclear which branch failed.
