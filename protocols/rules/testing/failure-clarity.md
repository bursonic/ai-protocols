# Testing rule: Failure clarity

## Principle

When a test fails, the message should be **clear and actionable**: what was expected, what was observed, and **where** to look. Assertions and matchers should support that.

## Practice

- Prefer assertion libraries that print diffs for collections and strings.
- Avoid bare `assert` without context in languages where messages are unhelpful.

## Anti-patterns

- “Assertion failed” with no expected/actual comparison.
- Tests that catch exceptions and swallow the reason.
