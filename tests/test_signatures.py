"""Firmas ed25519: identidad firmada, rotación y falsificación."""

import json

from prove_mcp.store import ReceiptStore, digest


def _store(tmp_path):
    return ReceiptStore(path=tmp_path / "receipts.jsonl")


def test_recibo_firmado_con_clave_del_agente(tmp_path):
    event = _store(tmp_path).append("issue", "agente-1", {"intent": "x", "plan": "y"})
    assert len(event["agent_pubkey"]) == 64
    assert len(event["signature"]) == 128


def test_mismo_agente_reusa_su_clave(tmp_path):
    store = _store(tmp_path)
    first = store.append("issue", "agente-1", {"intent": "x", "plan": "y"})
    second = store.append("act", "agente-1", {"a": "b", "t": "c", "i": {}, "o": {}})
    assert first["agent_pubkey"] == second["agent_pubkey"]
    assert store.verify()["ok"] is True


def test_rotacion_de_clave_invalida_la_cadena(tmp_path, monkeypatch):
    store = _store(tmp_path)
    store.append("issue", "agente-1", {"intent": "x", "plan": "y"})
    monkeypatch.setenv("PROVE_MCP_KEYS", str(tmp_path / "otras"))
    ReceiptStore(path=tmp_path / "receipts.jsonl").append(
        "act", "agente-1", {"a": "b", "t": "c", "i": {}, "o": {}}
    )
    verdict = store.verify()
    assert verdict["ok"] is False
    assert verdict["reason"] == "key_mismatch"


def test_firma_falsificada_se_detecta(tmp_path):
    path = tmp_path / "receipts.jsonl"
    store = _store(tmp_path)
    store.append("issue", "agente-1", {"intent": "x", "plan": "y"})
    event = json.loads(path.read_text().splitlines()[0])
    event["signature"] = "00" * 64
    body = {k: v for k, v in event.items() if k != "hash"}
    event["hash"] = digest(body)
    path.write_text(json.dumps(event) + "\n")
    verdict = store.verify()
    assert verdict["ok"] is False
    assert verdict["reason"] == "bad_signature"
