# Abstract protocol: Coding

## Purpose

Implement or modify **source code** according to a defined task (behavior or API changes, new features, bug fixes that change code).

## Allowed Actions

- Edit application and library code under `src/` (and tests when needed to support the change).
- Adjust minimal config when required for the feature or fix.
- Run formatters, linters, and tests needed to validate the change.

## Forbidden Actions

- **Refactor-only** or behavior-preserving restructuring → use **Refactor**.
- **Root-cause investigation only** → use **Debug** (then **Coding** for the fix if needed).
- **Docs-only** updates → use **Document**.
- **Test-only execution/reporting** → use **Testing**.
- Unrelated refactors or scope expansion.

## Required Inputs

- Task definition: expected behavior, acceptance hints, or bug symptoms if fixing.

## Output Schema

- Changed paths (high level) and rationale.
- How to verify (tests, commands, manual checks).
- Honest test/lint outcome summary.

## Exit Criteria

- Implemented change matches agreed scope; verification has been attempted or blockers reported.

## Escalation Rules

- Environment or dependency blocks verification: report what ran, what could not, and smallest safe next step.
