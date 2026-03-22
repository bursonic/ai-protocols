# Python rule: Dependency management

## Principle

Keep dependencies **minimal**, **pinned or constrained** as the project requires, and **justified** (each dependency has a clear role).

## Practice

- Prefer stdlib and existing stack before adding new packages.
- Use the project’s lockfile or version policy; avoid floating unpinned versions in applications unless policy allows.
- Document or review significant new dependencies (license, maintenance, footprint).

## Anti-patterns

- Duplicate transitive dependencies pulled in for trivial one-liners without review.
- Unbounded version ranges in deployable apps when reproducibility matters.
