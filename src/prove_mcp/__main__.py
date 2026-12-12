"""Punto de entrada: servidor MCP por stdio; --demo es stub hasta el issue #4."""

import sys

from prove_mcp.server import main as serve


def main() -> int:
    if "--demo" in sys.argv:
        print("prove-mcp demo: disponible tras el issue #4")
        return 0
    serve()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
