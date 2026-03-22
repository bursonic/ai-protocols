# Python rule: Performance awareness

## Principle

**Avoid premature optimization**; do prevent **obvious inefficiencies** (accidental quadratic loops, unbounded memory growth, blocking I/O on async paths) when they are clear from context.

## Practice

- Measure or profile when performance is a requirement, not assumed.
- Choose appropriate data structures and algorithms for hot paths once identified.
- Respect async/concurrency models: do not block the event loop without offload.

## Anti-patterns

- Micro-optimizing cold paths while ignoring I/O or algorithmic cost.
- Caching without bounds or invalidation strategy where data can grow without limit.
