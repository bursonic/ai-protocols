from __future__ import annotations

import shutil
from pathlib import Path

from helpers import minimal_cursor_mdc
from protocol_pack.application.build_pipeline import run_build
from protocol_pack.infrastructure.fs_local import LocalFilesystem
from protocol_pack.resolver.resolve import resolve_workspace
from protocol_pack.targets.cursor.emitter import CursorEmitter


class FakeGitPort:
    """Populate cache dir from a local fixture tree (no network)."""

    def __init__(self, template_root: Path, sha: str = "a" * 40) -> None:
        self.template_root = template_root.resolve()
        self.sha = sha

    def ensure_clone(
        self,
        url: str,
        ref: str,
        dest: Path,
        *,
        offline: bool = False,
    ) -> str:
        _ = url, ref, offline
        dest = dest.resolve()
        if dest.exists():
            shutil.rmtree(dest)
        shutil.copytree(self.template_root, dest)
        return self.sha


def _write_pack(template: Path) -> None:
    rules = template / ".cursor" / "rules"
    rules.mkdir(parents=True)
    (rules / "remote.mdc").write_text(
        minimal_cursor_mdc(description="remote", body="from-remote\n"),
        encoding="utf-8",
    )
    (template / "protocol-pack.toml").write_text(
        """[package]
name = "remote.pack"
version = "1.0.0"

[provides]
rules = [".cursor/rules/*.mdc"]
concrete_sources = []
abstract = []
""",
        encoding="utf-8",
    )


def test_resolve_git_source_uses_git_port_and_lockfile_records_sha(tmp_path: Path) -> None:
    template = tmp_path / "template"
    template.mkdir()
    _write_pack(template)

    ws = tmp_path / "ws"
    ws.mkdir()
    (ws / "protocol-pack.toml").write_text(
        """[workspace]
name = "ws"
layout_profile = "cursor.protocols_root"
target = "cursor"

[[packages]]
source = { git = "https://example.test/repo.git", ref = "main" }
""",
        encoding="utf-8",
    )

    graph = resolve_workspace(ws, git_port=FakeGitPort(template))
    assert len(graph.packages) == 1
    pkg = graph.packages[0]
    assert pkg.source_kind == "git"
    assert pkg.resolved_sha == "a" * 40
    assert pkg.git_url == "https://example.test/repo.git"
    assert (pkg.root_path / "protocol-pack.toml").is_file()

    fs = LocalFilesystem()
    git = FakeGitPort(template)
    staging = run_build(
        ws,
        fs,
        CursorEmitter(fs=fs),
        clean=True,
        offline=True,
        git_port=git,
    )
    assert (staging / ".cursor" / "rules" / "remote.mdc").read_text(encoding="utf-8") == (
        minimal_cursor_mdc(description="remote", body="from-remote\n")
    )

    lock = (ws / "protocol-pack.lock.json").read_text(encoding="utf-8")
    assert '"kind": "git"' in lock
    assert pkg.resolved_sha in lock


def test_git_monorepo_subpath(tmp_path: Path) -> None:
    template = tmp_path / "template"
    sub = template / "nested" / "pack"
    sub.mkdir(parents=True)
    _write_pack(sub)

    ws = tmp_path / "ws"
    ws.mkdir()
    (ws / "protocol-pack.toml").write_text(
        """[workspace]
name = "ws"
layout_profile = "cursor.protocols_root"
target = "cursor"

[[packages]]
source = { git = "https://example.test/mono.git", ref = "main", path = "nested/pack" }
""",
        encoding="utf-8",
    )

    graph = resolve_workspace(ws, git_port=FakeGitPort(template))
    pkg = graph.packages[0]
    assert pkg.git_subpath == "nested/pack"
    assert (pkg.root_path / "protocol-pack.toml").is_file()
