# Protocols

Workflow markdown here drives the agent per `.cursor/rules/protocol-first-workflow.mdc` and `docs/agent_protocol_spec.md`.

## Layout

| Location | Role |
|----------|------|
| `protocols/project.md` | **Router** — points to [`rules/project/`](rules/project/README.md) for normative project facts; abstract→concrete map; rule-pack indexes |
| `protocols/*.md` (except `README.md`, `project.md`, and `project-example.md`) | **Concrete** protocols — matched by Rule-0 and executed |
| `protocols/abstract/*.md` | **Abstract** contracts — not routed as workflows; concrete protocols must respect them |
| `protocols/planning.md` | **Meta** — multiple concrete protocols or ordering |
| `protocols/rules/python/` | **Language rules** — abstract Python standards (not Rule-0 workflows); apply when coding or reviewing |
| `protocols/rules/design/` | **Architecture rules** — abstract layering and boundaries (not Rule-0 workflows); apply when designing or reviewing structure |
| `protocols/rules/testing/` | **Testing rules** — abstract test strategy and quality (not Rule-0 workflows); apply when writing or reviewing tests |
| `protocols/rules/version-control/` | **VCS rules** — commit message and scope conventions (not Rule-0 workflows); apply when committing |
| `protocols/rules/project/` | **Project rules** — placeholder repo facts (stack, layout, boundaries); **replace** when adopting; concrete protocols **link** here instead of duplicating (not Rule-0 workflows) |

## Abstract taxonomy → concrete files

| Abstract | Concrete workflow |
|----------|-------------------|
| Research | `research.md` |
| Plan | `planning.md` |
| Design | `design.md` |
| Coding | `coding.md` (+ specialized `cursor-rules.md`) |
| Refactor | `refactor.md` |
| Debug | `debug.md` |
| Testing | `testing.md` |
| Review | `review.md` |
| Document | `documentation.md` |
| Integration | `integration.md` |
| Deployment | `deployment.md` |
| Maintenance | `maintenance.md` |
| Version control | `version-control.md` |

**Note:** Test **fixes** and **new tests** are **Coding**, not **Testing** (abstract Testing forbids code changes).

## Adding a concrete protocol

- Create `protocols/<short-name>.md` with a **title** and **When to use** (or **Purpose**).
- Add `Aligns with abstract: …` pointing at `protocols/abstract/<name>.md`.
- Add **Project context** (link [`project.md`](project.md) and [`rules/project/README.md`](rules/project/README.md)); put **project-specific** detail in [`rules/project/`](rules/project/README.md), not in the protocol body.
- Add **Applicable rules** with links under [`rules/python/`](rules/python/README.md), [`rules/design/`](rules/design/README.md), [`rules/testing/`](rules/testing/README.md), [`rules/version-control/`](rules/version-control/README.md), and [`rules/project/`](rules/project/README.md) where relevant.
- Keep steps actionable; put **repository-specific** facts in [`rules/project/`](rules/project/README.md), not in the protocol body.

## Abstract contracts

All abstract definitions live in `protocols/abstract/`. Extend the system by adding a new abstract file only when introducing a new contract family, then add or update a matching concrete file.
