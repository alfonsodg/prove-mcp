# Video script — prove-mcp (60-90 s, screen recording)

Record the terminal while running `make demo`.
Read or paraphrase each line; keep the full output visible.

## 0-10 s — Hook

"Agents act, but nobody can prove what they did.
prove-mcp gives every agent action a verifiable receipt."

## 10-25 s — Reason and Connect

"First the agent registers its intent with `prove_issue`,
then it connects over real MCP stdio — here are the four
tools: issue, act, verify, export."

## 25-55 s — Act and Prove

"The agent acts with `prove_act`: inputs and outputs go
into a hash-chained receipt. Then `prove_verify` replays
the chain: ok true, count two. And `prove_export` shows
the final receipt hash."

## 55-75 s — Close

"Local only, no backend, no network. Every claim in this
video is reproducible with `make demo` in the public repo."
