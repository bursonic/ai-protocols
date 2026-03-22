# Project context (placeholder service)

**Single entry point** for stack, layout, and cross-cutting expectations. Concrete protocols under `protocols/*.md` **link here** instead of repeating the same facts.

**This entire tree is a template:** rename packages, paths, and dependency repos to match your project.

See also: [repository-scope.md](repository-scope.md), [persistence-environments.md](persistence-environments.md).

---

## Stack and tooling

| Item | Detail |
|------|--------|
| Language | Python **3.12+** (see `pyproject.toml` if present) |
| Env / deps | **Placeholder** — e.g. Poetry, uv, or pip; use the **test command** your repo documents (often `pytest` or `poetry run pytest`) |
| Package | **`example_service`** under `src/example_service/` |
| Process entry | **`src/main.py`** — long-running process bootstrap (logging, config, wiring) |
| Private / sibling deps (illustrative) | **`domain-core`**, **`adapters-lib`**, **`event-contracts`** — replace with your real packages |

---

## Repository layout (illustrative)

| Path | Role |
|------|------|
| `src/example_service/app/` | Application / use-case modules orchestrating ports |
| `src/example_service/interaction/` | Inbound adapters (HTTP handlers, message consumers, CLI glue, …) |
| `src/example_service/orchestration/` | Composition root (e.g. factory that registers handlers) |
| `src/example_service/utils/` | Service-local helpers |
| `src/main.py` | Entrypoint: config, runtime loop or server startup |
| `tests/` | `pytest` (or your runner) |
| `docs/` | Design notes, runbooks, specs |
| `protocols/` | Concrete workflow protocols (Rule-0) |
| `protocols/rules/` | Rule packs: [python](../python/README.md), [design](../design/README.md), [testing](../testing/README.md), [version-control](../version-control/README.md), **project** (this folder) |

---

## Relationship to sibling repositories (dummy names)

| Dependency | Role in this **illustrative** system |
|------------|--------------------------------------|
| **`domain_core`** | Domain **ports**, entities, shared types consumed by `example_service.app` |
| **`adapters_lib`** | **Factories** and concrete **adapters** — **composed** in `main.py` / your composition root |
| **`event_contracts`** | Shared **routing keys / subject names** for messaging, if applicable |

This placeholder describes a **service-shaped** repo: it runs as a process and binds domain logic to infrastructure **without** reimplementing adapters owned by sibling packages.

---

## Testing expectations

| Location | What to test |
|----------|----------------|
| **`tests/`** | Service behavior with **mocks** for external ports unless you add explicit integration tests |
| **`domain-core`** (sibling) | Domain and core use-case tests owned by that repo |
| **`adapters-lib`** (sibling) | Adapter and factory tests owned by that repo |

Default CI for a service repo should stay **fast and deterministic** (mocks, no mandatory live brokers/DBs unless gated). Full-stack checks belong in integration or deployment pipelines when those services exist.

---

## Integration expectations (this repo)

“Integration” **here** means verifying **this service’s wiring** end-to-end (handler registration, factory-selected implementations, config) against real or containerized dependencies when you opt in.

**Low-level adapter internals** are validated in **`adapters-lib`** (or downstream envs), not re-owned here. When imported APIs drift after a dependency upgrade, fix **callsites** in `example_service` / `main.py` and add regression tests at this boundary—see [repository-scope.md](repository-scope.md).
