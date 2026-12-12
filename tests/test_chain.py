"""Cadena Prove: encadenado, verificación y detección de manipulación."""

import json

from prove_mcp.store import GENESIS, ReceiptStore


def _store(tmp_path):
    return ReceiptStore(path=tmp_path / "receipts.jsonl")


def test_genesis_y_encadenado(tmp_path):
    store = _store(tmp_path)
    first = store.append("issue", "demo-agent", {"intent": "auditar", "plan": "leer"})
    assert first["prev_hash"] == GENESIS
    second = store.append(
        "act", "demo-agent", {"action": "leer", "tool": "read", "inputs": {}, "outputs": {}}
    )
    assert second["prev_hash"] == first["hash"]
    assert store.verify() == {"ok": True, "count": 2, "bad_index": None}


def test_detecta_manipulacion(tmp_path):
    store = _store(tmp_path)
    store.append("issue", "demo-agent", {"intent": "x", "plan": "y"})
    lines = (tmp_path / "receipts.jsonl").read_text().splitlines()
    event = json.loads(lines[0])
    event["payload"]["intent"] = "z"
    (tmp_path / "receipts.jsonl").write_text(json.dumps(event) + "\n")
    assert store.verify()["ok"] is False


def test_export_devuelve_cadena(tmp_path):
    store = _store(tmp_path)
    store.append("issue", "demo-agent", {"intent": "x", "plan": "y"})
    exported = store.export()
    assert len(exported["receipts"]) == 1
    assert exported["receipts"][0]["kind"] == "issue"
