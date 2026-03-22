# Design rule: Error propagation

## Principle

**Errors** are handled **consistently across layers**: domain and application raise **meaningful** failures; adapters translate to transport or infrastructure specifics. **No silent swallowing** and no unrelated side effects in error paths.

## Practice

- Use a small set of domain or application error types where helpful; map them to HTTP codes, logs, or retries at the edge.
- Preserve cause chains when wrapping exceptions for observability.

## Anti-patterns

- Catching broad errors in the domain and returning `None` without logging or context.
- Different layers each applying incompatible retry or idempotency rules without a defined policy.
