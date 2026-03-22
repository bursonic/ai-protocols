from __future__ import annotations

from pathlib import Path

from typer.testing import CliRunner


def test_init_creates_manifest_and_gitignore(tmp_path: Path) -> None:
    runner = CliRunner()
    app = __import__("protocol_pack.cli.main", fromlist=["app"]).app
    result = runner.invoke(app, ["init", "--workspace", str(tmp_path)])
    assert result.exit_code == 0, result.stdout + result.stderr

    manifest = tmp_path / "protocol-pack.toml"
    assert manifest.is_file()
    text = manifest.read_text(encoding="utf-8")
    assert "[workspace]" in text
    assert "layout_profile" in text

    gi = tmp_path / ".gitignore"
    assert gi.is_file()
    assert ".protocol-pack/" in gi.read_text(encoding="utf-8")


def test_init_profile_cursor_subtree(tmp_path: Path) -> None:
    runner = CliRunner()
    app = __import__("protocol_pack.cli.main", fromlist=["app"]).app
    result = runner.invoke(
        app,
        [
            "init",
            "--workspace",
            str(tmp_path),
            "--profile",
            "cursor.cursor_subtree",
        ],
    )
    assert result.exit_code == 0, result.stdout + result.stderr
    text = (tmp_path / "protocol-pack.toml").read_text(encoding="utf-8")
    assert 'layout_profile = "cursor.cursor_subtree"' in text


def test_init_rejects_unknown_profile(tmp_path: Path) -> None:
    runner = CliRunner()
    app = __import__("protocol_pack.cli.main", fromlist=["app"]).app
    result = runner.invoke(
        app,
        ["init", "--workspace", str(tmp_path), "--profile", "nope.bad"],
    )
    assert result.exit_code == 1
