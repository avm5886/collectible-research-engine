"""Profit calculation utilities."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class ProfitEstimate:
    """Expected profit details for one item."""

    expected_profit: Decimal


class ProfitCalculator:
    """Calculate expected profit from sale price, shipping, and fees."""

    def calculate(
        self,
        expected_sale_price: Decimal,
        expected_shipping_cost: Decimal,
        estimated_marketplace_fees: Decimal,
    ) -> ProfitEstimate:
        expected_profit = (
            expected_sale_price
            - expected_shipping_cost
            - estimated_marketplace_fees
        )

        return ProfitEstimate(expected_profit=expected_profit)
