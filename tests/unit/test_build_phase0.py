from __future__ import annotations

from pathlib import Path

import pytest
from typer.testing import CliRunner

from helpers import minimal_cursor_mdc
from protocol_pack.application.build_pipeline import run_build
from protocol_pack.infrastructure.fs_local import LocalFilesystem
from protocol_pack.targets.cursor.emitter import CursorEmitter

MANIFEST = """[workspace]
name = "fixture-ws"
layout_profile = "cursor.protocols_root"
target = "cursor"

[package]
name = "fixture.pack"
version = "0.0.1"

[provides]
rules = [".cursor/rules/*.mdc"]
concrete_sources = ["protocols/*.md"]
abstract = []
"""


def test_build_copies_rules_and_protocols_to_staging(tmp_path: Path) -> None:
    root = tmp_path
    (root / "protocol-pack.toml").write_text(MANIFEST, encoding="utf-8")
    rules_dir = root / ".cursor" / "rules"
    rules_dir.mkdir(parents=True)
    (rules_dir / "hello.mdc").write_text(
        minimal_cursor_mdc(description="hi", body="body\n"),
        encoding="utf-8",
    )
    protos = root / "protocols"
    protos.mkdir()
    (protos / "coding.md").write_text("# Coding\n", encoding="utf-8")

    fs = LocalFilesystem()
    emitter = CursorEmitter(fs=fs)
    staging = run_build(root, fs, emitter, clean=True)

    assert (root / "protocol-pack.lock.json").is_file()

    assert (staging / ".cursor" / "rules" / "hello.mdc").read_text(encoding="utf-8") == (
        minimal_cursor_mdc(description="hi", body="body\n")
    )
    assert (staging / "protocols" / "coding.md").exists()


def test_cli_build_end_to_end(tmp_path: Path) -> None:
    (tmp_path / "protocol-pack.toml").write_text(MANIFEST, encoding="utf-8")
    (tmp_path / ".cursor" / "rules").mkdir(parents=True)
    (tmp_path / ".cursor" / "rules" / "r.mdc").write_text(
        minimal_cursor_mdc(description="r", body="x"),
        encoding="utf-8",
    )
    (tmp_path / "protocols").mkdir()
    (tmp_path / "protocols" / "p.md").write_text("y", encoding="utf-8")

    runner = CliRunner()
    result = runner.invoke(
        __import__("protocol_pack.cli.main", fromlist=["app"]).app,
        ["build", "--workspace", str(tmp_path), "--clean"],
    )
    assert result.exit_code == 0, result.stdout + result.stderr
    staging = tmp_path / ".protocol-pack" / "build"
    assert (staging / ".cursor" / "rules" / "r.mdc").read_text(encoding="utf-8") == (
        minimal_cursor_mdc(description="r", body="x")
    )


@pytest.mark.parametrize(
    "profile,proto_prefix",
    [
        ("cursor.protocols_root", "protocols"),
        ("cursor.cursor_subtree", ".cursor/protocols"),
    ],
)
def test_profile_controls_protocol_staging_dir(
    tmp_path: Path,
    profile: str,
    proto_prefix: str,
) -> None:
    manifest = MANIFEST.replace("cursor.protocols_root", profile)
    (tmp_path / "protocol-pack.toml").write_text(manifest, encoding="utf-8")
    (tmp_path / ".cursor" / "rules").mkdir(parents=True)
    (tmp_path / ".cursor" / "rules" / "r.mdc").write_text(
        minimal_cursor_mdc(description="r", body="x"),
        encoding="utf-8",
    )
    (tmp_path / "protocols").mkdir()
    (tmp_path / "protocols" / "p.md").write_text("y", encoding="utf-8")

    fs = LocalFilesystem()
    emitter = CursorEmitter(fs=fs)
    staging = run_build(tmp_path, fs, emitter, clean=True, layout_profile_override=profile)
    assert (staging / proto_prefix / "p.md").read_text(encoding="utf-8") == "y"


MANIFEST_WITH_SKILLS = MANIFEST.replace(
    "rules = [",
    'skills = [".cursor/skills/**"]\nrules = [',
)


def test_build_copies_skills_to_staging(tmp_path: Path) -> None:
    root = tmp_path
    (root / "protocol-pack.toml").write_text(MANIFEST_WITH_SKILLS, encoding="utf-8")
    rules_dir = root / ".cursor" / "rules"
    rules_dir.mkdir(parents=True)
    (rules_dir / "hello.mdc").write_text(
        minimal_cursor_mdc(description="hi", body="body\n"),
        encoding="utf-8",
    )
    skill_dir = root / ".cursor" / "skills" / "demo-skill"
    skill_dir.mkdir(parents=True)
    (skill_dir / "SKILL.md").write_text(
        "---\nname: demo-skill\ndescription: Demo\n---\n# Demo\n",
        encoding="utf-8",
    )
    protos = root / "protocols"
    protos.mkdir()
    (protos / "coding.md").write_text("# Coding\n", encoding="utf-8")

    fs = LocalFilesystem()
    staging = run_build(root, fs, CursorEmitter(fs=fs), clean=True)

    skill_out = staging / ".cursor" / "skills" / "demo-skill" / "SKILL.md"
    assert skill_out.read_text(encoding="utf-8") == (
        "---\nname: demo-skill\ndescription: Demo\n---\n# Demo\n"
    )


def test_merge_router_patches_protocol_first_workflow(tmp_path: Path) -> None:
    (tmp_path / "protocol-pack.toml").write_text(MANIFEST, encoding="utf-8")
    rules_dir = tmp_path / ".cursor" / "rules"
    rules_dir.mkdir(parents=True)
    (rules_dir / "hello.mdc").write_text(
        minimal_cursor_mdc(description="hi", body="body\n"),
        encoding="utf-8",
    )
    (rules_dir / "protocol-first-workflow.mdc").write_text(
        minimal_cursor_mdc(description="Rule-0", body="# Local rule\n"),
        encoding="utf-8",
    )
    (tmp_path / "protocols").mkdir()
    (tmp_path / "protocols" / "coding.md").write_text("# Coding\n", encoding="utf-8")

    fs = LocalFilesystem()
    staging = run_build(
        tmp_path,
        fs,
        CursorEmitter(fs=fs),
        clean=True,
        merge_router=True,
    )
    wf = staging / ".cursor" / "rules" / "protocol-first-workflow.mdc"
    text = wf.read_text(encoding="utf-8")
    assert "protocol-pack:router-merge-start" in text
    assert "# Local rule" in text
    assert not (staging / ".cursor" / "rules" / "protocol-pack-router.mdc").exists()


def test_emit_provenance_prepends_comment(tmp_path: Path) -> None:
    (tmp_path / "protocol-pack.toml").write_text(MANIFEST, encoding="utf-8")
    (tmp_path / ".cursor" / "rules").mkdir(parents=True)
    (tmp_path / ".cursor" / "rules" / "r.mdc").write_text(
        minimal_cursor_mdc(description="r", body="x"),
        encoding="utf-8",
    )
    (tmp_path / "protocols").mkdir()
    (tmp_path / "protocols" / "coding.md").write_text("# Coding\n", encoding="utf-8")

    fs = LocalFilesystem()
    staging = run_build(
        tmp_path,
        fs,
        CursorEmitter(fs=fs),
        clean=True,
        emit_provenance=True,
    )
    out = (staging / "protocols" / "coding.md").read_text(encoding="utf-8")
    assert "<!-- protocol-pack-provenance:" in out
    assert "fixture.pack" in out


def test_build_generate_router_writes_protocol_pack_router(tmp_path: Path) -> None:
    (tmp_path / "protocol-pack.toml").write_text(MANIFEST, encoding="utf-8")
    (tmp_path / ".cursor" / "rules").mkdir(parents=True)
    (tmp_path / ".cursor" / "rules" / "r.mdc").write_text(
        minimal_cursor_mdc(description="r", body="x"),
        encoding="utf-8",
    )
    (tmp_path / "protocols").mkdir()
    (tmp_path / "protocols" / "p.md").write_text("# p\n", encoding="utf-8")

    fs = LocalFilesystem()
    staging = run_build(
        tmp_path,
        fs,
        CursorEmitter(fs=fs),
        clean=True,
        generate_router=True,
    )
    router = staging / ".cursor" / "rules" / "protocol-pack-router.mdc"
    assert router.is_file()
    text = router.read_text(encoding="utf-8")
    assert "generated-router" in text and "Rule-0" in text
    assert "protocols/*.md" in text
