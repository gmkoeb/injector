mypy:
	uv run python -m mypy injector tests

ruff:
	uv run python -m ruff check injector tests

black:
	uv run python -m black --check injector tests

format:
	uv run python -m black injector tests
	uv run ruff check --fix

test:
	uv run pytest
	
lint: black ruff mypy