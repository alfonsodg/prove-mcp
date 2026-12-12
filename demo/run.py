"""Demo E2E: Reason -> Connect -> Act -> Prove contra el servidor por stdio."""

import asyncio
import json
import os
import shutil
from pathlib import Path

STORE = Path("demo/data/receipts.jsonl")

os.environ["PROVE_MCP_STORE"] = str(STORE)

from mcp import ClientSession, StdioServerParameters  # noqa: E402
from mcp.client.stdio import stdio_client  # noqa: E402


def say(step: str, detail: str) -> None:
    print(f"[{step}] {detail}", flush=True)


async def main() -> int:
    shutil.rmtree("demo/data", ignore_errors=True)
    params = StdioServerParameters(
        command="uv", args=["run", "python", "-m", "prove_mcp"], env=dict(os.environ)
    )
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = sorted(t.name for t in (await session.list_tools()).tools)
            say("CONNECT", f"tools via MCP stdio: {', '.join(tools)}")

            say("REASON", "agent=demo-agent intent=revisar ventas plan=resumir CSV")
            await session.call_tool(
                "prove_issue",
                {"agent": "demo-agent", "intent": "revisar ventas", "plan": "resumir CSV"},
            )

            say("ACT", "action=resumir tool=read outputs=2 filas")
            await session.call_tool(
                "prove_act",
                {
                    "agent": "demo-agent",
                    "action": "resumir",
                    "tool": "read",
                    "inputs": {"file": "ventas.csv"},
                    "outputs": {"filas": 2, "total": 1500},
                },
            )

            verdict = await session.call_tool("prove_verify", {})
            body = json.loads(verdict.content[0].text)
            say("PROVE", f"verify ok={body['ok']} count={body['count']}")
            if not body["ok"]:
                return 1

            exported = await session.call_tool("prove_export", {})
            chain = json.loads(exported.content[0].text)["receipts"]
            last = chain[-1]
            say("PROVE", f"firmante {last['agent']} pubkey={last['agent_pubkey'][:16]}...")
            say("PROVE", f"recibo final hash={last['hash'][:16]}...")
    return 0


raise SystemExit(asyncio.run(main()))
