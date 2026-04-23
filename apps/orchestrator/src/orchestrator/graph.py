from __future__ import annotations

from packages.schemas.src.schemas.models import PipelineStage, PipelineState


def advance_pipeline(state: PipelineState) -> PipelineState:
    """Basic stage progression outline.

    This is a minimal scaffold that models the intended pipeline order and
    preserves a mandatory HITL approval gate at TOPIC_APPROVAL.
    """
    stage_order = [
        PipelineStage.PITCH,
        PipelineStage.TOPIC_APPROVAL,
        PipelineStage.DEEP_RESEARCH,
        PipelineStage.SCRIPT,
        PipelineStage.ART_DIRECTION,
        PipelineStage.ANIMATION,
        PipelineStage.AUDIO,
        PipelineStage.EDIT,
        PipelineStage.QA,
        PipelineStage.COMPLETE,
    ]

    if state.current_stage == PipelineStage.TOPIC_APPROVAL and not state.episode.approved:
        state.notes.append("Waiting for mandatory topic approval (HITL).")
        return state

    current_index = stage_order.index(state.current_stage)
    if current_index < len(stage_order) - 1:
        state.current_stage = stage_order[current_index + 1]
        state.notes.append(f"Advanced to stage: {state.current_stage.value}")
    else:
        state.notes.append("Pipeline already complete.")

    return state


def approve_topic(state: PipelineState) -> PipelineState:
    state.episode.approved = True
    state.notes.append("Topic approved by human operator.")
    return state
