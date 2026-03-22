# Testing rule: CI enforcement

## Principle

**All automated tests** that the team treats as **required** should run **automatically on every change** (e.g. on merge requests or mainline pushes), with the same commands developers can run locally. **No** “manual only” gate for critical regressions.

## Practice

- Align CI commands with local scripts or documented entrypoints.
- Fail the pipeline on test failures; treat flaky tests as defects to fix or quarantine with policy.

## Anti-patterns

- Skipping tests in CI to greenwash failing branches.
- Divergent CI and local commands so “works in CI” fails locally or vice versa.
