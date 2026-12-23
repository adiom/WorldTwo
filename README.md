# WorldTwo

![Status](https://img.shields.io/badge/status-experimental%20prototype-orange)
![Tests](https://img.shields.io/badge/tests-none-lightgrey)
![Python](https://img.shields.io/badge/Python-FastAPI%20%2B%20SQLAlchemy-blue)
![License](https://img.shields.io/badge/license-not%20specified-lightgrey)

WorldTwo is an early-stage FastAPI backend prototype for an AI-dungeon-style game world. It stores generated worlds, NPCs, quests, and game steps in a PostgreSQL database and exposes a small CRUD-style HTTP API.

The current project is a stub/prototype, not a finished game engine. Generation is local and random: it selects from short hardcoded Russian-language lists and does not call an AI model.

## Current functionality

All endpoints are defined in `routes/` and registered in `main.py`.

| Method | Path | Behavior |
| --- | --- | --- |
| `POST` | `/generate/world` | Creates and stores a world with a random name and climate plus a fixed description and faction list. |
| `GET` | `/worlds` | Returns all stored worlds. |
| `GET` | `/world/{id}` | Returns the world with the given ID, or `null` if none matches. |
| `POST` | `/generate/npc/{world_id}` | Creates and stores an NPC for a world with random name, role, personality, and strength (1–10). |
| `GET` | `/npc/{id}` | Returns the NPC with the given ID, or `null` if none matches. |
| `POST` | `/generate/quest/{world_id}` | Creates and stores a quest for a world with a random title and fixed description. |
| `GET` | `/quests/{world_id}` | Returns all quests for the given world. |
| `POST` | `/game/step/{world_id}` | Stores a game step from query parameters (`step_number`, `event_description`) and request data (`choices`). |
| `GET` | `/game/{world_id}` | Returns all stored game steps for the given world. |

## Data model

`models.py` defines four SQLAlchemy models:

- `World` — name, description, JSON `data` (climate and factions in the current generator), with NPC and quest relationships.
- `NPC` — name, role, JSON `data` (personality and strength), and `world_id`.
- `Quest` — title, description, status (defaults to `"available"`), and `world_id`.
- `GameStep` — `world_id`, step number, event description, and JSON choices.

## Setup

Prerequisites are not pinned in the repository: there is no `requirements.txt`, `pyproject.toml`, or lockfile. Based on the imports, the code expects Python with FastAPI, SQLAlchemy, psycopg (PostgreSQL driver), Alembic, and an ASGI server such as Uvicorn.

1. Provide a running PostgreSQL database.
2. Configure the database connection. `database.py` and `alembic.ini` currently contain a hardcoded local PostgreSQL URL; replace it with your own connection settings and avoid committing credentials.
3. Create the database tables. `models.py` defines them, and Alembic is configured in `alembic.ini`/`alembic/env.py`, but the repository contains no migration versions and no table-creation script. You will need to create the schema (for example with Alembic revisions or SQLAlchemy metadata) before using the endpoints.
4. Start the API from the repository root, for example with `uvicorn main:app --reload` (the README cannot verify a start command because none is checked in).
5. Open the interactive FastAPI docs at `/docs` to try the endpoints.

No tests, CI, Docker setup, frontend, or deployment configuration are present.

## Limitations and caveats

- Very early prototype: only generation, storage, and retrieval endpoints exist; there is no gameplay loop, AI/NLP integration, authentication, authorization, or frontend.
- Game content and generated text are hardcoded in Russian.
- Database credentials appear in tracked source files; do not reuse them, and treat them as exposed. Environment-based configuration is not implemented.
- `choices` in `POST /game/step/{world_id}` is taken from request data, while `step_number` and `event_description` are expected as query parameters; no request schemas or response models validate the input.
- Lookup endpoints return `null` rather than a structured 404 response for missing records.
- No database error handling, pagination, filtering, or foreign-key validation is implemented in the routes.
- The repository tracks compiled `__pycache__/*.pyc` files, which are build artifacts rather than source.
- The repository has a single commit (`1st`) and no license file; no license is specified.

## Repository layout

```
main.py              FastAPI app and router registration
database.py          SQLAlchemy engine, session factory, Base, get_db
models.py            World, NPC, Quest, GameStep models
routes/world.py      World generation and lookup
routes/npc.py        NPC generation and lookup
routes/quests.py     Quest generation and listing
routes/game.py       Game step storage and listing
alembic/             Generic Alembic environment (no migrations)
alembic.ini          Alembic configuration
```

See `PLAN.md` for potential future research and development, and `AGENTS.md` for repository conventions.
