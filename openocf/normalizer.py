"""Core normalizer engine."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel


class Normalizer:
    """Stateless OCSF normalizer driven by declarative YAML mappings."""

    def __init__(self, source: str = "sentinelone") -> None:
        self.source = source
        # TODO: load YAML mappings for the given source

    def normalize(self, raw_event: dict[str, Any]) -> BaseModel:
        """Normalize a single raw event into a validated OCSF model.

        Args:
            raw_event: Raw vendor event as a dictionary.

        Returns:
            Validated OCSF event (Pydantic model).
        """
        # TODO: implement detection + mapping + validation
        raise NotImplementedError("Normalization engine not yet implemented")

    def normalize_many(self, raw_events: list[dict[str, Any]]) -> list[BaseModel]:
        """Normalize a list of raw events."""
        return [self.normalize(event) for event in raw_events]
