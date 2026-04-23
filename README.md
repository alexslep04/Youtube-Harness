# AI Armchair Documentary Harness (Scaffold)

Basic implementation scaffold for an autonomous documentary production pipeline focused on “Inconceivable History.”

## What this starter includes

- A minimal **orchestrator state machine** with explicit stage transitions and HITL gates.
- A lightweight **dashboard stub** (Streamlit) to represent topic approval and artifact vetting controls.
- Shared **schema models** for episodes, artifacts, scenes, and processing state.
- A starter **PostgreSQL schema** for `historical_reports`, `artifact_vault`, and `scene_assets`.
- Architecture and roadmap docs to guide iterative implementation.

## Project layout

```text
apps/
  orchestrator/
    src/orchestrator/
      graph.py
      manager.py
      main.py
  dashboard/
    app.py
packages/
  schemas/
    src/schemas/
      models.py
infra/
  db/
    migrations/
      001_init.sql
docs/
  architecture.md
  roadmap.md
Skills.md
pyproject.toml
.env.example
```

## Quick start (scaffold)

1. Create a virtual environment.
2. Install dependencies from `pyproject.toml`.
3. Run orchestrator skeleton:

```bash
python -m apps.orchestrator.src.orchestrator.main
```

4. Run dashboard stub:

```bash
streamlit run apps/dashboard/app.py
```

## Notes

- This is intentionally a **high-level executable outline**, not full production logic.
- Each agent stage is represented and can be expanded with provider integrations (Exa, Google TTS, Google VEO, FFmpeg).
