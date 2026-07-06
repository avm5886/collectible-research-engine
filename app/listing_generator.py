"""Listing draft generation."""

from __future__ import annotations

from dataclasses import dataclass

from app.item_identifier import IdentificationResult
from app.market_research import MarketResearchResult


@dataclass(frozen=True)
class ListingDraft:
    """Draft listing fields for human review."""

    suggested_title: str
    suggested_description: str
    estimated_shipping_method: str


class ListingGenerator:
    """Generate marketplace listing drafts from research results."""

    def generate(
        self,
        identification: IdentificationResult,
        market_research: MarketResearchResult,
    ) -> ListingDraft:
        keyword_text = " ".join(identification.keywords)
        title_parts = [identification.item_name]

        if keyword_text:
            title_parts.append(keyword_text.title())

        title_parts.append("Review Required")

        return ListingDraft(
            suggested_title=" - ".join(title_parts),
            suggested_description=(
                "Placeholder draft. Review the photos, identify the item, "
                "confirm condition, research sold listings, and replace this "
                "text before publishing."
            ),
            estimated_shipping_method="Needs Review",
        )
