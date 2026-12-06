.DEFAULT_GOAL := set-up

HOST ?= 127.0.0.1
PORT ?= 8000
WORKERS ?= 2

.PHONY: set-up dev serve lint format

set-up:
	uv sync --locked
	@printf '\nEnvironment ready: .venv/bin/python\n'
	@printf 'Activate in your current terminal: source .venv/bin/activate\n'

dev:
	uv run --env-file .env fastapi dev app/main.py

serve:
	HOST="$(HOST)" PORT="$(PORT)" WORKERS="$(WORKERS)" uv run python -m app.main

lint:
	uv run ruff check .
	uv run ruff format --check .

format:
	uv run ruff check --select I --fix .
	uv run ruff format .
