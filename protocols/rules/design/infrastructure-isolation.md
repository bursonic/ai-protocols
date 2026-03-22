# Design rule: Infrastructure isolation

## Principle

**External systems** (databases, queues, third-party APIs, filesystems) live behind **adapters** that implement domain- or application-defined ports. Infrastructure is **replaceable** without rewriting core logic.

## Practice

- Map between wire formats / rows / messages and domain models at the adapter boundary.
- Keep retry, pooling, and vendor-specific quirks inside infrastructure, not in use cases.

## Anti-patterns

- SQL or REST paths embedded in domain rules.
- Hard dependency on one cloud provider’s SDK type throughout the codebase.
