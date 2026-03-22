# Testing rule: Contract testing

## Principle

**Interactions between layers** (or services) should be validated against **defined interfaces**: ports, schemas, or message contracts. Consumers and providers can be tested **without** each other’s full implementation when the contract is explicit.

## Practice

- Use contract tests or shared examples so adapters honor the same port semantics as the domain expects.
- Version or snapshot contracts when they evolve.

## Anti-patterns

- Only integration tests with no shared contract artifact, so drift is discovered late.
- Duplicating incompatible assumptions in two mocks that both “pass” locally.
