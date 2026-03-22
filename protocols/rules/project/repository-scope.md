# Project rule: repository scope (placeholder service)

Related: [project-context.md](project-context.md), [persistence-environments.md](persistence-environments.md).

---

## Principle

This **template** describes a **runnable application service**: inbound drivers (e.g. message bus, HTTP), modules that orchestrate **ports** from **`domain-core`**, and **composition** of **`adapters-lib`** factories. It does **not** replace sibling packages; it **consumes** them.

Replace **`example_service`**, **`domain-core`**, and **`adapters-lib`** with your real names.

---

## In scope

- **`src/example_service/`** — interaction layer, composition, app modules, and service-local utilities.
- **`src/main.py`** — process entry, bootstrap, construction of adapters via factories, route/handler registration.
- **`tests/`** — automated tests for the above (mocks for external ports).
- **Container / Makefile / scripts** — how **this** service is built and run (ops surface for this repo).

---

## Out of scope (belongs in sibling repos)

| Do **not** add **here** (as new primary home) | Where it belongs |
|-----------------------------------------------|------------------|
| New **external-system** adapter implementations | **`adapters-lib`** (or equivalent) |
| New **repository / bus / client** driver implementations | **`adapters-lib`** |
| New **domain port** definitions, entities, or reusable use-case packages | **`domain-core`** |
| Reusable **event schema / topic** modules consumed by multiple services | **`event-contracts`** (or shared schema repo) |

You **may** add thin **service-specific** glue (wiring, registration helpers) when it is clearly about **this** process, not a reusable driver.

---

## Practice

- When adding behavior, ask: “Is this **how we run and route this service**, or **how we talk to $SYSTEM generically**?” The latter belongs in **`adapters-lib`** (or **`domain-core`** for domain rules).
- Design docs under `docs/` for **this** repo should describe **service behavior, data flow, and deployment**; deep adapter design stays with the **adapters** package.

## Relation to generic design rules

Abstract rules such as [use-case isolation](../design/use-case-isolation.md) and [layered separation](../design/layered-separation.md) describe **how** to structure software. This file fixes **where** major pieces live **in this illustrative multi-repo layout**: **adapters/factories in `adapters-lib`**, **ports and shared domain in `domain-core`**, **this repo** as the **process** that binds them.
