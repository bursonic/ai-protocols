# Rule: Commit scope

## Principle

One commit should represent **one logical change** (or one tightly coupled set of edits) so history is **reviewable** and **revertible** without collateral damage.

## Practice

- Stage **explicit paths** (`git add path1 path2`) or `git add -p` when splitting hunks; avoid blind `git add .` unless the working tree is known clean and the user asked for an all-inclusive commit.
- Split **unrelated** edits (e.g. drive-by format of a file you did not need to touch) into a separate commit or leave them unstaged.
- Pair **mechanical** changes (rename-only, format-only) with **behavioral** changes only when they are inseparable; otherwise commit formatting separately with `style` or `chore`.

## Secrets and generated artifacts

- Do **not** commit: secrets, API keys, `.env` with real values, large generated artifacts, or editor junk unless the project standard explicitly tracks them (e.g. `poetry.lock` **is** usually committed for apps/libs).
- Use `.gitignore` as the source of truth; if unsure, **ask** before adding a new tracked file class.

## Anti-patterns

- Mixing a feature and a dependency major bump without noting breaking impact in the message or body.
- “Checkpoint” commits with meaningless messages on shared branches when fixup/squash is the team norm.
