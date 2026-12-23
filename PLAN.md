# PLAN.md

Potential future research and development for WorldTwo. Nothing here is implemented; items are proposals, not current functionality.

## Configuration and setup

- Replace the hardcoded database URL and credentials with environment-driven configuration and document required environment variables.
- Add a dependency manifest (for example `requirements.txt` or `pyproject.toml`) with pinned versions.
- Create initial Alembic migrations for `worlds`, `npcs`, `quests`, and `game_steps`, and document the migration workflow.
- Add a `.gitignore` and remove tracked `__pycache__/*.pyc` artifacts if the project moves beyond the prototype stage.
- Add a minimal test suite and, if desired, CI checks.

## API and data model

- Introduce Pydantic request and response schemas for validation and clearer API documentation.
- Decide whether `/game/step/{world_id}` should take all fields in a JSON body rather than mixing query parameters and body data.
- Return proper HTTP 404 responses for missing worlds, NPCs, quests, and game steps.
- Validate that referenced `world_id` values exist before creating NPCs, quests, or game steps.
- Add update/delete endpoints if the project needs full CRUD management.
- Consider pagination or filtering for list endpoints once data grows.
- Review whether `GameStep` should relate to a player/session entity and whether step ordering or uniqueness per world should be enforced.

## Generation and gameplay

- Replace hardcoded random name/description lists with richer data or an AI model integration, if that remains the project goal.
- Decide on a language strategy for generated content and user-facing API text.
- Define how worlds, NPCs, and quests relate to each other in generated content (for example factions, locations, and quest dependencies).
- Develop an actual game loop that records player choices and advances game steps rather than only storing them.
- Add authentication, authorization, and multi-user/session support before exposing gameplay data publicly.

## License and project metadata

- Decide on a license and add an explicit `LICENSE` file if the project is to be shared or reused; currently none is specified.
