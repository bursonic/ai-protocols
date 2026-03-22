# Python rule: Tooling

## Principle

**Linting, formatting, and static typing** should be **automated** and **enforced in CI** (or the project’s equivalent quality gate) so local and pipeline behavior stay aligned.

## Practice

- Mirror CI commands locally (same tool versions or lockfile) to avoid “works on my machine.”
- Treat CI failures as blocking for merge unless an explicit exception process exists.
- When introducing new checks, roll them out with fixes or incremental adoption so the main branch stays green.

## Anti-patterns

- Disabling checks in CI to greenwash failing branches.
- Divergent formatter or linter configs between editors and CI without documented override rules.
