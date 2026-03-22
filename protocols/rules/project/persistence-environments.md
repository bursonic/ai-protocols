# Project rule: persistence and messaging (placeholder service)

Normative expectations for **how this template service** talks to data stores and message buses. Concrete protocols **link here**; they do not restate this table.

**Replace** store names, env vars, and driver identifiers with your real stack.

Related: [repository-scope.md](repository-scope.md), [project-context.md](project-context.md).

---

## Runtime (illustrative wiring)

The process entry (`src/main.py` in this template) might compose:

- A **message broker** client — illustrative env **`MESSAGE_BROKER_URL`** (document in `.env.example` when you add one).
- A **primary database** for durable state — illustrative env **`PRIMARY_DB_DSN`**.

Changing drivers (e.g. an embedded **local DB** for experiments) is a **code or config change** at the composition site; **`adapters-lib`** (or your adapters package) continues to own **implementations** per driver enum or config flag.

---

## Optional: dual-store or multi-environment parity

If your domain uses **two persistence backends** (e.g. production server DB vs local file DB):

| Store | Illustrative role |
|-------|-------------------|
| **Primary DB** (`PRIMARY_DB_DSN`) | **Production** and staging that mirrors production. |
| **Local / embedded DB** (`LOCAL_DB_PATH`) | **Local development and automated tests** only — not a production target unless you explicitly choose otherwise. |

Adapters for both should implement the **same** `domain-core` ports; **`main.py`** (or a config module) chooses the driver by environment.

---

## Environment variables (representative)

Keep **`.env.example`** aligned with what the entrypoint actually reads (API keys, DSNs, broker URLs). Names above are **placeholders**.

---

## Automated tests (`tests/`)

- **Default:** mocks for repositories, external APIs, and message clients — **no** live broker or primary DB required for routine `pytest` runs.
- **Optional integration:** gate real I/O with markers, env flags, or separate CI jobs so default runs stay deterministic.

---

## Division of responsibility

| Concern | Owner (illustrative) |
|---------|----------------------|
| **Implementations** of repository / bus ports | **`adapters-lib`** |
| **Which** driver the running service selects | **This repo** (`main.py` or config) |
| Domain **contract** of ports | **`domain-core`** |

When multiple drivers exist for a port, validating **production** behavior against the **production-class** store remains important—typically in **adapters** integration tests or staging—while **this** repo’s tests focus on **composition and app logic** with mocks.
