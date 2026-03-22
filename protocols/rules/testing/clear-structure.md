# Testing rule: Clear structure

## Principle

Structure each test consistently so readers see **setup**, **action**, and **verification** at a glance. Common patterns are **Arrange–Act–Assert (AAA)** or **Given–When–Then**; pick one style and stick to it across the suite where practical.

## Practice

- One logical behavior per test; multiple unrelated assertions may be acceptable when they verify one outcome.
- Use blank lines or comments sparingly to separate phases when they help clarity.

## Anti-patterns

- Tests that read as a single dense block with no clear stimulus or expected result.
- Mixing unrelated scenarios in one test name and body.
