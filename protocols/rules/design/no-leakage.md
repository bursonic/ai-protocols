# Design rule: No leakage

## Principle

**Infrastructure and framework details** must not **leak into domain logic**: no ORM entities, HTTP context, thread locals, or vendor types in the core. The core stays expressible without those concepts.

## Practice

- Translate at the boundary; domain works with domain types only.
- If a framework annotation or base class is required, confine it to the outer adapter layer.

## Anti-patterns

- Domain methods that accept or return framework-specific request/response types.
- Global state set by middleware that domain code reads implicitly.
