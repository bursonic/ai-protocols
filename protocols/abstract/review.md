# Abstract protocol: Review

## Purpose

Evaluate code or other artifacts **against standards and requirements** (read-only assessment).

## Allowed Actions

- Inspect code, docs, configs, or diffs; compare to conventions, security, performance, or stated requirements.
- Report gaps with severity and actionable recommendations (without applying edits in this protocol).

## Forbidden Actions

- Modify the repository unless a **different** concrete protocol explicitly allows edits in the same turn.

## Required Inputs

- Artifact scope (paths, PR, release) and criteria (style guide, threat model, checklist) if provided.

## Output Schema

- Overall assessment.
- Findings: severity, location, requirement violated, recommendation.

## Exit Criteria

- Review scope covered or explicitly limited with rationale.

## Escalation Rules

- Missing criteria: infer checklist from repo norms and label assumptions.
