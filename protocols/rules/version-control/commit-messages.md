# Rule: Commit messages (Conventional Commits)

## Principle

Each commit message should be **machine-readable** and **human-clear**: a one-line **summary**, optional **body**, optional **footers** (breaking change, issue references).

## Format

```
<type>[optional scope]: <short summary>

[optional body]

[optional footer(s)]
```

- **Summary:** imperative mood (*add*, *fix*, not *added*); typically **≤ 72 characters** on the first line; no trailing period on the summary line (common style).
- **Scope:** optional noun in parentheses describing the area, e.g. `(protocols)`, `(binance)`, `(ci)`.
- **Body:** wrap at ~72 chars; explain *why* when the diff is not obvious.
- **Footer:** `BREAKING CHANGE: …` or `Refs #123` / `Fixes #456` per project tracker.

## Types (common)

| Type | Use |
|------|-----|
| `feat` | New user-visible capability |
| `fix` | Bug fix |
| `docs` | Documentation only |
| `style` | Formatting, whitespace (no behavior change) |
| `refactor` | Refactor without behavior change |
| `perf` | Performance improvement |
| `test` | Adding or fixing tests |
| `build` | Build system, packaging |
| `ci` | CI configuration |
| `chore` | Maintenance, deps, tooling that does not fit above |

Use the **narrowest** accurate type; prefer `feat`/`fix`/`docs`/`test` when they apply.

## Anti-patterns

- Vague summaries: `update`, `fix stuff`, `wip`.
- Unrelated changes described as a single `feat` or `fix`.
- Committing with empty or default messages (`git commit -m ""`).
