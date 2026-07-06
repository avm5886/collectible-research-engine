# Collectible Research Engine

Collectible Research Engine is a professional Python foundation for an AI-assisted collectible resale workflow. The project is designed to grow into a system for identifying items, researching market value, estimating profit, preparing listing drafts, managing inventory, and eventually integrating with marketplaces.

Version `0.1.0` does not call OpenAI, Claude, eBay, TCGPlayer, BrickLink, or any paid service. It establishes the local file workflow, modular architecture, review queue output, and placeholder interfaces that future integrations can replace.

## Current Workflow

1. Take collectible photos on your phone.
2. Upload photos with OneDrive into `data/inbox_photos`.
3. On your Windows PC, double-click `process_new_items.bat`.
4. Review generated placeholder records in `data/output/review_queue.csv`.
5. Processed source photos are moved to `data/processed`.

Version 1 is intentionally manual. There is no automatic background processing.

## Folder Structure

```text
collectible-research-engine/
    app/
        process_items.py
        photo_manager.py
        item_identifier.py
        market_research.py
        listing_generator.py
        inventory.py
        profit_calculator.py
        utils.py
    config/
    data/
        inbox_photos/
        processed/
        output/
        inventory/
        logs/
    docs/
    tests/
    process_new_items.bat
    requirements.txt
    README.md
    CHANGELOG.md
    ROADMAP.md
    .gitignore
```

## Requirements

- Windows PC
- Python 3.11 or newer recommended
- No external Python packages are required for v0.1.0

## Installation

Clone or download the project, then confirm Python is available:

```powershell
python --version
```

Optional: create and activate a virtual environment.

```powershell
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install -r requirements.txt
```

## How To Use

Place photos in `data/inbox_photos`.

- A subfolder inside `data/inbox_photos` is treated as one item.
- A loose image file inside `data/inbox_photos` is treated as one single-photo item.

Then run:

```powershell
.\process_new_items.bat
```

Or run the Python entrypoint directly:

```powershell
python -m app.process_items
```

The app writes review records to:

```text
data/output/review_queue.csv
```

Each record contains placeholders for item identity, category, condition, keywords, listing copy, shipping, sale price, fees, expected profit, confidence, and notes.

## Design Notes

- `photo_manager.py` owns inbox scanning and movement into `data/processed`.
- `item_identifier.py` defines the future AI identification contract.
- `market_research.py` defines the future marketplace research contract.
- `listing_generator.py` creates human-reviewable listing drafts.
- `profit_calculator.py` keeps profit math isolated.
- `inventory.py` owns CSV output for the review queue.
- `process_items.py` orchestrates the workflow.

## Running Tests

```powershell
python -m unittest discover -s tests -t .
```

## Future Plans

The roadmap includes AI item identification, market research, sold listing analysis, profit modeling, inventory management, shipping assistance, and marketplace integrations.
