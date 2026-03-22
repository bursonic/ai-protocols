from __future__ import annotations

from pathlib import Path

from helpers import minimal_cursor_mdc
from protocol_pack.application.build_pipeline import run_build
from protocol_pack.infrastructure.fs_local import LocalFilesystem
from protocol_pack.resolver.resolve import resolve_phase0
from protocol_pack.targets.cursor.emitter import CursorEmitter

ROOT_MANIFEST = """[workspace]
name = "root"
layout_profile = "cursor.protocols_root"
target = "cursor"

[[packages]]
path = "vendor/pack"
"""

PACK_MANIFEST = """[package]
name = "vendor.pack"
version = "1.0.0"

[provides]
rules = [".cursor/rules/*.mdc"]
concrete_sources = []
abstract = []
"""


def test_resolve_single_packages_path(tmp_path: Path) -> None:
    (tmp_path / "protocol-pack.toml").write_text(ROOT_MANIFEST, encoding="utf-8")
    pack = tmp_path / "vendor" / "pack"
    (pack / ".cursor" / "rules").mkdir(parents=True)
    (pack / ".cursor" / "rules" / "x.mdc").write_text(
        minimal_cursor_mdc(description="x", body="ok"),
        encoding="utf-8",
    )
    (pack / "protocol-pack.toml").write_text(PACK_MANIFEST, encoding="utf-8")

    graph = resolve_phase0(tmp_path)
    assert len(graph.packages) == 1
    assert graph.packages[0].root_path == pack.resolve()

    fs = LocalFilesystem()
    emitter = CursorEmitter(fs=fs)
    staging = run_build(tmp_path, fs, emitter, clean=True)
    assert (staging / ".cursor" / "rules" / "x.mdc").read_text(encoding="utf-8") == (
        minimal_cursor_mdc(description="x", body="ok")
    )


def test_multi_package_path_resolve(tmp_path: Path) -> None:
    multi = """[workspace]
name = "root"
layout_profile = "cursor.protocols_root"
target = "cursor"

[[packages]]
path = "a"

[[packages]]
path = "b"
"""
    (tmp_path / "protocol-pack.toml").write_text(multi, encoding="utf-8")
    for name in ("a", "b"):
        p = tmp_path / name
        p.mkdir()
        (p / "protocol-pack.toml").write_text(
            f'[package]\nname = "pack.{name}"\nversion = "1"\n[provides]\nrules = []\n',
            encoding="utf-8",
        )
    graph = resolve_phase0(tmp_path)
    assert len(graph.packages) == 2
