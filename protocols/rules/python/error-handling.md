# Python rule: Error handling

## Principle

**Fail explicitly**: use the type system and **exceptions** to signal errors; **avoid silent failures** (swallowed exceptions, ignored return values, vague catches).

## Practice

- Raise **specific exception types** (built-in or project-defined) with messages that aid debugging.
- Let exceptions propagate unless there is a defined recovery or translation boundary; then catch **narrowly** and re-raise or wrap with context.
- Use `else` / `finally` sparingly but deliberately when they clarify control flow.

## Anti-patterns

- Bare `except:` or `except Exception:` without re-raise or structured handling.
- Returning `None` for failure without documenting it, when an exception or `Result`-like type would be clearer.
