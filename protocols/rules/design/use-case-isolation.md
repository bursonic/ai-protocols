# Design rule: Use case isolation

## Principle

Each **business operation** the system performs should live in a **dedicated application-level unit** (use case, application service, command/handler—terminology varies). One operation, one cohesive place to read, reason about, and test.

## Practice

- Name use cases after intent (“PlaceOrder”, “RegisterUser”), not after a screen or endpoint only.
- Keep each unit focused: coordinate domain objects and ports; avoid unrelated workflows in the same class.

## Anti-patterns

- Giant service classes with dozens of unrelated methods.
- Copy-pasted orchestration across controllers with small variations.
