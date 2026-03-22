# Project rule: adapters-only scope (placeholder library)

Related: [project-context.md](project-context.md), [persistence-environments.md](persistence-environments.md).

---

## Principle

This **template** describes a repository that ships **infrastructure adapters and factories** implementing ports defined in a sibling **`domain-core`** package. It does **not** ship application delivery or long-running orchestration as a product feature.

---

## In scope (`src/example_adapters/`)

- Concrete implementations of domain ports (repositories, HTTP clients, message adapters, …).
- **Factories** that select a driver and return an implementation.
- **Utilities** tightly coupled to those adapters.
- **Unit and integration tests** for the above (`tests/`).

---

## Out of scope (belongs elsewhere)

| Do **not** add here | Where it belongs |
|---------------------|------------------|
| **CLI** entry modules, `python -m` app shims under this package | Consumer application or job runner repo |
| **Use cases / application services** (orchestrating ports into user-facing operations) | **`domain-core`** or an app repo |
| **HTTP/API servers** or schedulers “for the product” | Application layer outside this repo |

Orchestration code may **import** `example_adapters` factories and pass implementations into use cases from **`domain-core`**; that wiring is **not** implemented here.

---

## Practice

- When adding a feature, ask: “Is this an **adapter** to an external system or a **factory** over drivers?” If yes, it fits. If it is “run this workflow from the shell as the product,” it does not.
- Design docs under `docs/` here should describe **drivers and persistence**; reference **`domain-core`** for use cases and consumer invocation.

## Relation to generic design rules

Abstract rules such as [use-case isolation](../design/use-case-isolation.md) and [layered separation](../design/layered-separation.md) still apply in general. This file fixes **where** layers live for **this illustrative adapters repo**: **use cases stay in `domain-core` (or app repos); `example_adapters` stays infrastructure-only.**
