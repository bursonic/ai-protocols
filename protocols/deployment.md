# Protocol: Deployment

Aligns with abstract: **Deployment** (`protocols/abstract/deployment.md`).

## Project context

See [`project.md`](project.md). **Project-specific rules:** [`rules/project/README.md`](rules/project/README.md). Version and packaging per your build tool (often `pyproject.toml`; e.g. `python -m build`, Poetry, or uv—see project docs).

## Applicable rules

[Python — dependency management](rules/python/dependency-management.md), [configuration](rules/python/configuration.md), [tooling](rules/python/tooling.md); [Testing — CI enforcement](rules/testing/ci-enforcement.md). [Python README](rules/python/README.md). For **committing** release/version changes, follow [version-control](version-control.md) and [commit messages](rules/version-control/commit-messages.md).

## When to use

The user wants artifacts **built, versioned, or published** (e.g. release tag, wheel/sdist build, publish to an index) or CI/release config updated for that goal.

## Steps

1. Confirm target (registry, tag scheme) and version bump policy; never commit secrets.
2. Update version/changelog/release notes as required by project convention (e.g. `pyproject.toml`, tags).
3. Run the project’s **build** command (and publish only if the user explicitly requested and the environment allows); report command output.
4. Note follow-ups (e.g. tag push, pipeline trigger) if they cannot be done from this environment.
