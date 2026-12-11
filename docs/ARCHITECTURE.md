# ARCHITECTURE — prove-mcp

Flujo: Reason → Connect → Act → Prove.

- `prove_issue`: registra intención + plan.
- `prove_act`: ejecuta herramienta y guarda entradas/salidas con hash.
- `prove_verify`: verifica cadena de hashes y devuelve veredicto.
- `prove_export`: exporta recibo JSON firmable.

Todo local. Sin red. Fixtures sintéticas en `tests/fixtures/`.
