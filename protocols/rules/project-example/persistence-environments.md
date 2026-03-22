# Project rule: persistence environments (illustrative)

Normative expectations for **repository drivers** in this **template** adapters repo. Concrete protocols **link here**; they do not restate this table.

Related: [adapters-only-scope.md](adapters-only-scope.md), [project-context.md](project-context.md).

---

## Roles

**Multiple drivers** may target **different environments**, not “prototype vs optional production.”

| Driver | Illustrative role |
|--------|-------------------|
| **Local / embedded** (`LOCAL_DB_PATH` or equivalent) | **Local development** and **automated testing**: no external service, fast feedback. |
| **Server / managed DB** (`PRIMARY_DB_DSN` or equivalent) | **Production** and **staging** that mirrors production. |

Replace enum names (`RepositoryDriver.*`) and env vars with your project’s real identifiers.

---

## Implementation expectations

- New repository ports often aim for **implementations on both** drivers when the domain needs production and local parity, unless documented otherwise.
- **Default CI** usually exercises the **fast local** driver. **Production-class** behavior should still be validated in integration or staging-like runs.

---

## Integration and staging

Where a port has **local and server** implementations:

- Validate the **production-class** path in integration or staging (real DSN, migrations as applicable).
- Do not skip production-class validation indefinitely for code paths that ship to production.
