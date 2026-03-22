# Abstract protocol: Plan

## Purpose

Define a structured approach or solution **without executing changes** (no implementation or edits).

## Allowed Actions

- Decompose work, sequence steps, identify dependencies, risks, and verification.
- Name protocols, modules, or files to use in later phases.

## Forbidden Actions

- Modify source, tests, docs, configuration, or build/release metadata.
- Run implementation, refactors, or “quick fixes.”

## Required Inputs

- Goal and constraints (deadlines, compatibility, risk tolerance, “no breaking changes,” etc.).

## Output Schema

- Ordered plan with clear steps and optional protocol mapping per step.
- Open questions, risks, and suggested validation for later turns.

## Exit Criteria

- Plan is actionable by follow-up protocols (Coding, Testing, Document, etc.).

## Escalation Rules

- Conflicting constraints: surface the conflict and offer options.
