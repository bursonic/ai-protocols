# Testing rule: Explicit fixtures

## Principle

**Test data** and **setup** should be **clear and minimal** for the scenario under test. **Hidden** global setup in distant files makes failures hard to understand.

## Practice

- Prefer local builders or small fixtures co-located with the test or in well-named shared modules.
- Document why shared fixtures exist; keep them as small as possible.

## Anti-patterns

- Magic constants whose meaning is only in a base class three levels up.
- Copy-pasted large data blobs when a minimal example would suffice.
