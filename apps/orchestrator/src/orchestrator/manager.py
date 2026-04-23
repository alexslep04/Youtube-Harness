from __future__ import annotations

import uuid

from packages.schemas.src.schemas.models import Episode, PipelineState


def initialize_episode(topic: str, runtime_target_minutes: int = 12) -> PipelineState:
    episode = Episode(
        id=str(uuid.uuid4()),
        topic=topic,
        runtime_target_minutes=runtime_target_minutes,
    )
    return PipelineState(episode=episode)
