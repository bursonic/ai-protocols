# Design rule: Data flow clarity

## Principle

**Transformations between layers** should be **explicit and controlled**: map inbound data to domain input, domain results to outbound DTOs, and avoid silent mutation of shared objects across boundaries.

## Practice

- Use dedicated mapping at boundaries where shape or semantics differ between layers.
- Prefer immutable or copy-on-cross when passing data across trust boundaries.

## Anti-patterns

- Mutating the same object as it “flows” through layers with ad hoc partial updates.
- Implicit in-place updates that make it unclear which layer owns the data’s validity.
