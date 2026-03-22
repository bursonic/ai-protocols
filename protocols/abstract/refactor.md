# Abstract protocol: Refactor

## Purpose

Improve **internal** code structure **without changing external behavior** (same observable semantics for callers and users).

## Allowed Actions

- Rename, extract, inline, move, or simplify code; reduce duplication; clarify structure.
- Update tests only to match structural changes (same behavior under test).

## Forbidden Actions

- Change public API contracts, user-visible behavior, or fix functional bugs (that is **Coding** or **Debug** + **Coding**).
- Opportunistic feature work or unrelated cleanup outside the refactor scope.

## Required Inputs

- Scope (modules/files) and success criteria (e.g. “no behavior change,” metrics like complexity).

## Output Schema

- What was restructured and why.
- Verification: tests run and result; note any intentional no-op refactors.

## Exit Criteria

- Behavior preserved per tests or equivalent checks; diff stays within refactor scope.

## Escalation Rules

- If behavior change is unavoidable: stop refactor, switch to **Planning** with **Coding** or narrow the refactor.
