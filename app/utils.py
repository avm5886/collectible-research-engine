"""Shared utilities for paths, logging, IDs, and formatting."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal
import itertools
import logging
from pathlib import Path
import re


@dataclass(frozen=True)
class ProjectPaths:
    """Resolved paths used by the application workflow."""

    root: Path
    data: Path
    inbox_photos: Path
    processed: Path
    output: Path
    inventory: Path
    logs: Path
    review_queue: Path
    log_file: Path


def build_paths(root: Path | None = None) -> ProjectPaths:
    """Build all project paths from a supplied root or this repository root."""

    root_path = root.resolve() if root else Path(__file__).resolve().parents[1]
    data_path = root_path / "data"

    return ProjectPaths(
        root=root_path,
        data=data_path,
        inbox_photos=data_path / "inbox_photos",
        processed=data_path / "processed",
        output=data_path / "output",
        inventory=data_path / "inventory",
        logs=data_path / "logs",
        review_queue=data_path / "output" / "review_queue.csv",
        log_file=data_path / "logs" / "process_items.log",
    )


def ensure_directories(paths: ProjectPaths) -> None:
    """Create the workflow directories if they do not already exist."""

    for directory in (
        paths.inbox_photos,
        paths.processed,
        paths.output,
        paths.inventory,
        paths.logs,
    ):
        directory.mkdir(parents=True, exist_ok=True)


def configure_logging(paths: ProjectPaths) -> logging.Logger:
    """Configure application logging for both console and file output."""

    logger = logging.getLogger("collectible_research_engine")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    for handler in list(logger.handlers):
        logger.removeHandler(handler)
        handler.close()

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    file_handler = logging.FileHandler(paths.log_file, encoding="utf-8")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger


def close_logging(logger: logging.Logger) -> None:
    """Close application log handlers so repeated runs do not hold file locks."""

    for handler in list(logger.handlers):
        logger.removeHandler(handler)
        handler.close()


def utc_now() -> datetime:
    """Return the current timezone-aware UTC timestamp."""

    return datetime.now(timezone.utc)


def slugify(value: str, fallback: str = "item") -> str:
    """Convert a string into a filesystem- and CSV-friendly slug."""

    slug = re.sub(r"[^A-Za-z0-9]+", "-", value).strip("-").lower()
    return slug or fallback


def generate_item_id(
    source_name: str,
    sequence: int,
    timestamp: datetime | None = None,
) -> str:
    """Generate a readable Item ID that remains unique during a run."""

    current_time = timestamp or utc_now()
    timestamp_part = current_time.strftime("%Y%m%d-%H%M%S")
    source_part = slugify(source_name)[:24].upper()
    return f"ITEM-{timestamp_part}-{sequence:03d}-{source_part}"


def next_available_path(path: Path) -> Path:
    """Return a non-existing path by adding a numeric suffix when needed."""

    if not path.exists():
        return path

    for counter in itertools.count(2):
        candidate = path.with_name(f"{path.stem}-{counter}{path.suffix}")
        if not candidate.exists():
            return candidate

    raise RuntimeError(f"Unable to create a unique path for {path}")


def format_money(value: Decimal | int | str) -> str:
    """Format numeric money values for CSV output."""

    amount = Decimal(str(value)).quantize(Decimal("0.01"))
    return f"{amount:.2f}"
