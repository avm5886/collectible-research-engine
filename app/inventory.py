"""Review queue CSV output."""

from __future__ import annotations

from dataclasses import dataclass
import csv
from pathlib import Path
from typing import Iterable, Sequence

from app.utils import format_money


REVIEW_QUEUE_COLUMNS = [
    "Item ID",
    "Item Name",
    "Category",
    "Condition",
    "Photo Count",
    "Keywords",
    "Suggested Title",
    "Suggested Description",
    "Estimated Shipping Method",
    "Expected Sale Price",
    "Expected Shipping Cost",
    "Estimated Marketplace Fees",
    "Expected Profit",
    "Confidence Score",
    "Notes",
]


@dataclass(frozen=True)
class ReviewQueueRecord:
    """One row in data/output/review_queue.csv."""

    item_id: str
    item_name: str
    category: str
    condition: str
    photo_count: int
    keywords: Sequence[str]
    suggested_title: str
    suggested_description: str
    estimated_shipping_method: str
    expected_sale_price: object
    expected_shipping_cost: object
    estimated_marketplace_fees: object
    expected_profit: object
    confidence_score: float
    notes: str

    def to_csv_row(self) -> dict[str, str]:
        return {
            "Item ID": self.item_id,
            "Item Name": self.item_name,
            "Category": self.category,
            "Condition": self.condition,
            "Photo Count": str(self.photo_count),
            "Keywords": ", ".join(self.keywords),
            "Suggested Title": self.suggested_title,
            "Suggested Description": self.suggested_description,
            "Estimated Shipping Method": self.estimated_shipping_method,
            "Expected Sale Price": format_money(self.expected_sale_price),
            "Expected Shipping Cost": format_money(self.expected_shipping_cost),
            "Estimated Marketplace Fees": format_money(
                self.estimated_marketplace_fees
            ),
            "Expected Profit": format_money(self.expected_profit),
            "Confidence Score": f"{self.confidence_score:.2f}",
            "Notes": self.notes,
        }


def append_review_record(csv_path: Path, record: ReviewQueueRecord) -> None:
    """Append one record to the review queue CSV."""

    append_review_records(csv_path, (record,))


def append_review_records(
    csv_path: Path,
    records: Iterable[ReviewQueueRecord],
) -> None:
    """Append records to the review queue CSV, writing headers when needed."""

    rows = list(records)
    if not rows:
        return

    csv_path.parent.mkdir(parents=True, exist_ok=True)
    should_write_header = not csv_path.exists() or csv_path.stat().st_size == 0

    with csv_path.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=REVIEW_QUEUE_COLUMNS)

        if should_write_header:
            writer.writeheader()

        for record in rows:
            writer.writerow(record.to_csv_row())
