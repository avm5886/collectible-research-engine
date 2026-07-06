"""Placeholder market research interface."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from app.item_identifier import IdentificationResult


@dataclass(frozen=True)
class MarketResearchResult:
    """Structured output from value and fee research."""

    expected_sale_price: Decimal
    expected_shipping_cost: Decimal
    estimated_marketplace_fees: Decimal
    confidence_score: float
    notes: str


class MarketResearchService:
    """Estimate resale value and costs for an identified item.

    Version 1 avoids paid APIs and network calls. Later versions can add eBay,
    TCGPlayer, BrickLink, or other marketplace adapters behind this interface.
    """

    def estimate_value(
        self,
        identification: IdentificationResult,
    ) -> MarketResearchResult:
        return MarketResearchResult(
            expected_sale_price=Decimal("0.00"),
            expected_shipping_cost=Decimal("0.00"),
            estimated_marketplace_fees=Decimal("0.00"),
            confidence_score=identification.confidence_score,
            notes="Placeholder market research; sold listings were not queried.",
        )
