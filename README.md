# Sentiment Analysis AI

A learning and research prototype for topic-level sentiment analysis of company earnings-call transcripts, built incrementally with FastAPI and the OpenAI Agents SDK.

The goal is to understand how to implement, inspect, and evaluate an AI backend—not just produce a working demo. Development follows small exercises, with the implementation written by the learner and supported by design guidance and code review.

## Current status

The FastAPI foundation includes a development server, a typed health endpoint, and generated API documentation. There is no sentiment analysis endpoint or agent implementation yet. The OpenAI Agents SDK has not been added.

## Planned scope

- Accept one earnings-call transcript per analysis request.
- Extract topics and classify sentiment as positive, neutral, or negative.
- Return supporting passages that can be verified against the original transcript.
- Inspect agent execution through traces and evaluate results against a small labelled dataset.

Historical comparisons, persistent storage, durable background jobs, and a frontend are outside the initial scope. This prototype analyzes language in transcripts; its output is not an investment recommendation.

## Learning milestones

1. **FastAPI foundation:** run a health endpoint, then learn typed request and response models, input validation, and error handling.
2. **Agent execution:** introduce the OpenAI Agents SDK, structured output, instructions, execution limits, and async model calls.
3. **Evidence and tools:** validate citations against source text and introduce tools where they serve a concrete purpose.
4. **Reliability and evaluation:** explore timeouts, bounded retries, tracing, and a small labelled evaluation dataset.

Each milestone should explain its design choices, demonstrate its behavior, and identify shortcuts that would need revisiting for a deployed service.

## Local setup

Prerequisites: [uv](https://docs.astral.sh/uv/) and Make. The project requires Python 3.13 or newer; uv can install a compatible interpreter when needed.

From the repository root, create `.venv` and install the dependencies recorded in the lockfile:

```bash
make set-up
source .venv/bin/activate
```

Verify that FastAPI is available in the project environment:

```bash
python -c "import sys, fastapi; print(sys.executable); print(fastapi.__version__)"
```

The interpreter should resolve to `.venv/bin/python` inside this repository. Make runs commands in a child process, so it cannot activate the environment in your existing terminal; `source` performs that step in your current shell. Run `deactivate` to leave the environment.

You can also use `uv run python ...` without activating the environment manually.

`make set-up` runs `uv sync --locked`: it installs the recorded dependency versions and fails if the lockfile needs updating. When intentionally adding a dependency, use `uv add <package>` and commit both `pyproject.toml` and `uv.lock`.

No OpenAI API key is needed for the foundation milestone.

## Run the development server

From the repository root:

```bash
make dev
```

This runs `uv run fastapi dev app/main.py`, using the project environment and enabling automatic reload when source files change. Stop the server with Ctrl+C. This command is intended for local development.

To run the application's Python entry point with two Uvicorn workers and no automatic reload:

```bash
make serve
```

This runs `uv run python -m app.main`, passing `HOST`, `PORT`, and `WORKERS` as environment variables. Running the module this way executes its `if __name__ == "__main__":` block, which calls `uvicorn.run(...)`. Using `-m` from the repository root keeps the `app` package importable by the worker processes.

In `app.main:app`, `app.main` is the Python module (`app/main.py`) and the part after the colon is the `app` object defined inside it. The import string lets Uvicorn load the application in separate workers. The main guard prevents those imports from starting another server.

The `serve` target accepts overrides, for example `make serve PORT=8001 WORKERS=1`. Defaults are `HOST=127.0.0.1`, `PORT=8000`, and `WORKERS=2`. Each worker has its own memory and application instance. Both `make dev` and `make serve` use port 8000 by default, so run one at a time or use a different port. Stop Uvicorn with Ctrl+C; restart it after code changes.

FastAPI handles routing and validation; Uvicorn is the ASGI server that receives HTTP requests and invokes the application. Both `fastapi dev` and the production-oriented `fastapi run` command use Uvicorn underneath. Starting Uvicorn programmatically keeps server configuration in Python; it does not inherently improve performance over equivalent CLI settings. The CLI also supports multiple workers. Import-based CLI startup does not execute this module's main guard, so its worker settings must be passed to the CLI separately.

- Server: <http://127.0.0.1:8000>
- Interactive API documentation: <http://127.0.0.1:8000/docs>
- OpenAPI schema: <http://127.0.0.1:8000/openapi.json>

Check the health endpoint from another terminal:

```bash
curl --fail http://127.0.0.1:8000/health
```

Expected response, with HTTP 200:

```json
{"status":"ok"}
```

This is a liveness endpoint: it confirms that the API can handle a request. It does not check OpenAI credentials or any external dependencies. There is no route at `/`; use `/health` or `/docs`.

## How the foundation works

- `app/__init__.py` marks `app` as a Python package.
- `app/main.py` creates the FastAPI application and registers its routes.
- `@app.get("/health")` connects an HTTP GET request to the `health` function.
- `HealthResponse` defines the response shape; FastAPI uses the return annotation for response validation, serialization, and OpenAPI documentation.
- `async def` defines a coroutine. This health handler does no I/O and needs no `await`; later handlers can await compatible asynchronous model calls. Declaring a function async does not make blocking operations non-blocking.

The first endpoint and its model stay together while the application is small. Separate routers and schema modules can be introduced as the analysis feature grows.

## Code quality

Ruff is installed as a development dependency by `make set-up`. Its configuration lives in `pyproject.toml` and targets Python 3.13.

```bash
make lint
```

Checks Python code for lint violations and formatting differences without changing files. Enabled rules cover basic style errors (`E4`, `E7`, `E9`), unused imports and undefined names (`F`), import sorting (`I`), modern Python syntax (`UP`), and common bug-prone patterns (`B`). Ruff is not a type checker and does not replace runtime input validation or behavior tests.

```bash
make format
```

Sorts imports and formats Python files in place. Other lint findings remain for review; this command does not automatically apply every lint fix. Run `make lint` afterward to verify the result.

## Repository files

- `pyproject.toml`: project metadata, Python requirements, and declared dependencies.
- `uv.lock`: resolved dependency versions for reproducible installs.
- `.gitignore`: exclusions for local environments, caches, and secrets.
- `Makefile`: environment setup and development server commands.
- `app/`: FastAPI application package, starting with the health endpoint.

## Data and configuration

Keep credentials in local environment variables or an ignored `.env` file. Any committed `.env.example` should contain placeholders only.

Use synthetic transcripts or material that can legally be redistributed for committed examples and evaluation fixtures. Keep private interview transcripts and other confidential source material outside the repository.

## License

An open-source license has not been selected yet. Add a `LICENSE` file before publishing this as an open-source project.
