# AI Chat API

A small chat backend built with **FastAPI**, **PostgreSQL** and **LiteLLM**. It was written as an educational project for the *AI for Developers* course at the AUEB Lifelong Learning Center.

You create conversations, send messages, and the LLM's answer is **streamed** back as plain text. Each conversation and its messages are stored in PostgreSQL. Every assistant message also records its token usage and cost.

## Features

- CRUD endpoints for conversations
- Streamed LLM replies (`text/plain`) on `POST /conversations/{id}/messages`
- Any provider supported by [LiteLLM](https://docs.litellm.ai/) (OpenRouter, OpenAI, Anthropic, Ollama, ...), selected through configuration
- Prompt tokens, completion tokens and cost saved per assistant message
- History sent to the model is capped (`LLM_MAX_HISTORY_MESSAGES`)
- Database migrations with Alembic, applied automatically on startup in Docker
- Docker Compose setup (API + PostgreSQL)

## Tech stack

| Area | Tool |
|---|---|
| Web framework | FastAPI |
| Database | PostgreSQL, SQLAlchemy 2, Alembic, psycopg 3 |
| LLM access | LiteLLM |
| Configuration | pydantic-settings (`.env`) |
| Packaging | uv, Python 3.14 |

## Project structure

```
app/
├── main.py            # FastAPI app, /health
├── api/               # HTTP layer: routers (v1) and dependencies
├── services/          # Business logic
├── repositories/      # Database access
├── models/            # SQLAlchemy models (Conversation, Message)
├── schemas/           # Pydantic request/response models
├── clients/llm.py     # LiteLLM wrapper: streaming, usage, cost, errors
└── core/              # Settings and database session
alembic/               # Migrations
```

A request flows through the layers in one direction: **router → service → repository / LLM client**.

## Getting started

### Prerequisites

- [Docker](https://www.docker.com/) with Docker Compose
- [uv](https://docs.astral.sh/uv/) (only if you run the app outside Docker)
- An API key for an LLM provider (the example uses [OpenRouter](https://openrouter.ai/))

### 1. Configure

```bash
cp .env.example .env
```

Edit `.env`:

| Variable | Description | Default |
|---|---|---|
| `DATABASE_URL` | SQLAlchemy URL of the database | none, required |
| `LLM_MODEL` | LiteLLM model name, e.g. `openrouter/openrouter/free` | none, required |
| `LLM_API_KEY` | API key of your provider | empty |
| `LLM_API_BASE` | Custom base URL (e.g. a local Ollama server) | not set |
| `LLM_MAX_HISTORY_MESSAGES` | Max past messages sent to the model (even number, at least 2) | `20` |

### 2a. Run everything with Docker

```bash
docker compose up -d --build
```

This starts PostgreSQL and the API. The API container runs `alembic upgrade head` and then starts the server. Inside Docker, `DATABASE_URL` is overridden to point at the `db` service, so you don't need to change it.

### 2b. Run the API locally (database in Docker)

```bash
docker compose up -d db
uv sync
uv run alembic upgrade head
uv run fastapi dev app/main.py
```

When running locally, set `DATABASE_URL` in `.env` to the database that Compose creates:

```
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/chat-tch
```

If port 5432 is already taken, start the database with `POSTGRES_PORT=5433 docker compose up -d db` and use that port in the URL.

### 3. Try it

- Interactive docs (Swagger): <http://localhost:8000/docs>
- Health check: <http://localhost:8000/health>

## API

All routes are under `/api/v1`.

| Method | Path | Description |
|---|---|---|
| `POST` | `/conversations` | Create a conversation (`{"title": "..."}`) |
| `GET` | `/conversations` | List conversations |
| `GET` | `/conversations/{id}` | Get one conversation |
| `DELETE` | `/conversations/{id}` | Delete a conversation and its messages |
| `GET` | `/conversations/{id}/messages` | List the messages of a conversation |
| `POST` | `/conversations/{id}/messages` | Send a message, get the answer **streamed** |

Errors: `404` if the conversation doesn't exist, `502` if the LLM call fails.

### Example

```bash
# Create a conversation
curl -X POST http://localhost:8000/api/v1/conversations \
  -H "Content-Type: application/json" \
  -d '{"title": "FastAPI questions"}'

# Send a message; -N turns off curl's buffering so you see the stream live
curl -N -X POST http://localhost:8000/api/v1/conversations/1/messages \
  -H "Content-Type: application/json" \
  -d '{"content": "Explain in two sentences what FastAPI is."}'

# Read the stored history, with tokens and cost
curl http://localhost:8000/api/v1/conversations/1/messages
```

## How streaming and saving work

1. The service loads the last messages of the conversation and builds the prompt (system prompt + history + new message).
2. It releases the database connection **before** calling the LLM, so a slow model doesn't hold a connection.
3. The answer is streamed to the client chunk by chunk.
4. When the stream finishes, the user message and the assistant message are saved together, with token counts and cost.

If the stream fails or the client disconnects partway through, nothing is saved for that exchange.

## Database migrations

```bash
# After changing a model, generate a migration
uv run alembic revision --autogenerate -m "describe the change"

# Apply migrations
uv run alembic upgrade head
```

## Known limitations

This is a teaching project, so it leaves out some things on purpose:

- No authentication or users
- No automated tests
- The system prompt is fixed in code (`app/services/message.py`) and is in Greek
- Endpoints are synchronous (they run in FastAPI's threadpool)
