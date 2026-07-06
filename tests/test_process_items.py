from __future__ import annotations

import csv
import logging
from pathlib import Path
import tempfile
import unittest

from app.process_items import process_new_items


class ProcessItemsTest(unittest.TestCase):
    def test_processes_loose_photo_into_review_queue(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            inbox = root / "data" / "inbox_photos"
            inbox.mkdir(parents=True)
            photo = inbox / "vintage_card_front.jpg"
            photo.write_bytes(b"placeholder image bytes")

            completed_count = process_new_items(root)

            self.assertEqual(completed_count, 1)
            self.assertFalse(photo.exists())

            rows = self._read_review_rows(root)
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["Photo Count"], "1")
            self.assertEqual(rows[0]["Category"], "Uncategorized")
            self.assertIn("vintage", rows[0]["Keywords"])

            processed_items = list((root / "data" / "processed").iterdir())
            self.assertEqual(len(processed_items), 1)
            self.assertTrue((processed_items[0] / "vintage_card_front.jpg").exists())

    def test_processes_folder_as_single_item(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            item_folder = root / "data" / "inbox_photos" / "estate_sale_watch"
            item_folder.mkdir(parents=True)
            (item_folder / "front.png").write_bytes(b"front")
            (item_folder / "back.heic").write_bytes(b"back")
            (item_folder / "notes.txt").write_text("ignored", encoding="utf-8")

            completed_count = process_new_items(root)

            self.assertEqual(completed_count, 1)
            self.assertFalse(item_folder.exists())

            rows = self._read_review_rows(root)
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["Photo Count"], "2")

            processed_items = list((root / "data" / "processed").iterdir())
            self.assertEqual(len(processed_items), 1)
            self.assertTrue((processed_items[0] / "front.png").exists())
            self.assertTrue((processed_items[0] / "notes.txt").exists())

    def _read_review_rows(self, root: Path) -> list[dict[str, str]]:
        review_queue = root / "data" / "output" / "review_queue.csv"
        with review_queue.open(newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))


if __name__ == "__main__":
    try:
        unittest.main()
    finally:
        logging.shutdown()
