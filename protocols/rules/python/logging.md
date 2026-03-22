# Python rule: Logging

## Principle

Use **structured logging** (key–value context, stable fields) for operational insight; **avoid `print`** for production diagnostics.

## Practice

- Log at appropriate levels; include correlation or domain identifiers when the platform supports them.
- Parameterize messages safely; do not build log strings with unvalidated external input in ways that confuse parsers or observers.
- For libraries, prefer exposing a logger or accepting a logging interface over configuring global handlers unilaterally.

## Anti-patterns

- `print` for errors or state that operators need in logs.
- Logging secrets, full payloads of sensitive data, or unbounded large blobs at info level by default.
