# LabLab submission copy — prove-mcp (paste, do not invent)

## Title

prove-mcp — verifiable receipts for AI agent actions

## One-liner

An MCP server that turns every agent action into a
hash-chained, verifiable receipt (Reason to Prove).

## Track

02 — Tools & Toolkits for AI Agents.

## Tech

Python 3.14, MCP Python SDK 2.3.0, stdio transport.
No network, no production backend, local synthetic data.

## Architecture

The agent calls `prove_issue` (intent and plan), acts,
then calls `prove_act` (action, tool, inputs, outputs).
Each receipt links to the previous SHA-256 hash.
`prove_verify` replays the chain and returns the verdict;
`prove_export` returns the full chain as JSON.

## Use case

Give any MCP-capable agent (Claude Code, Cursor, Codex)
tamper-evident proof of what it did — for audits,
incident review, and compliance — without trusting chat logs.

## Demo

Run `make demo`: a client drives the server over real MCP
stdio through Reason, Connect, Act, Prove and prints a
green `verify ok=True` plus the final receipt hash.

## Repo

`https://github.com/alfonsodg/prove-mcp` (public).

## Checklist

- [x] Public repo with code, tests, and demo.
- [x] Project page copy (this file).
- [x] Cover image (`docs/assets/cover.jpg`).
- [x] Video script (`docs/VIDEO_SCRIPT.md`).
- [ ] Recorded video (user, before 13 Dic 17:00 CET).
- [ ] Submit on the LabLab page (user, same deadline).
