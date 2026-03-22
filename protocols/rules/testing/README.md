# Testing rules (abstract)

Standards for automated tests, aligned with **layered / clean architecture** thinking. These rules are **agnostic**: they do not assume a specific runner, framework, or CI host. Apply them **without contradicting** project-specific test conventions when those exist.

| File | Topic |
|------|--------|
| [test-pyramid.md](test-pyramid.md) | Unit vs integration vs end-to-end balance |
| [isolation-first.md](isolation-first.md) | Mocks, fakes, isolation |
| [domain-focus.md](domain-focus.md) | Core logic coverage |
| [behavior-over-implementation.md](behavior-over-implementation.md) | Observable behavior |
| [determinism.md](determinism.md) | Repeatable tests |
| [clear-structure.md](clear-structure.md) | Arrange–Act–Assert / Given–When–Then |
| [independent-tests.md](independent-tests.md) | Order independence |
| [fast-feedback.md](fast-feedback.md) | Speed and CI |
| [explicit-fixtures.md](explicit-fixtures.md) | Test data and setup |
| [contract-testing.md](contract-testing.md) | Interfaces between layers |
| [integration-boundaries.md](integration-boundaries.md) | Adapters vs domain |
| [failure-clarity.md](failure-clarity.md) | Actionable failures |
| [edge-cases.md](edge-cases.md) | Boundaries and errors |
| [no-logic-in-tests.md](no-logic-in-tests.md) | Simple tests |
| [ci-enforcement.md](ci-enforcement.md) | Automated runs on change |
