# Abstract protocol: Integration

## Purpose

**Combine components** and **ensure they work together correctly** (wiring, adapters, config, cross-module flows).

## Allowed Actions

- Change code and configuration at **integration boundaries** (factories, DI, client wiring, env templates, integration tests).
- Run multi-component checks (e.g. integration or e2e tests) when in scope.

## Forbidden Actions

- Large **greenfield** feature implementation unrelated to wiring (prefer **Design** + **Coding**).
- **Docs-only** passes (use **Document**).

## Required Inputs

- Which components or systems connect; contract (protocols, env vars, URLs); success criteria.

## Output Schema

- What was wired or fixed; config/env changes; verification performed.
- Known limitations or follow-up tasks.

## Exit Criteria

- Stated integration scenario passes agreed checks or blockers are documented.

## Escalation Rules

- External service unavailable: document mocks/fakes used or stop with requirements for a real environment.
