# Python rule: Documentation

## Principle

**Public interfaces** (modules, classes, and functions meant for external or cross-package use) should have **docstrings** that describe purpose, parameters, returns, and notable exceptions or side effects.

## Practice

- Follow a single style already in the project (Google, NumPy, Sphinx reST) when one is established.
- Document invariants and threading or async behavior when non-obvious.
- Keep docstrings in sync with behavior changes in the same change set when practical.

## Anti-patterns

- Misleading docstrings that describe old behavior.
- Restating types alone when hints already carry them—add semantics and edge cases instead.
