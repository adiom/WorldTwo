# AGENTS.md

Guidance for agents working in this repository.

## Project status

WorldTwo is an experimental FastAPI + SQLAlchemy prototype for generating and storing fantasy worlds, NPCs, quests, and game steps in PostgreSQL. It is not a complete game engine, and generation currently uses hardcoded random choices rather than AI models.

## Ground rules

- Preserve the experimental nature of the project and existing behavior unless the task explicitly asks for changes.
- Do not invent functionality or document unimplemented features as working.
- Do not commit secrets or add credentials. Note that `database.py` and `alembic.ini` currently contain a hardcoded database URL; avoid copying it into documentation, logs, or new files.
- Do not change source code or licensing unless asked. There is no license file; do not add one without explicit instruction.
- Do not install packages, run builds, or create databases as part of documentation-only tasks.
- Avoid committing generated artifacts such as `__pycache__/*.pyc` (some are already tracked in the initial commit).
- Keep generated world content in Russian unless asked to localize it; the current strings are Russian.

## Repository structure

- `main.py` — FastAPI app; includes routers from `routes/`.
- `database.py` — SQLAlchemy engine, `SessionLocal`, `Base`, and `get_db`.
- `models.py` — `World`, `NPC`, `Quest`, `GameStep`.
- `routes/world.py` — `/generate/world`, `/worlds`, `/world/{id}`.
- `routes/npc.py` — `/generate/npc/{world_id}`, `/npc/{id}`.
- `routes/quests.py` — `/generate/quest/{world_id}`, `/quests/{world_id}`.
- `routes/game.py` — `/game/step/{world_id}`, `/game/{world_id}`.
- `alembic/` and `alembic.ini` — Alembic setup; no migration versions are checked in.

## Conventions

- Follow the existing simple style: synchronous FastAPI route handlers using `Depends(get_db)`, direct SQLAlchemy queries, and JSON columns for flexible fields.
- Routes commit and refresh newly created rows before returning them.
- Generated content is currently randomized from Python lists using the `random` module.
- Entity relationships use `world_id` foreign keys; `World` exposes `npcs` and `quests` relationships.

## Validation and checks

There are no tests, linters, type checks, or CI configured. Do not claim checks passed unless you actually ran something appropriate in the environment.

## Known limitations

- Hardcoded database URL and credentials in source/config.
- No dependency manifest (`requirements.txt` or `pyproject.toml`).
- No migration versions or schema initialization script.
- No input validation, request/response models, auth, error handling, or tests.
- Game step parameters mix query parameters and request body data.
- Lookup endpoints return `null` for missing IDs.
- Tracked `__pycache__` files are artifacts.
