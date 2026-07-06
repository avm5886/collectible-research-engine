"""Placeholder item identification interface."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re
from typing import Sequence


IGNORED_KEYWORD_PARTS = {
    "back",
    "dsc",
    "front",
    "heic",
    "image",
    "img",
    "jpeg",
    "jpg",
    "photo",
    "png",
    "scan",
}


@dataclass(frozen=True)
class IdentificationResult:
    """Structured output from item identification."""

    item_name: str
    category: str
    condition: str
    keywords: tuple[str, ...]
    confidence_score: float
    notes: str


class ItemIdentifier:
    """Identify collectible items from photos.

    This class is intentionally API-free in v0.1.0. Future AI integrations can
    replace the placeholder logic while keeping the same return contract.
    """

    def identify(self, photo_paths: Sequence[Path]) -> IdentificationResult:
        keywords = self._extract_placeholder_keywords(photo_paths)

        return IdentificationResult(
            item_name="Manual Review Required",
            category="Uncategorized",
            condition="Needs Review",
            keywords=keywords,
            confidence_score=0.0,
            notes="Placeholder identification; no AI service has been called.",
        )

    def _extract_placeholder_keywords(
        self,
        photo_paths: Sequence[Path],
    ) -> tuple[str, ...]:
        words: list[str] = []

        for path in photo_paths:
            candidates = re.findall(r"[A-Za-z0-9]+", path.stem.lower())
            for candidate in candidates:
                if candidate not in IGNORED_KEYWORD_PARTS:
                    words.append(candidate)

        unique_words = sorted(set(words))
        return tuple(unique_words[:10])
