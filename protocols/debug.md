# Protocol: Debug

Aligns with abstract: **Debug** (`protocols/abstract/debug.md`).

## Project context

See [`project.md`](project.md). **Project-specific rules:** [`rules/project/README.md`](rules/project/README.md). Reproduce with the **test command** from [project context](rules/project/project-context.md) when applicable.

## Applicable rules

[Python — error handling](rules/python/error-handling.md), [logging](rules/python/logging.md); [Testing — failure clarity](rules/testing/failure-clarity.md), [determinism](rules/testing/determinism.md). [Testing README](rules/testing/README.md), [Python README](rules/python/README.md).

## When to use

The user wants the **root cause** of incorrect behavior **found and explained**, without shipping a fix in this turn. If they want fix + verify, use **Planning** (Debug → Coding) or **Coding** after debugging.

## Steps

1. Capture symptoms, expected vs actual, and environment; reproduce (commands, failing tests).
2. Trace and narrow using logs, stack traces, and code paths; state hypotheses and evidence.
3. Do **not** change application source to fix the bug here; optional minimal **read-only** reruns.
4. Deliver: reproduction steps, root cause (or ranked hypotheses), and suggested fix direction for a follow-up **Coding** turn.
