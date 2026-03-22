# Testing rule: Coverage of edge cases

## Principle

Include **boundary conditions** (empty, max, min, off-by-one) and **error scenarios** (invalid input, failure of ports, timeouts) alongside happy paths. Coverage metrics alone do not guarantee this.

## Practice

- Table-driven or parameterized tests for multiple cases of the same rule.
- Explicit tests for error types and messages that are part of the public contract.

## Anti-patterns

- Only testing the “golden path.”
- Ignoring error paths because they are “hard to trigger.”
