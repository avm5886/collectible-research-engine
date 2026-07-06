# Architecture Notes

The project is organized around small modules with clear responsibilities. Version `0.1.0` avoids paid services and network APIs, but it keeps those future capabilities behind replaceable interfaces.

## Processing Flow

1. `process_items.py` builds project paths and configures logging.
2. `photo_manager.py` scans `data/inbox_photos`.
3. Each item group receives a generated Item ID.
4. `item_identifier.py` returns placeholder identity fields.
5. `market_research.py` returns placeholder value and fee fields.
6. `listing_generator.py` creates placeholder listing copy.
7. `profit_calculator.py` calculates expected profit from the current estimates.
8. `inventory.py` appends a row to `data/output/review_queue.csv`.
9. `photo_manager.py` moves the processed source files into `data/processed`.

## Design Decisions

- Manual processing is the only v0.1.0 trigger. This keeps the OneDrive workflow predictable and avoids accidental partial processing while files are still syncing.
- Item folders are the preferred grouping method. Loose photos are supported as single-photo items so the app is useful before advanced grouping exists.
- Placeholder services return structured results instead of raw dictionaries. This makes future AI and marketplace adapters easier to test and swap.
- CSV is used for the first review queue because it is simple, transparent, and easy to open in Excel.
- Runtime data is ignored by Git. The repository tracks directory placeholders but not personal photos, logs, processed files, or generated CSV output.
