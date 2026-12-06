# Repository Guidelines

## Project structure

This FastAPI prototype analyzes one earnings-call transcript per request. `app/main.py` defines the routes, owns the OpenAI client through the application lifespan, and runs the sentiment agent. Reuse the lifespan client in request handlers. Keep Pydantic request and response models and the evidence validator in `app/dto/models.py`. The validator checks each supporting quote against the submitted transcript.

## Local development

- Run `make set-up` to create `.venv` and install locked dependencies with uv. Use Python 3.13 or newer.
- On first setup, copy `.env.example` to `.env`. Set `OPENAI_API_KEY` and `OPENAI_MODEL`. Keep credentials in the ignored local file and use synthetic transcripts for public examples.
- Run `make dev` to load `.env` and start the auto-reloading server at `http://127.0.0.1:8000`.
- To exercise the Uvicorn worker configuration, export the two OpenAI variables in your shell and run `make serve WORKERS=2`.

## Coding style

Use four spaces for indentation, `snake_case` for functions and variables, and `PascalCase` for model classes. Annotate route parameters and return types so FastAPI can generate the API schema. Run `make format` to sort imports and apply Ruff formatting. Run `make lint` to check lint rules and formatting against `pyproject.toml`, which sets an 88-character line length.

## Testing

Verification is currently manual. The repository has no configured test runner or coverage threshold. With `make dev` running, execute the requests in `rest.http` using a compatible HTTP client. Check that `GET /health` returns `{"status":"ok"}`. For the sample sentiment request, check that each topic has an allowed sentiment and supporting text from the transcript. Try `{"transcript":"   "}` to verify HTTP 422 before an agent call.

## Commits and pull requests

Use Conventional Commits with the format `type(scope): description`. The scope is optional. Write a short imperative description, as in `feat(api): add topic filtering`, `fix: reject blank evidence`, or `docs: add contributor guide`. In a pull request, describe the behavior change, link any related issue, and list the checks you ran. For API changes, include a synthetic request and its expected status or response.
