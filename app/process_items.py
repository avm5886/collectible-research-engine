"""Command-line entrypoint for processing new collectible photo items."""

from __future__ import annotations

from dataclasses import dataclass
import logging
from pathlib import Path

from app.inventory import ReviewQueueRecord, append_review_record
from app.item_identifier import IdentificationResult, ItemIdentifier
from app.listing_generator import ListingDraft, ListingGenerator
from app.market_research import MarketResearchResult, MarketResearchService
from app.photo_manager import ItemPhotoGroup, move_to_processed, scan_inbox
from app.profit_calculator import ProfitCalculator, ProfitEstimate
from app.utils import (
    build_paths,
    close_logging,
    configure_logging,
    ensure_directories,
    generate_item_id,
    utc_now,
)


@dataclass(frozen=True)
class ProcessingServices:
    """Collaborators used by the item processing workflow."""

    identifier: ItemIdentifier
    market_research: MarketResearchService
    listing_generator: ListingGenerator
    profit_calculator: ProfitCalculator


def create_services() -> ProcessingServices:
    """Create default services for the v0.1.0 processing pipeline."""

    return ProcessingServices(
        identifier=ItemIdentifier(),
        market_research=MarketResearchService(),
        listing_generator=ListingGenerator(),
        profit_calculator=ProfitCalculator(),
    )


def build_review_record(
    item_id: str,
    group: ItemPhotoGroup,
    identification: IdentificationResult,
    market_research: MarketResearchResult,
    listing_draft: ListingDraft,
    profit_estimate: ProfitEstimate,
) -> ReviewQueueRecord:
    """Combine pipeline outputs into one review queue record."""

    notes = " ".join(
        note
        for note in (
            identification.notes,
            market_research.notes,
        )
        if note
    )

    return ReviewQueueRecord(
        item_id=item_id,
        item_name=identification.item_name,
        category=identification.category,
        condition=identification.condition,
        photo_count=group.photo_count,
        keywords=identification.keywords,
        suggested_title=listing_draft.suggested_title,
        suggested_description=listing_draft.suggested_description,
        estimated_shipping_method=listing_draft.estimated_shipping_method,
        expected_sale_price=market_research.expected_sale_price,
        expected_shipping_cost=market_research.expected_shipping_cost,
        estimated_marketplace_fees=market_research.estimated_marketplace_fees,
        expected_profit=profit_estimate.expected_profit,
        confidence_score=min(
            identification.confidence_score,
            market_research.confidence_score,
        ),
        notes=notes,
    )


def process_group(
    group: ItemPhotoGroup,
    item_id: str,
    services: ProcessingServices,
    processed_dir: Path,
    review_queue_path: Path,
    logger: logging.Logger,
) -> None:
    """Process one item group through the placeholder v0.1.0 pipeline."""

    identification = services.identifier.identify(group.photo_paths)
    market_research = services.market_research.estimate_value(identification)
    listing_draft = services.listing_generator.generate(
        identification,
        market_research,
    )
    profit_estimate = services.profit_calculator.calculate(
        expected_sale_price=market_research.expected_sale_price,
        expected_shipping_cost=market_research.expected_shipping_cost,
        estimated_marketplace_fees=market_research.estimated_marketplace_fees,
    )
    review_record = build_review_record(
        item_id=item_id,
        group=group,
        identification=identification,
        market_research=market_research,
        listing_draft=listing_draft,
        profit_estimate=profit_estimate,
    )

    append_review_record(review_queue_path, review_record)
    processed_path = move_to_processed(group, item_id, processed_dir)
    logger.info("Processed %s -> %s", group.source_path.name, processed_path)


def process_new_items(root: Path | None = None) -> int:
    """Process all new photo groups and return the number completed."""

    paths = build_paths(root)
    ensure_directories(paths)
    logger = configure_logging(paths)

    try:
        services = create_services()

        logger.info("Starting collectible item processing.")
        groups = scan_inbox(paths.inbox_photos)

        if not groups:
            logger.info("No new item photos found in %s.", paths.inbox_photos)
            return 0

        run_timestamp = utc_now()
        completed_count = 0

        for sequence, group in enumerate(groups, start=1):
            item_id = generate_item_id(
                source_name=group.source_path.stem,
                sequence=sequence,
                timestamp=run_timestamp,
            )

            try:
                process_group(
                    group=group,
                    item_id=item_id,
                    services=services,
                    processed_dir=paths.processed,
                    review_queue_path=paths.review_queue,
                    logger=logger,
                )
                completed_count += 1
            except Exception:
                logger.exception("Failed to process %s", group.source_path)

        logger.info("Completed processing %s item(s).", completed_count)
        logger.info("Review queue: %s", paths.review_queue)
        return completed_count
    finally:
        close_logging(logger)


def main() -> int:
    """Run the application from the command line or BAT file."""

    process_new_items()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
