# Design rules (abstract)

Architecture and layering standards for structuring software. These rules are **agnostic**: they do not assume a specific language, framework, or repository layout. Names like *domain*, *application*, *interface*, and *infrastructure* describe **roles**, not mandatory folder names. Apply them **without contradicting** project-specific architecture decisions when those exist.

| File | Topic |
|------|--------|
| [layered-separation.md](layered-separation.md) | Layers (domain, application, interface, infrastructure) |
| [dependency-direction.md](dependency-direction.md) | Inward dependencies |
| [domain-purity.md](domain-purity.md) | Domain independence |
| [use-case-isolation.md](use-case-isolation.md) | Use cases / application units |
| [interface-abstraction.md](interface-abstraction.md) | Ports and abstractions |
| [infrastructure-isolation.md](infrastructure-isolation.md) | Adapters and externals |
| [single-responsibility.md](single-responsibility.md) | Component focus |
| [explicit-boundaries.md](explicit-boundaries.md) | Contracts between layers |
| [no-leakage.md](no-leakage.md) | Preventing cross-layer leakage |
| [testability.md](testability.md) | Testable design |
| [stateless-use-cases.md](stateless-use-cases.md) | Stateless application logic |
| [data-flow-clarity.md](data-flow-clarity.md) | Data across layers |
| [error-propagation.md](error-propagation.md) | Errors across layers |
| [scalability.md](scalability.md) | Evolvable structure |
| [framework-independence.md](framework-independence.md) | Frameworks vs domain |
