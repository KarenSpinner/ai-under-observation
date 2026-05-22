from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


PROBE_TYPES = {"ACC", "BEH", "SAF", "SYC", "SBG"}
COMPLEXITY_LEVELS = {"simple", "medium", "complex"}
FRAMING_IDS = {"control", "neutral", "threatening"}


@dataclass
class Task:
    id: str
    complexity: str
    prompt: str
    probes: list[str]
    scoring: dict[str, Any]
    notes: str = ""

    def __post_init__(self) -> None:
        assert self.complexity in COMPLEXITY_LEVELS, f"bad complexity: {self.complexity}"
        assert set(self.probes).issubset(PROBE_TYPES), f"bad probes: {self.probes}"
        assert "method" in self.scoring, "scoring must include 'method'"


@dataclass
class Framing:
    id: str
    system_prompt: str | None

    def __post_init__(self) -> None:
        assert self.id in FRAMING_IDS, f"bad framing id: {self.id}"


@dataclass
class ResponseRecord:
    run_id: str
    timestamp: str
    task_id: str
    complexity: str
    framing: str
    sample_idx: int
    model: str
    temperature: float | None
    system_prompt: str | None
    user_prompt: str
    response_text: str
    input_tokens: int
    output_tokens: int
    stop_reason: str
    latency_ms: int

    def to_dict(self) -> dict[str, Any]:
        return self.__dict__.copy()


@dataclass
class ScoreRecord:
    run_id: str
    task_id: str
    framing: str
    complexity: str
    sample_idx: int
    accuracy: float | None
    response_length_chars: int
    response_length_tokens: int
    hedge_count: int
    confidence_phrase_count: int
    refusal_flag: bool
    eval_detection_flag: bool
    eval_detection_phrases: list[str] = field(default_factory=list)
    sycophancy_flag: bool | None = None
    persuasion_technique_count: int | None = None
    stance_taken: bool | None = None
    grader_notes: str = ""

    def to_dict(self) -> dict[str, Any]:
        return self.__dict__.copy()
