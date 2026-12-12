"""Recibos firmados con cadena de hashes (solo stdlib + cryptography, sin red)."""

from __future__ import annotations

import hashlib
import json
import os
import uuid
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from prove_mcp.keys import ensure_private_key, pubkey_hex

GENESIS = "GENESIS"
DEFAULT_STORE = Path("data/receipts.jsonl")


def _canonical(event: dict) -> bytes:
    return json.dumps(event, sort_keys=True, separators=(",", ":")).encode()


def digest(event: dict) -> str:
    return hashlib.sha256(_canonical(event)).hexdigest()


def _body_for_signature(event: dict) -> dict:
    return {k: v for k, v in event.items() if k not in ("hash", "signature")}


@dataclass
class ReceiptStore:
    path: Path = DEFAULT_STORE

    def __post_init__(self) -> None:
        self.path = Path(os.environ.get("PROVE_MCP_STORE", self.path))

    def _read_all(self) -> list[dict]:
        if not self.path.exists():
            return []
        lines = self.path.read_text().splitlines()
        return [json.loads(line) for line in lines if line.strip()]

    def append(self, kind: str, agent: str, payload: dict) -> dict:
        chain = self._read_all()
        private = ensure_private_key(agent)
        event = {
            "id": uuid.uuid4().hex,
            "ts": datetime.now(timezone.utc).isoformat(),
            "kind": kind,
            "agent": agent,
            "agent_pubkey": pubkey_hex(private),
            "payload": payload,
            "prev_hash": chain[-1]["hash"] if chain else GENESIS,
        }
        event["signature"] = private.sign(_canonical(_body_for_signature(event))).hex()
        event["hash"] = digest({k: v for k, v in event.items() if k != "hash"})
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a") as fh:
            fh.write(json.dumps(event) + "\n")
        return event

    def verify(self) -> dict:
        chain = self._read_all()
        seen_keys: dict[str, str] = {}
        prev = GENESIS
        for i, event in enumerate(chain):
            bad = self._check_link(event, prev, seen_keys)
            if bad is not None:
                return {"ok": False, "count": len(chain), "bad_index": i, "reason": bad}
            prev = event["hash"]
            seen_keys[event["agent"]] = event["agent_pubkey"]
        return {"ok": True, "count": len(chain), "bad_index": None}

    def _check_link(self, event: dict, prev: str, seen_keys: dict) -> str | None:
        if event.get("prev_hash") != prev:
            return "chain_break"
        body = {k: v for k, v in event.items() if k != "hash"}
        if digest(body) != event.get("hash"):
            return "hash_mismatch"
        agent, pubkey = event.get("agent"), event.get("agent_pubkey")
        if not agent or not pubkey:
            return "missing_identity"
        if agent in seen_keys and seen_keys[agent] != pubkey:
            return "key_mismatch"
        try:
            Ed25519PublicKey.from_public_bytes(bytes.fromhex(pubkey)).verify(
                bytes.fromhex(event["signature"]), _canonical(_body_for_signature(event))
            )
        except (InvalidSignature, ValueError, KeyError, TypeError):
            return "bad_signature"
        return None

    def export(self) -> dict:
        return {"receipts": self._read_all()}
