"""Claves ed25519 por agente: una identidad, una clave (stdlib + cryptography)."""

import os
import re
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

DEFAULT_KEY_DIR = Path("data/keys")
_SAFE = re.compile(r"[^a-zA-Z0-9_-]+")


def key_dir() -> Path:
    return Path(os.environ.get("PROVE_MCP_KEYS", DEFAULT_KEY_DIR))


def _key_path(agent: str) -> Path:
    name = _SAFE.sub("_", agent) or "agent"
    return key_dir() / f"{name}.key"


def ensure_private_key(agent: str) -> Ed25519PrivateKey:
    path = _key_path(agent)
    if path.exists():
        return Ed25519PrivateKey.from_private_bytes(path.read_bytes())
    private = Ed25519PrivateKey.generate()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(private.private_bytes_raw())
    path.chmod(0o600)
    return private


def pubkey_hex(private: Ed25519PrivateKey) -> str:
    return private.public_key().public_bytes_raw().hex()


def key_exists(agent: str) -> bool:
    return _key_path(agent).exists()
