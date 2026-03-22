# Project context (placeholder adapters library)

**Single entry point** for stack, layout, and cross-cutting expectations. Concrete protocols under `protocols/*.md` **link here** instead of repeating the same facts.

**Template only:** rename `example_adapters`, `domain-core`, and paths to match your real adapters repository.

See also: [adapters-only-scope.md](adapters-only-scope.md), [persistence-environments.md](persistence-environments.md).

---

## Stack and tooling

| Item | Detail |
|------|--------|
| Language | Python **3.12+** (`pyproject.toml` when present) |
| Env / deps | **Placeholder** — use the test runner your repo documents (often `pytest` or `poetry run pytest`) |
| Package | **`example_adapters`** under `src/example_adapters/` |
| External domain | **`domain-core`** defines shared **ports** and **use cases**; this repo implements **adapters and factories** only ([scope](adapters-only-scope.md)) |

---

## Repository layout

| Path | Role |
|------|------|
| `src/example_adapters/` | Concrete adapters, factories, driver utilities |
| `tests/` | Test suite |
| `docs/` | Project documentation |
| `protocols/` | Concrete workflow protocols (Rule-0) |
| `protocols/rules/` | Rule packs: [python](../python/README.md), [design](../design/README.md), [testing](../testing/README.md), [version-control](../version-control/README.md), **project-example** (this folder) |

---

## Relationship to `domain-core`

- **Ports and use cases** live in **`domain_core.*`** (names illustrative).
- **`example_adapters`** provides **implementations** selected via factories and **does not** add use-case classes, CLIs, or `python -m` app entry points—see [adapters-only-scope.md](adapters-only-scope.md).

---

## Testing expectations

| Location | What to test |
|----------|----------------|
| **This repo** (`tests/`) | Adapters, factories — often with a **fast local** driver (e.g. embedded DB) in CI. |
| **`domain-core`** | Use-case and domain unit tests. |

Dual-driver ports: see [persistence-environments.md](persistence-environments.md) for production-class validation expectations.

---

## Integration expectations (this repo)

“Integration” **here** means **factories + adapters + storage/messaging** together (or documenting env for local runs). **Product entrypoints and job schedulers** belong in **consumer repos** or **`domain-core`**—not in `example_adapters` ([scope](adapters-only-scope.md)).
