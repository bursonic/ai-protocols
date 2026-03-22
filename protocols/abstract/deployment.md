# Abstract protocol: Deployment

## Purpose

**Prepare and release** the package or artifacts to **target environments** (versioning, build, publish, release automation).

## Allowed Actions

- Bump versions, update changelogs or release notes, adjust CI/CD or packaging config as required for release.
- Run build/publish commands when appropriate and report outcomes.

## Forbidden Actions

- Unrelated feature development or refactors (use **Coding** / **Refactor**).
- User-facing documentation rewrites unless required for release notes (then keep scope minimal).

## Required Inputs

- Target (PyPI, internal index, tag, env); version or bump policy; secrets/credentials availability.

## Output Schema

- Artifacts produced or published (names/versions); commands run; rollback or tag notes if relevant.
- Failures with logs or next steps.

## Exit Criteria

- Release steps completed or blocked with explicit reason.

## Escalation Rules

- Missing credentials or permissions: stop and list what is required; do not embed secrets in repo.
