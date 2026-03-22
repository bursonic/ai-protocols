from __future__ import annotations

from pathlib import Path

import pytest
from typer.testing import CliRunner

from helpers import minimal_cursor_mdc
from protocol_pack.application.build_pipeline import run_build
from protocol_pack.exceptions import EmitError
from protocol_pack.infrastructure.fs_local import LocalFilesystem
from protocol_pack.targets.cursor.emitter import CursorEmitter
from protocol_pack.targets.cursor.mdc_validate import validate_cursor_rule_mdc
from protocol_pack.targets.cursor.router_rule import build_router_rule_mdc

MANIFEST = """[workspace]
name = "fixture-ws"
layout_profile = "cursor.protocols_root"
target = "cursor"

[package]
name = "fixture.pack"
version = "0.0.1"

[provides]
rules = [".cursor/rules/*.mdc"]
concrete_sources = []
abstract = []
"""


def test_validate_accepts_minimal_rule() -> None:
    validate_cursor_rule_mdc(
        Path("rule.mdc"),
        minimal_cursor_mdc(description="d", body="body\n"),
    )


def test_validate_rejects_plain_text() -> None:
    with pytest.raises(EmitError, match="frontmatter"):
        validate_cursor_rule_mdc(Path("bad.mdc"), "not frontmatter")


def test_validate_rejects_missing_scope() -> None:
    yaml_only = "---\ndescription: x\nalwaysApply: false\n---\n"
    with pytest.raises(EmitError, match="globs"):
        validate_cursor_rule_mdc(Path("bad.mdc"), yaml_only)


def test_generated_router_passes_validation() -> None:
    text = build_router_rule_mdc("cursor.protocols_root")
    validate_cursor_rule_mdc(Path("protocol-pack-router.mdc"), text)


def test_build_fails_on_invalid_rule(tmp_path: Path) -> None:
    (tmp_path / "protocol-pack.toml").write_text(MANIFEST, encoding="utf-8")
    rules_dir = tmp_path / ".cursor" / "rules"
    rules_dir.mkdir(parents=True)
    (rules_dir / "bad.mdc").write_text("not valid\n", encoding="utf-8")

    with pytest.raises(EmitError):
        run_build(tmp_path, LocalFilesystem(), CursorEmitter(fs=LocalFilesystem()), clean=True)


def test_build_no_validate_rules_allows_invalid_mdc(tmp_path: Path) -> None:
    (tmp_path / "protocol-pack.toml").write_text(MANIFEST, encoding="utf-8")
    rules_dir = tmp_path / ".cursor" / "rules"
    rules_dir.mkdir(parents=True)
    (rules_dir / "bad.mdc").write_text("legacy content\n", encoding="utf-8")

    run_build(
        tmp_path,
        LocalFilesystem(),
        CursorEmitter(fs=LocalFilesystem()),
        clean=True,
        validate_rules=False,
    )
    staging = tmp_path / ".protocol-pack" / "build"
    assert (staging / ".cursor" / "rules" / "bad.mdc").read_text(encoding="utf-8") == (
        "legacy content\n"
    )


def test_cli_build_no_validate_rules(tmp_path: Path) -> None:
    (tmp_path / "protocol-pack.toml").write_text(MANIFEST, encoding="utf-8")
    (tmp_path / ".cursor" / "rules").mkdir(parents=True)
    (tmp_path / ".cursor" / "rules" / "z.mdc").write_text("z\n", encoding="utf-8")

    runner = CliRunner()
    app = __import__("protocol_pack.cli.main", fromlist=["app"]).app
    result = runner.invoke(
        app,
        ["build", "--workspace", str(tmp_path), "--clean", "--no-validate-rules"],
    )
    assert result.exit_code == 0, result.stdout + result.stderr
