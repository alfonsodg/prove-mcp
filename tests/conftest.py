"""Claves de test aisladas: cada test usa su propio directorio."""

import pytest


@pytest.fixture(autouse=True)
def _isolated_keys(tmp_path, monkeypatch):
    monkeypatch.setenv("PROVE_MCP_KEYS", str(tmp_path / "keys"))
