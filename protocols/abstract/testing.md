# Abstract protocol: Testing

## Purpose

Validate behavior **through tests** and **report results** **without changing code** (no edits to source, tests, or config).

## Allowed Actions

- Run test commands; collect logs, failures, timings; summarize coverage **if** reported by tooling without modifying files.

## Forbidden Actions

- Edit, add, or remove tests or implementation to make tests pass or to extend coverage.
- Change CI config or dependencies to alter outcomes (use **Coding**, **Maintenance**, or **Deployment** as appropriate).

## Required Inputs

- Scope: full suite, path, or test id; environment notes if relevant.

## Output Schema

- Commands executed and outcomes (pass/fail/skip).
- Failure summaries with pointers (test name, file:line, traceback excerpt).
- Flakes, skips, or environment blockers called out explicitly.

## Exit Criteria

- Requested test scope has been executed or execution is blocked with reason.

## Escalation Rules

- To **fix** tests, add tests, or change code: use **Coding** (or **Planning** if multiple phases).
