run:
	uv run uvicorn src.main:app --reload

migrate:
	uv run aerich migrate

upgrade:
	uv run aerich upgrade

lint:
	uv run ruff check src/

format:
	uv run ruff format src/
