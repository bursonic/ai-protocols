# Project rules (`protocols/rules/project/`)

**Placeholder, repository-specific facts** for an **illustrative** Python service (`example_service`). Replace names, paths, and sibling packages when you adopt this pack.

Concrete protocols under `protocols/*.md` should **link** to these files instead of re-embedding the same logic.

**Read first:** [project-context.md](project-context.md).

| File | Topic |
|------|--------|
| [project-context.md](project-context.md) | Stack, tooling, layout, sibling deps, testing/integration expectations |
| [repository-scope.md](repository-scope.md) | What belongs in this repo vs `adapters-lib` / `domain-core` / `event-contracts` |
| [persistence-environments.md](persistence-environments.md) | Stores, env vars, tests vs runtime (illustrative) |

---

## How this relates to `protocols/project.md`

[`project.md`](../../project.md) is the **router** for Rule-0: it points **here** for project-specific detail. Concrete protocols use a short **Project context** block that links to `project.md` and this folder.

---

## How this relates to other rule packs

| Pack | Role |
|------|------|
| [rules/python/](../python/README.md), [rules/design/](../design/README.md), [rules/testing/](../testing/README.md) | Language- and architecture-level guidance (often reusable across repos). |
| **rules/project/** (this folder) | **This repository’s** facts—overrides or narrows generic rules when both apply. |

---

## Example / second template pack

[`rules/project-example/`](../project-example/README.md) holds a **different** placeholder (adapters-only library). It is **not** normative for the service template in this folder.
