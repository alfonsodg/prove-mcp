"""Esqueleto del servidor MCP. Implementación en la rama de trabajo."""

import sys


def main() -> int:
    if "--demo" in sys.argv:
        print("prove-mcp demo: esqueleto OK (sin backend externo)")
        return 0
    print("prove-mcp: usa --demo por ahora")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
