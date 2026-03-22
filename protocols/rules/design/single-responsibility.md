# Design rule: Single responsibility

## Principle

Each **component** (module, class, function) should have **one clear purpose** in the architecture: one reason to change driven by one kind of stakeholder concern.

## Practice

- Split when a unit mixes orchestration, mapping, validation, and I/O in ways that change for different reasons.
- Prefer small, composable pieces over multipurpose “utility” blobs.

## Anti-patterns

- “God” objects that know every subsystem.
- Changing one feature constantly breaking unrelated behavior because it lived in the same module.
