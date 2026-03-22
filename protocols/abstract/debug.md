# Abstract protocol: Debug

## Purpose

Identify and isolate the **root cause** of incorrect behavior **without applying a production fix** in this phase (fixing belongs to **Coding** unless combined via **Planning**).

## Allowed Actions

- Reproduce the issue (commands, minimal steps, failing tests).
- Trace execution paths, read logs, compare expected vs actual.
- Hypothesize causes and narrow with evidence; suggest verification experiments (read-only or reruns).

## Forbidden Actions

- Land a fix in `src/` or change product behavior (use **Coding** after root cause is known).
- Change tests to hide failures (except temporary local probes—prefer not to commit; if persistence is needed, use **Planning**).

## Required Inputs

- Symptoms, environment, how to reproduce (or permission to discover reproduction).
- Expected vs actual behavior.

## Output Schema

- Root cause statement (or ranked hypotheses with evidence).
- Reproduction recipe; files/symbols implicated; suggested fix **outline** (optional, not implemented here).

## Exit Criteria

- Cause is isolated or the smallest unknown is identified with next investigative step.

## Escalation Rules

- Cannot reproduce: list what was tried and what information is missing.
- Fix requested in same turn: use **Planning** to chain **Debug** → **Coding**.
