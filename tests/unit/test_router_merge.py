from __future__ import annotations

from protocol_pack.targets.cursor.router_rule import merge_generated_router_into_mdc


def test_merge_router_inserts_block_once() -> None:
    base = "---\ndescription: x\ntitle: Rule-0\nalwaysApply: true\n---\n\n# Local\n"
    out = merge_generated_router_into_mdc(base, "cursor.protocols_root")
    assert "protocol-pack:router-merge-start" in out
    assert "protocol-pack:router-merge-end" in out
    assert "# Local" in out
    assert "Protocol-first workflow" in out


def test_merge_router_replaces_existing_block() -> None:
    base = (
        "---\ndescription: x\ntitle: Rule-0\nalwaysApply: true\n---\n\n"
        "<!-- protocol-pack:router-merge-start -->\n"
        "old\n"
        "<!-- protocol-pack:router-merge-end -->\n"
    )
    out = merge_generated_router_into_mdc(base, "cursor.cursor_subtree")
    assert out.count("protocol-pack:router-merge-start") == 1
    assert "old" not in out
    assert ".cursor/protocols/*.md" in out
