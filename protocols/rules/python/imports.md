# Python rule: Imports

## Principle

Imports should be **explicit**, **ordered**, and **free of unused** symbols.

## Practice

- Use a single import style consistent with the codebase (absolute vs relative) as already established in that tree.
- Group imports in the order prescribed by PEP 8 (or by the project’s isort/Ruff config if present).
- Prefer named imports over `import *` except in rare, documented re-export modules.

## Anti-patterns

- Unused imports left in place.
- Circular dependency workarounds without a minimal comment or structural fix when feasible.
