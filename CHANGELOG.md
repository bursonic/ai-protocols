# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.0] — 2025-03-22

### Added

- `protocol-pack` CLI: `init`, `build`, `doctor`, and `install` (including `--link` for symlinked staging).
- Resolve and compose protocol packs from manifests (`protocol-pack.toml`), lockfile support, and tarball package sources (`source = { url = "…" }` with optional `sha256` / `path`).
- Cursor-oriented staging: emit rules and concrete protocols, optional `--generate-router` / `--merge-router`, `--emit-provenance`, `--merge-report` JSON provenance.
- Skills staging, `.mdc` rule validation (skippable via `--no-validate-rules` for legacy packs).
- Packaging as the `protocol-pack` distribution on PyPI (see `pyproject.toml`).
