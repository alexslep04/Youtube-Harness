from __future__ import annotations

from enum import Enum
from typing import List, Optional

from pydantic import BaseModel, Field


class PipelineStage(str, Enum):
    PITCH = "pitch"
    TOPIC_APPROVAL = "topic_approval"
    DEEP_RESEARCH = "deep_research"
    SCRIPT = "script"
    ART_DIRECTION = "art_direction"
    ANIMATION = "animation"
    AUDIO = "audio"
    EDIT = "edit"
    QA = "qa"
    COMPLETE = "complete"


class Artifact(BaseModel):
    id: str
    title: str
    source_url: str
    vetted: bool = False
    rights_status: str = "unknown"


class SceneAsset(BaseModel):
    id: str
    episode_id: str
    scene_index: int
    prompt_a: Optional[str] = None
    prompt_b: Optional[str] = None
    prompt_m: Optional[str] = None
    clip_path: Optional[str] = None


class Episode(BaseModel):
    id: str
    topic: str
    approved: bool = False
    runtime_target_minutes: int = 12
    script_text: Optional[str] = None
    artifacts: List[Artifact] = Field(default_factory=list)


class PipelineState(BaseModel):
    episode: Episode
    current_stage: PipelineStage = PipelineStage.PITCH
    hitl_required: bool = True
    notes: List[str] = Field(default_factory=list)
