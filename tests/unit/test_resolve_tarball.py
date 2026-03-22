from __future__ import annotations

import tarfile
import uuid
from pathlib import Path

from protocol_pack.resolver.resolve import resolve_workspace

REMOTE_MANIFEST = """[package]
name = "remote.tarball.pack"
version = "1.0.0"

[provides]
rules = []
concrete_sources = ["protocols/*.md"]
abstract = []
"""


def _pack_tarball(pack_dir: Path, archive: Path) -> None:
    with tarfile.open(archive, "w:gz") as tf:
        tf.add(pack_dir, arcname="bundle")


def test_resolve_workspace_tarball_source(tmp_path: Path) -> None:
    pack = tmp_path / "bundle"
    pack.mkdir()
    (pack / "protocol-pack.toml").write_text(REMOTE_MANIFEST, encoding="utf-8")
    protos = pack / "protocols"
    protos.mkdir()
    (protos / "hello.md").write_text("# Hi\n", encoding="utf-8")

    archive = tmp_path / "dist.tgz"
    _pack_tarball(pack, archive)
    blob = archive.read_bytes()

    fixture_url = f"https://fixture.protocol-pack.test/{uuid.uuid4().hex}/dist.tgz"

    def fetch(url: str) -> bytes:
        assert url == fixture_url
        return blob

    ws_dir = tmp_path / "ws"
    ws_dir.mkdir()
    (ws_dir / "protocol-pack.toml").write_text(
        f"""[workspace]
name = "consumer"
layout_profile = "cursor.protocols_root"
target = "cursor"

[[packages]]
source = {{ url = "{fixture_url}" }}
""",
        encoding="utf-8",
    )

    graph = resolve_workspace(ws_dir, offline=False, tarball_fetch=fetch)
    assert len(graph.packages) == 1
    assert graph.packages[0].name == "remote.tarball.pack"
    assert graph.packages[0].source_kind == "tarball"
    assert graph.packages[0].resolved_sha
    assert (graph.packages[0].root_path / "protocols" / "hello.md").is_file()
