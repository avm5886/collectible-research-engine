"""Photo inbox scanning and processed-item movement."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import shutil
from typing import Literal

from app.utils import next_available_path


IMAGE_EXTENSIONS = {
    ".arw",
    ".bmp",
    ".gif",
    ".heic",
    ".jpeg",
    ".jpg",
    ".png",
    ".tif",
    ".tiff",
    ".webp",
}


@dataclass(frozen=True)
class ItemPhotoGroup:
    """A group of photos representing one candidate collectible item."""

    source_path: Path
    photo_paths: tuple[Path, ...]
    source_type: Literal["folder", "loose_file"]

    @property
    def photo_count(self) -> int:
        return len(self.photo_paths)


def is_supported_photo(path: Path) -> bool:
    """Return True when the file extension is a supported photo format."""

    return path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS


def _collect_folder_photos(folder: Path) -> tuple[Path, ...]:
    return tuple(
        sorted(
            (
                path
                for path in folder.rglob("*")
                if is_supported_photo(path)
            ),
            key=lambda path: str(path).lower(),
        )
    )


def scan_inbox(inbox_dir: Path) -> list[ItemPhotoGroup]:
    """Scan the inbox and return item groups ready for placeholder processing.

    Version 1 treats each child folder as one item. Loose image files are
    treated as single-photo items so the workflow remains usable immediately.
    """

    if not inbox_dir.exists():
        return []

    groups: list[ItemPhotoGroup] = []

    for entry in sorted(inbox_dir.iterdir(), key=lambda path: path.name.lower()):
        if entry.name.startswith("."):
            continue

        if entry.is_dir():
            photo_paths = _collect_folder_photos(entry)
            if photo_paths:
                groups.append(
                    ItemPhotoGroup(
                        source_path=entry,
                        photo_paths=photo_paths,
                        source_type="folder",
                    )
                )
            continue

        if is_supported_photo(entry):
            groups.append(
                ItemPhotoGroup(
                    source_path=entry,
                    photo_paths=(entry,),
                    source_type="loose_file",
                )
            )

    return groups


def move_to_processed(
    group: ItemPhotoGroup,
    item_id: str,
    processed_dir: Path,
) -> Path:
    """Move a processed item group out of the inbox into data/processed."""

    processed_dir.mkdir(parents=True, exist_ok=True)
    target_dir = next_available_path(processed_dir / item_id)

    if group.source_type == "folder":
        shutil.move(str(group.source_path), str(target_dir))
        return target_dir

    target_dir.mkdir(parents=True, exist_ok=False)
    target_file = next_available_path(target_dir / group.source_path.name)
    shutil.move(str(group.source_path), str(target_file))
    return target_dir
