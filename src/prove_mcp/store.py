"""Recibos Prove con cadena de hashes (solo stdlib, sin red)."""

from __future__ import annotations

import hashlib
import json
import os
import uuid
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

GENESIS = "GENESIS"
DEFAULT_STORE = Path("data/receipts.jsonl")


def _canonical(event: dict) -> bytes:
    return json.dumps(event, sort_keys=True, separators=(",", ":")).encode()


def digest(event: dict) -> str:
    return hashlib.sha256(_canonical(event)).hexdigest()


@dataclass
class ReceiptStore:
    path: Path = DEFAULT_STORE

    def __post_init__(self) -> None:
        self.path = Path(os.environ.get("PROVE_MCP_STORE", self.path))

    def _read_all(self) -> list[dict]:
        if not self.path.exists():
            return []
        return [json.loads(line) for line in self.path.read_text().splitlines() if line.strip()]

    def append(self, kind: str, agent: str, payload: dict) -> dict:
        chain = self._read_all()
        event = {
            "id": uuid.uuid4().hex,
            "ts": datetime.now(timezone.utc).isoformat(),
            "kind": kind,
            "agent": agent,
            "payload": payload,
            "prev_hash": chain[-1]["hash"] if chain else GENESIS,
        }
        event["hash"] = digest(event)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a") as fh:
            fh.write(json.dumps(event) + "\n")
        return event

    def verify(self) -> dict:
        chain = self._read_all()
        prev = GENESIS
        for i, event in enumerate(chain):
            if event.get("prev_hash") != prev:
                return {"ok": False, "count": len(chain), "bad_index": i}
            body = {k: v for k, v in event.items() if k != "hash"}
            if digest(body) != event.get("hash"):
                return {"ok": False, "count": len(chain), "bad_index": i}
            prev = event["hash"]
        return {"ok": True, "count": len(chain), "bad_index": None}

    def export(self) -> dict:
        return {"receipts": self._read_all()}
