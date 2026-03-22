from __future__ import annotations

from pathlib import Path

import pytest

from protocol_pack.application.build_pipeline import run_build
from protocol_pack.composer.protocols_merge import compose_protocol_tree
from protocol_pack.domain.models import BuiltTree, WorkspaceConfig
from protocol_pack.exceptions import CompositionError
from protocol_pack.infrastructure.fs_local import LocalFilesystem
from protocol_pack.targets.cursor.emitter import CursorEmitter

MANIFEST_WITH_ABSTRACT = """[workspace]
name = "fixture-ws"
layout_profile = "cursor.protocols_root"
target = "cursor"

[package]
name = "fixture.pack"
version = "0.0.1"

[provides]
rules = []
concrete_sources = ["protocols/*.md"]
abstract = ["protocols/abstract/*.md"]
"""


def test_compose_append_section_from_abstract(tmp_path: Path) -> None:
    (tmp_path / "protocol-pack.toml").write_text(MANIFEST_WITH_ABSTRACT, encoding="utf-8")
    abs_dir = tmp_path / "protocols" / "abstract"
    abs_dir.mkdir(parents=True)
    (abs_dir / "base.md").write_text(
        "---\ntitle: Base Contract\n---\n"
        "<!-- protocol-pack-section: purpose -->\n"
        "\n"
        "From abstract.\n",
        encoding="utf-8",
    )
    (tmp_path / "protocols" / "coding.md").write_text(
        "---\ntitle: Coding\nextends: abstract/base.md\n"
        "section_merge:\n"
        "  purpose: append\n"
        "---\n"
        "<!-- protocol-pack-section: purpose -->\n"
        "\n"
        "From concrete.\n",
        encoding="utf-8",
    )

    fs = LocalFilesystem()
    emitter = CursorEmitter(fs=fs)
    staging = run_build(tmp_path, fs, emitter, clean=True)
    out = (staging / "protocols" / "coding.md").read_text(encoding="utf-8")
    assert "From abstract." in out
    assert "From concrete." in out
    assert "extends:" not in out
    assert "section_merge:" not in out


def test_compose_conflict_without_section_merge_raises(tmp_path: Path) -> None:
    (tmp_path / "protocol-pack.toml").write_text(MANIFEST_WITH_ABSTRACT, encoding="utf-8")
    abs_dir = tmp_path / "protocols" / "abstract"
    abs_dir.mkdir(parents=True)
    (abs_dir / "base.md").write_text(
        "---\n---\n<!-- protocol-pack-section: steps -->\n\nAbstract steps.\n",
        encoding="utf-8",
    )
    (tmp_path / "protocols" / "coding.md").write_text(
        "---\nextends: abstract/base.md\n---\n"
        "<!-- protocol-pack-section: steps -->\n"
        "\n"
        "Concrete steps.\n",
        encoding="utf-8",
    )

    fs = LocalFilesystem()
    emitter = CursorEmitter(fs=fs)
    with pytest.raises(CompositionError) as ei:
        run_build(tmp_path, fs, emitter, clean=True)
    assert "steps" in str(ei.value).lower()


def test_compose_matches_golden_fixture(tmp_path: Path) -> None:
    golden = (
        Path(__file__).resolve().parent.parent
        / "fixtures"
        / "golden"
        / "compose_extend_expected.md"
    )
    expected = golden.read_text(encoding="utf-8").replace("\r\n", "\n")

    (tmp_path / "protocol-pack.toml").write_text(MANIFEST_WITH_ABSTRACT, encoding="utf-8")
    abs_dir = tmp_path / "protocols" / "abstract"
    abs_dir.mkdir(parents=True)
    (abs_dir / "base.md").write_text(
        "---\ntitle: Base\n---\n"
        "<!-- protocol-pack-section: purpose -->\n"
        "\n"
        "Alpha.\n"
        "<!-- protocol-pack-section: verifier -->\n"
        "\n"
        "Check A.\n",
        encoding="utf-8",
    )
    (tmp_path / "protocols" / "leaf.md").write_text(
        "---\ntitle: Leaf\nextends: base.md\n"
        "section_merge:\n"
        "  purpose: append\n"
        "---\n"
        "<!-- protocol-pack-section: purpose -->\n"
        "\n"
        "Beta.\n",
        encoding="utf-8",
    )

    fs = LocalFilesystem()
    emitter = CursorEmitter(fs=fs)
    staging = run_build(tmp_path, fs, emitter, clean=True)
    actual = (staging / "protocols" / "leaf.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    assert actual.rstrip() + "\n" == expected.rstrip() + "\n"


def test_compose_protocol_tree_no_protocols_is_noop() -> None:
    tree = BuiltTree(workspace=WorkspaceConfig(name="x"), protocol_sources=())
    fs = LocalFilesystem()
    assert compose_protocol_tree(tree, fs) is tree


def test_install_skips_protocols_abstract_subtree(tmp_path: Path) -> None:
    from protocol_pack.application.install_use_case import install_staged_tree

    ws = tmp_path / "ws"
    ws.mkdir()
    staging = tmp_path / "staging"
    proto = staging / "protocols"
    (proto / "abstract").mkdir(parents=True)
    (proto / "visible.md").write_text("ok", encoding="utf-8")
    (proto / "abstract" / "hidden.md").write_text("no", encoding="utf-8")

    install_staged_tree(ws, staging, "cursor.protocols_root", dry_run=False)
    assert (ws / "protocols" / "visible.md").read_text(encoding="utf-8") == "ok"
    assert not (ws / "protocols" / "abstract").exists()
