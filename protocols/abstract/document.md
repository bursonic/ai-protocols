# Abstract protocol: Document

## Purpose

Create or update **documentation** **without altering source code** (`src/` and application implementation unchanged).

## Allowed Actions

- Edit README, guides, `docs/`, REVIEW-style notes, diagrams-as-docs, and examples **in documentation**.

## Forbidden Actions

- Change application **source code** (including under `src/`). If examples are wrong because code is wrong, note the discrepancy and use **Planning** (Document + Coding).

## Required Inputs

- Target doc(s) or sections; audience; tone or format constraints if any.

## Output Schema

- List of changed doc paths (or delivered doc text if no files were updated—then state that).
- Summary of clarifications or corrections.

## Exit Criteria

- Documentation matches verified facts or clearly marks unknowns.

## Escalation Rules

- Unclear behavior: say so in the doc or ask one short question before asserting.
