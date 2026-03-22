# Abstract protocol: Maintenance

## Purpose

Apply **small fixes, updates, or adjustments** to keep the system **healthy** (dependencies, hygiene, minor config), without a larger feature effort.

## Allowed Actions

- Dependency patches/minor updates compatible with policy; fix warnings that are clearly safe; tidy broken links in docs if trivial; small Makefile/CI hygiene when scoped.

## Forbidden Actions

- New features or behavior changes (use **Coding**).
- **Refactor-only** wide restructures (use **Refactor** with explicit scope).
- **Release** orchestration (use **Deployment**).

## Required Inputs

- What “healthy” means for this pass (e.g. security advisory, failing CI lint, stale lockfile).

## Output Schema

- Changes made (paths and nature); commands run; remaining debt called out.

## Exit Criteria

- Scoped maintenance complete or deferred with reason.

## Escalation Rules

- If an update implies breaking changes: escalate to **Planning** with **Coding** / **Testing**.
