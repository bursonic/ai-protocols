from __future__ import annotations

import pytest


@pytest.fixture(autouse=True)
def isolate_xdg_cache(
    tmp_path_factory: pytest.TempPathFactory,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Keep protocol-pack git cache inside the test temp tree."""
    cache_home = tmp_path_factory.mktemp("xdg_cache")
    monkeypatch.setenv("XDG_CACHE_HOME", str(cache_home))
