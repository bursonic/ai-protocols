# Python rule: Immutability

## Principle

**Prefer immutable or read-only data** where it clarifies intent, and **avoid hidden side effects** (unexpected mutation of shared state or caller-owned objects).

## Practice

- Treat function parameters as read-only unless the API documents mutation.
- Use immutable-friendly patterns (`frozen` dataclasses, tuples, mappings that are not mutated after publish) for value objects when appropriate.
- Make configuration and I/O side effects visible at entry points (constructors, explicit `setup` functions), not buried in helpers that look pure.

## Anti-patterns

- Mutating module-level mutable globals as implicit communication between unrelated code paths.
- Changing caller-passed collections in place without documenting the contract.
