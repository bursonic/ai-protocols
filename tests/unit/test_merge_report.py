from __future__ import annotations

import json
from pathlib import Path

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


def test_build_writes_merge_report_json(tmp_path: Path) -> None:
    root = tmp_path
    (root / "protocol-pack.toml").write_text(MANIFEST, encoding="utf-8")
    rules_dir = root / ".cursor" / "rules"
    rules_dir.mkdir(parents=True)
    (rules_dir / "hello.mdc").write_text(
        minimal_cursor_mdc(description="hi", body="\n"),
        encoding="utf-8",
    )
    protos = root / "protocols"
    protos.mkdir()
    (protos / "coding.md").write_text("# Coding\n", encoding="utf-8")

    report_path = root / ".protocol-pack" / "merge-report.json"
    fs = LocalFilesystem()
    emitter = CursorEmitter(fs=fs)
    run_build(root, fs, emitter, clean=True, merge_report_path=report_path)

    assert report_path.is_file()
    data = json.loads(report_path.read_text(encoding="utf-8"))
    assert data["merge_report_format"] == 1
    assert data["workspace"]["name"] == "fixture-ws"
    assert data["packages_merge_order"] == ["fixture.pack"]
    assert len(data["rules"]) == 1
    assert data["rules"][0]["rule_id"].endswith("hello.mdc")
    assert data["rules"][0]["package"] == "fixture.pack"
    assert data["skills"] == []
    assert len(data["protocols"]) == 1
    assert data["protocols"][0]["relative_name"] == "coding.md"
    assert data["protocols"][0]["composed"] is False
