"""Servidor MCP prove-mcp: 4 tools, transporte stdio, store local."""

from mcp.server.mcpserver import MCPServer

from prove_mcp.store import ReceiptStore

mcp = MCPServer("prove-mcp")
store = ReceiptStore()


@mcp.tool()
async def prove_issue(agent: str, intent: str, plan: str) -> dict:
    """Registra la intención y el plan del agente antes de actuar."""
    return store.append("issue", agent, {"intent": intent, "plan": plan})


@mcp.tool()
async def prove_act(agent: str, action: str, tool: str, inputs: dict, outputs: dict) -> dict:
    """Registra una acción ejecutada con sus entradas y salidas."""
    return store.append(
        "act", agent, {"action": action, "tool": tool, "inputs": inputs, "outputs": outputs}
    )


@mcp.tool()
async def prove_verify() -> dict:
    """Verifica la cadena de recibos y devuelve el veredicto."""
    return store.verify()


@mcp.tool()
async def prove_export() -> dict:
    """Exporta la cadena completa de recibos en JSON."""
    return store.export()


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
