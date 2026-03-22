# Python rule: Typing

## Principle

Use **type hints** on **public** functions and methods and on **critical internal** logic where types clarify contracts and catch mistakes.

## Practice

- Annotate parameters and return types for APIs meant for other modules or packages.
- Use standard-library and well-maintained third-party types (`Protocol`, `TypedDict`, generics) when they reduce ambiguity.
- Prefer explicit `Optional` / `| None` and precise collection types over untyped containers in new code.

## Anti-patterns

- Public callables left entirely untyped without reason.
- Pervasive `Any` or unchecked `# type: ignore` to silence errors instead of fixing types.
