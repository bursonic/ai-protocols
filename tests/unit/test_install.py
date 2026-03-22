from __future__ import annotations

from pathlib import Path

from protocol_pack.application.install_use_case import install_staged_tree


def test_install_copies_cursor_and_protocols(tmp_path: Path) -> None:
    ws = tmp_path / "ws"
    ws.mkdir()
    staging = tmp_path / "staging"
    rules = staging / ".cursor" / "rules"
    rules.mkdir(parents=True)
    (rules / "a.mdc").write_text("x", encoding="utf-8")
    protos = staging / "protocols"
    protos.mkdir()
    (protos / "b.md").write_text("y", encoding="utf-8")

    actions = install_staged_tree(ws, staging, "cursor.protocols_root", dry_run=False)
    assert any("copy" in a for a in actions)
    assert (ws / ".cursor" / "rules" / "a.mdc").read_text(encoding="utf-8") == "x"
    assert (ws / "protocols" / "b.md").read_text(encoding="utf-8") == "y"


def test_install_dry_run_records_actions(tmp_path: Path) -> None:
    ws = tmp_path / "ws"
    ws.mkdir()
    staging = tmp_path / "staging"
    (staging / ".cursor" / "rules").mkdir(parents=True)
    (staging / ".cursor" / "rules" / "r.mdc").write_text("z", encoding="utf-8")

    install_staged_tree(ws, staging, "cursor.protocols_root", dry_run=True)
    assert not (ws / ".cursor").exists()


def test_install_link_mode_symlinks_files(tmp_path: Path) -> None:
    ws = tmp_path / "ws"
    ws.mkdir()
    staging = tmp_path / "staging"
    rules = staging / ".cursor" / "rules"
    rules.mkdir(parents=True)
    (rules / "a.mdc").write_text("x", encoding="utf-8")
    protos = staging / "protocols"
    protos.mkdir()
    (protos / "b.md").write_text("y", encoding="utf-8")

    actions = install_staged_tree(
        ws, staging, "cursor.protocols_root", dry_run=False, use_symlinks=True
    )
    assert all("symlink" in a for a in actions)
    rule_link = ws / ".cursor" / "rules" / "a.mdc"
    proto_link = ws / "protocols" / "b.md"
    assert rule_link.is_symlink() and rule_link.resolve() == (rules / "a.mdc").resolve()
    assert proto_link.is_symlink() and proto_link.resolve() == (protos / "b.md").resolve()
    assert rule_link.read_text(encoding="utf-8") == "x"
