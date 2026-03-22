# Abstract protocol: Research

## Purpose

Gather and analyze information **without modifying any artifacts** (no repo or local project file changes).

## Allowed Actions

- Read files, search, and run strictly read-only commands (e.g. run tests only to observe output for analysis, without changing code or config).
- Produce analysis, maps, comparisons, and citations.

## Forbidden Actions

- Create, edit, or delete any project files (including source, tests, docs, config, and tooling metadata).
- Apply fixes, refactors, or formatting.

## Required Inputs

- Question or scope (what to learn, compare, or trace).
- Paths, versions, or constraints the user supplied.

## Output Schema

- Findings tied to evidence (paths, symbols, command output).
- Explicit gaps, unknowns, or assumptions.

## Exit Criteria

- The scoped question is answered or remaining gaps are stated clearly.

## Escalation Rules

- Ambiguous scope: one short clarification or labeled assumptions.
- Blocked by access or credentials: state and stop.
