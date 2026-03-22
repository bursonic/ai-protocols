# Testing rule: Test pyramid

## Principle

**Most tests should be small and fast** (unit-level). **Fewer** tests should span multiple components (**integration**). **Minimal** tests should exercise full system paths (**end-to-end**). The pyramid keeps feedback fast and failures localized.

## Practice

- Cover domain and application rules with cheap unit tests.
- Add integration tests at ports and adapter boundaries where real wiring matters.
- Reserve E2E for critical flows and regression protection, not for every feature.

## Anti-patterns

- Majority of coverage only through slow UI or full-stack tests.
- Duplicating the same behavior checks at every layer without a reason.
