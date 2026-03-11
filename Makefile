run:
	uv run uvicorn src.main:app --reload

migrate:
	uv run aerich migrate

upgrade:
	uv run aerich upgrade

test:
	uv run pytest tests/ -v

lint:
	uv run ruff check src/

format:
	uv run ruff format src/
