CONFIG ?= config.json

# On 42 machines, keep uv files in goinfre to save session space.
GOINFRE ?= /goinfre/$(USER)
ifneq ($(wildcard $(GOINFRE)),)
export UV_CACHE_DIR := $(GOINFRE)/uv-cache
export UV_PROJECT_ENVIRONMENT := $(GOINFRE)/venvs/pac_man
endif

.PHONY: install run debug clean lint lint-strict

install:
	uv sync

run:
	uv run python pac-man.py $(CONFIG)

debug:
	uv run python -m pdb pac-man.py $(CONFIG)

clean:
	rm -rf build dist *.egg-info .mypy_cache .pytest_cache .ruff_cache
	find . -type d -name __pycache__ -exec rm -rf {} +

lint:
	uv run flake8 .
	uv run mypy . --warn-return-any --warn-unused-ignores \
		--ignore-missing-imports --disallow-untyped-defs \
		--check-untyped-defs

lint-strict:
	uv run flake8 .
	uv run mypy . --strict
