# Project rules (`protocols/rules/project-example/`)

**Second placeholder** for an **adapters-only** Python library (`example_adapters`). Use it as a **copy-paste template** for repositories that implement ports from **`domain-core`** and must not own product entrypoints.

Concrete protocols under `protocols/*.md` normally link to [`rules/project/`](../project/README.md); this folder is **optional** reference material.

**Read first:** [project-context.md](project-context.md).

| File | Topic |
|------|--------|
| [project-context.md](project-context.md) | Stack, tooling, layout, `domain-core` relationship, testing/integration |
| [adapters-only-scope.md](adapters-only-scope.md) | No CLI, no use cases, no app servers in `src/` |
| [persistence-environments.md](persistence-environments.md) | Local vs production-class drivers (illustrative) |

---

## How this relates to `protocols/project.md`

[`project.md`](../../project.md) is the **router** for Rule-0 for the **main** protocol pack. If you adopt **only** the adapters-library shape, copy these files to `rules/project/` (or symlink) and update `project.md` to point at them.

---

## How this relates to other rule packs

| Pack | Role |
|------|------|
| [rules/python/](../python/README.md), [rules/design/](../design/README.md), [rules/testing/](../testing/README.md) | Language- and architecture-level guidance. |
| **rules/project-example/** (this folder) | **Illustrative adapters repo** — not the default service template. |
