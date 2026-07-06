# Roadmap

## v0.1 - Folder Processing

- Establish project structure.
- Process item folders and loose photos from `data/inbox_photos`.
- Write placeholder review records.
- Move completed items into `data/processed`.

## v0.2 - AI Item Identification

- Add configurable AI identification adapters.
- Extract likely item names, categories, condition signals, and keywords from photos.
- Preserve manual review as the final decision point.

## v0.3 - Market Research

- Add marketplace research interfaces.
- Support configurable data sources.
- Record comparable listings and value ranges.

## v0.4 - Sold Listing Analysis

- Analyze sold listings separately from active listings.
- Track confidence and comparable quality.
- Store research evidence for review.

## v0.5 - Profit Engine

- Add cost basis, fee models, shipping estimates, and margin thresholds.
- Flag items that do not meet profit targets.

## v0.6 - Inventory Manager

- Track item status from intake through sale.
- Add inventory IDs, storage location, acquisition source, and disposition.

## v0.7 - Shipping Assistant

- Recommend packaging and shipping methods.
- Estimate dimensions, weight, and carrier options.

## v0.8 - Marketplace Integrations

- Add listing export and API adapters.
- Keep marketplace-specific logic outside the core workflow.

## v1.0 - Production Release

- Harden configuration, logging, validation, and error recovery.
- Provide a stable user workflow for regular resale operations.
