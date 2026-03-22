from __future__ import annotations

from pathlib import Path

import pytest
from typer.testing import CliRunner

from helpers import minimal_cursor_mdc
from protocol_pack.application.build_pipeline import run_build
from protocol_pack.exceptions import ManifestError, ResolveError
from protocol_pack.infrastructure.fs_local import LocalFilesystem
from protocol_pack.resolver.resolve import resolve_workspace
from protocol_pack.targets.cursor.emitter import CursorEmitter

TWO_PACK_ROOT = """[workspace]
name = "root"
layout_profile = "cursor.protocols_root"
target = "cursor"

[[packages]]
path = "base"

[[packages]]
path = "overlay"
"""

BASE_MANIFEST = """[package]
name = "base.pack"
version = "1.0.0"

[provides]
rules = [".cursor/rules/*.mdc"]
concrete_sources = []
abstract = []
"""

OVER_MANIFEST = """[package]
name = "overlay.pack"
version = "1.0.0"

[provides]
rules = [".cursor/rules/*.mdc"]
concrete_sources = []
abstract = []
"""


def _write_rule_pack(root: Path, content: str) -> None:
    rules = root / ".cursor" / "rules"
    rules.mkdir(parents=True)
    (rules / "shared.mdc").write_text(content, encoding="utf-8")


def test_multi_package_merge_order_replaces_rule_by_id(tmp_path: Path) -> None:
    (tmp_path / "protocol-pack.toml").write_text(TWO_PACK_ROOT, encoding="utf-8")
    base = tmp_path / "base"
    overlay = tmp_path / "overlay"
    for d, manifest in ((base, BASE_MANIFEST), (overlay, OVER_MANIFEST)):
        d.mkdir()
        (d / "protocol-pack.toml").write_text(manifest, encoding="utf-8")
    _write_rule_pack(base, minimal_cursor_mdc(description="base", body="base\n"))
    _write_rule_pack(overlay, minimal_cursor_mdc(description="overlay", body="overlay\n"))

    graph = resolve_workspace(tmp_path)
    assert [p.name for p in graph.packages] == ["base.pack", "overlay.pack"]

    fs = LocalFilesystem()
    staging = run_build(tmp_path, fs, CursorEmitter(fs=fs), clean=True)
    assert (staging / ".cursor" / "rules" / "shared.mdc").read_text(encoding="utf-8") == (
        minimal_cursor_mdc(description="overlay", body="overlay\n")
    )


def test_depends_reorders_before_declaration_order(tmp_path: Path) -> None:
    root_toml = """[workspace]
name = "root"
layout_profile = "cursor.protocols_root"
target = "cursor"

[[packages]]
path = "overlay"

[[packages]]
path = "base"
"""
    (tmp_path / "protocol-pack.toml").write_text(root_toml, encoding="utf-8")
    base = tmp_path / "base"
    overlay = tmp_path / "overlay"
    base.mkdir()
    overlay.mkdir()
    (base / "protocol-pack.toml").write_text(BASE_MANIFEST, encoding="utf-8")
    (overlay / "protocol-pack.toml").write_text(
        """[package]
name = "overlay.pack"
version = "1.0.0"
depends = ["base.pack"]

[provides]
rules = [".cursor/rules/*.mdc"]
concrete_sources = []
abstract = []
""",
        encoding="utf-8",
    )
    _write_rule_pack(base, minimal_cursor_mdc(description="base", body="base\n"))
    _write_rule_pack(overlay, minimal_cursor_mdc(description="overlay", body="overlay\n"))

    graph = resolve_workspace(tmp_path)
    assert [p.name for p in graph.packages] == ["base.pack", "overlay.pack"]


def test_cycle_in_depends_errors(tmp_path: Path) -> None:
    spec = """[workspace]
name = "root"

[[packages]]
path = "a"

[[packages]]
path = "b"
"""
    (tmp_path / "protocol-pack.toml").write_text(spec, encoding="utf-8")
    for name, depends in (
        ("a", 'depends = ["b.pack"]'),
        ("b", 'depends = ["a.pack"]'),
    ):
        d = tmp_path / name
        d.mkdir()
        (d / "protocol-pack.toml").write_text(
            f"""[package]
name = "{name}.pack"
version = "1"
{depends}

[provides]
rules = []
concrete_sources = []
abstract = []
""",
            encoding="utf-8",
        )
    with pytest.raises(ResolveError, match="Cycle"):
        resolve_workspace(tmp_path)


def test_unknown_depend_errors(tmp_path: Path) -> None:
    spec = """[workspace]
name = "root"

[[packages]]
path = "only"
"""
    (tmp_path / "protocol-pack.toml").write_text(spec, encoding="utf-8")
    p = tmp_path / "only"
    p.mkdir()
    (p / "protocol-pack.toml").write_text(
        """[package]
name = "solo"
version = "1"
depends = ["ghost"]

[provides]
rules = []
concrete_sources = []
abstract = []
""",
        encoding="utf-8",
    )
    with pytest.raises(ResolveError, match="ghost"):
        resolve_workspace(tmp_path)


def test_inline_package_with_packages_table_errors(tmp_path: Path) -> None:
    bad = """[workspace]
name = "root"

[package]
name = "oops"
version = "1"

[provides]
rules = []

[[packages]]
path = "x"
"""
    (tmp_path / "protocol-pack.toml").write_text(bad, encoding="utf-8")
    x = tmp_path / "x"
    x.mkdir()
    (x / "protocol-pack.toml").write_text(
        '[package]\nname = "x"\nversion = "1"\n[provides]\nrules = []\n',
        encoding="utf-8",
    )
    with pytest.raises(ManifestError, match="cannot combine"):
        resolve_workspace(tmp_path)


def test_doctor_cli_smoke(tmp_path: Path) -> None:
    (tmp_path / "protocol-pack.toml").write_text(
        """[workspace]
name = "w"
layout_profile = "cursor.protocols_root"
target = "cursor"

[package]
name = "p"
version = "1"

[provides]
rules = []
concrete_sources = []
abstract = []
""",
        encoding="utf-8",
    )
    runner = CliRunner()
    app = __import__("protocol_pack.cli.main", fromlist=["app"]).app
    result = runner.invoke(app, ["doctor", "--workspace", str(tmp_path)])
    assert result.exit_code == 0, result.stdout + result.stderr
    assert "Packages" in result.stdout
    assert "p" in result.stdout
    assert "Workspace" in result.stdout
