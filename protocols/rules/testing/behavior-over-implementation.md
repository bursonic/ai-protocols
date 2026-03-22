# Testing rule: Behavior over implementation

## Principle

Assert **observable behavior** and **outcomes**—not private internals, private methods, or implementation details that may change during refactors.

## Practice

- Test through public APIs of modules, use cases, or domain entities.
- When testing adapters, assert correct mapping and calls to ports, not arbitrary internal steps.

## Anti-patterns

- Assertions that break when renaming private methods or restructuring data structures without behavior change.
- Over-mocking to verify call order of internal helpers when the contract is the result.
