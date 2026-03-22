from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path

import pytest

from protocol_pack.resolver.resolve import resolve_workspace

pytestmark = pytest.mark.integration


def _have_git() -> bool:
    return shutil.which("git") is not None


@pytest.fixture
def local_git_url(tmp_path: Path) -> str:
    repo = tmp_path / "origin_repo"
    repo.mkdir()
    rules = repo / ".cursor" / "rules"
    rules.mkdir(parents=True)
    (rules / "g.mdc").write_text("g\n", encoding="utf-8")
    (repo / "protocol-pack.toml").write_text(
        """[package]
name = "fileurl.pack"
version = "1.0.0"

[provides]
rules = [".cursor/rules/*.mdc"]
concrete_sources = []
abstract = []
""",
        encoding="utf-8",
    )
    env = {
        **os.environ,
        "GIT_AUTHOR_NAME": "t",
        "GIT_AUTHOR_EMAIL": "t@t.t",
        "GIT_COMMITTER_NAME": "t",
        "GIT_COMMITTER_EMAIL": "t@t.t",
    }
    subprocess.run(["git", "-C", str(repo), "init"], check=True, capture_output=True, env=env)
    subprocess.run(["git", "-C", str(repo), "add", "."], check=True, capture_output=True, env=env)
    subprocess.run(
        ["git", "-C", str(repo), "commit", "-m", "init"],
        check=True,
        capture_output=True,
        env=env,
    )
    # file:// absolute URL
    return repo.resolve().as_uri()


@pytest.mark.skipif(not _have_git(), reason="git not on PATH")
def test_resolve_file_url_git_package(tmp_path: Path, local_git_url: str) -> None:
    ws = tmp_path / "ws"
    ws.mkdir()
    (ws / "protocol-pack.toml").write_text(
        f"""[workspace]
name = "ws"
layout_profile = "cursor.protocols_root"
target = "cursor"

[[packages]]
source = {{ git = "{local_git_url}", ref = "HEAD" }}
""",
        encoding="utf-8",
    )

    graph = resolve_workspace(ws, offline=False)
    assert len(graph.packages) == 1
    pkg = graph.packages[0]
    assert pkg.name == "fileurl.pack"
    assert pkg.source_kind == "git"
    assert pkg.resolved_sha and len(pkg.resolved_sha) >= 7
