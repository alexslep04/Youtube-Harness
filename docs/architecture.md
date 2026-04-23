# Architecture (High-Level)

## Goal

Build an agent-orchestrated production harness that generates 10–15 minute “Inconceivable History” documentary videos with stylistic consistency and factual grounding.

## Core flow

1. Historian pitch generation (3–5 topics)
2. Mandatory topic approval interrupt (HITL)
3. Deep research and citation extraction
4. Script generation (includes artifact break markers)
5. Visual prompt direction against `Skills.md`
6. Anchor-frame animation workflow (A -> M -> B)
7. Narration generation and timestamping
8. FFmpeg assembly + sync + artifact inserts
9. QA + publication packaging

## Modules

- `apps/orchestrator`: pipeline state transitions and control logic
- `apps/dashboard`: HITL controls (topic approval, vault vetting, toggles)
- `packages/schemas`: shared contracts used by orchestrator and UI
- `infra/db`: PostgreSQL migrations and metadata schema

## Data entities (initial)

- `episodes`: one production run per approved topic
- `historical_reports`: deep research outputs and citations
- `artifact_vault`: source documents/media and vetting state
- `scene_assets`: generated scene metadata and file locations

## HITL strategy

- Mandatory gate at topic approval
- Optional toggles at each downstream stage for intervention
