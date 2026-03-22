# Example: optional `rules/project-example/` context

**Not** a Rule-0 executable workflow (see [`README.md`](README.md)). The **default** template for this pack is [`project.md`](project.md) and [`rules/project/`](rules/project/README.md).

[`rules/project-example/`](rules/project-example/README.md) is a **second** placeholder for repos shaped like an **adapters-only** library (`example_adapters` + **`domain-core`**). Copy or merge it when that shape fits; otherwise ignore it.

## Normative project rules (default)

**Repository-specific facts** for the **illustrated service** live under **[`rules/project/`](rules/project/README.md)**.

- Start with **[`project-context.md`](rules/project/project-context.md)**.
- **Do not duplicate** those details inside concrete protocols—**link** to `rules/project/` instead.

Abstract contracts live in [`abstract/`](abstract/README.md); executable workflows are [`*.md`](README.md) in this folder (except `README.md`, `project.md`, `project-example.md`, and paths under `protocols/rules/`).

## Rule packs (link targets for concrete protocols)

| Pack | Index |
|------|--------|
| Python | [`rules/python/README.md`](rules/python/README.md) |
| Design (layered / clean architecture) | [`rules/design/README.md`](rules/design/README.md) |
| Testing | [`rules/testing/README.md`](rules/testing/README.md) |
| Version control (commits) | [`rules/version-control/README.md`](rules/version-control/README.md) |
| **Project (default dummy service)** | [`rules/project/README.md`](rules/project/README.md) |

## Abstract → concrete workflow (this pack)

| Abstract | Concrete file |
|----------|----------------|
| Research | [`research.md`](research.md) |
| Plan | [`planning.md`](planning.md) |
| Design | [`design.md`](design.md) |
| Coding | [`coding.md`](coding.md), specialized [`cursor-rules.md`](cursor-rules.md) |
| Refactor | [`refactor.md`](refactor.md) |
| Debug | [`debug.md`](debug.md) |
| Testing | [`testing.md`](testing.md) |
| Review | [`review.md`](review.md) |
| Document | [`documentation.md`](documentation.md) |
| Integration | [`integration.md`](integration.md) |
| Deployment | [`deployment.md`](deployment.md) |
| Maintenance | [`maintenance.md`](maintenance.md) |
| Version control | [`version-control.md`](version-control.md) |

Running tests **without** edits uses **Testing**; **adding/fixing tests** or **production code** uses **Coding** (see [`README.md`](README.md)). Use **Version control** when recording commits per [`rules/version-control/`](rules/version-control/README.md).
