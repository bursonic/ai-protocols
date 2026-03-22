# Python rule: Code style

## Principle

Follow **PEP 8** (and relevant follow-on PEPs where the team adopts them). **Formatting and simple style choices should be enforced by automated tools**, not by debate in review.

## Practice

- Align with whatever formatter and linter the project already uses; do not introduce a second competing standard in the same codebase.
- When no tool is configured yet, prefer introducing **one** agreed formatter/linter and applying it consistently, rather than mixing manual and automated style.
- Keep incidental edits local: avoid reformatting unrelated regions when changing behavior.

## Anti-patterns

- Disabling lint rules globally without team agreement.
- Style-only mega-diffs bundled with functional changes without need.
