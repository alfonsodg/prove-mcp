.PHONY: lint test build demo

lint:
	uv run ruff check .
	uv run ruff format --check .

test:
	uv run pytest -q

build:
	uv build

demo:
	uv run python -m prove_mcp --demo
