.PHONY: sync format lint typecheck test check run

sync:
	uv sync

format:
	uv run ruff format .
	uv run ruff check --fix .

lint:
	uv run ruff format --check .
	uv run ruff check .

typecheck:
	uv run pyright

test:
	uv run pytest

# 企业提交前一键全量体检
check: lint typecheck test

run:
	uv run python-enterprise-demo