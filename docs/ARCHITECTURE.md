# ARCHITECTURE — prove-mcp

Flujo: Reason → Connect → Act → Prove.

- `prove_issue`: registra intención + plan.
- `prove_act`: ejecuta herramienta y guarda entradas/salidas con hash.
- `prove_verify`: verifica cadena, firma y clave única
  por agente; devuelve el veredicto con el motivo.
- `prove_export`: exporta recibo JSON firmado.

Cada agente tiene una clave ed25519 local (`data/keys/`);
cada recibo lleva su `agent_pubkey` y su firma.
Todo local. Sin red. Fixtures sintéticas en `tests/`.
