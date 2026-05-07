"""
tracker.py
----------
Local save-and-monitor helpers for Trackbook.

Trackbook does not keep a full database. It only writes a small JSON file
for books the user chooses to save.
"""

import json
from json import JSONDecodeError
from datetime import datetime
from pathlib import Path
from typing import Any

from textbook import PriceListing, Textbook

DEFAULT_TRACKER_FILE = "tracked_books.json"


def get_book_key(book: Textbook) -> str:
    """
    Return the key used to save a textbook in the tracker file.

    ISBN is preferred because it is more exact. If the book was searched
    by title only, the title is used instead.
    """
    if book.isbn and book.isbn != "N/A":
        return book.isbn
    return book.title.strip().lower()


def listing_to_dict(listing: PriceListing) -> dict:
    """Convert a PriceListing object into data that can be saved as JSON."""
    return {
        "source": listing.source,
        "price": listing.price,
        "url": listing.url,
        "condition": listing.condition,
        "timestamp": listing.timestamp.isoformat(timespec="seconds"),
    }


def textbook_to_record(book: Textbook) -> dict:
    """Convert a Textbook object into a JSON-friendly dictionary."""
    return {
        "title": book.title,
        "isbn": book.isbn,
        "author": book.author,
        "edition": book.edition,
        "last_checked": datetime.now().isoformat(timespec="seconds"),
        "lowest_price": _lowest_price_value(book),
        "listings": [listing_to_dict(listing) for listing in book.listings],
    }


def load_tracker(path: str = DEFAULT_TRACKER_FILE) -> dict[str, Any]:
    """Load saved textbook data from the local tracker file."""
    tracker_path = Path(path)
    if not tracker_path.exists() or tracker_path.stat().st_size == 0:
        return {}

    with tracker_path.open("r", encoding="utf-8") as file:
        try:
            return json.load(file)
        except JSONDecodeError:
            return {}


def save_tracker(
    tracker_data: dict[str, Any],
    path: str = DEFAULT_TRACKER_FILE,
) -> None:
    """Save tracker data to a local JSON file."""
    tracker_path = Path(path)
    with tracker_path.open("w", encoding="utf-8") as file:
        json.dump(tracker_data, file, indent=4)


def get_new_listing_messages(
    old_record: dict[str, Any] | None,
    book: Textbook,
) -> list[str]:
    """Return messages for listings that were not in the old record."""
    if old_record is None:
        return []

    old_urls = {
        listing["url"]
        for listing in old_record.get("listings", [])
    }
    messages = []

    for listing in book.listings:
        if listing.url not in old_urls:
            messages.append(
                f"{listing.source} has {listing.condition} for "
                f"${listing.price:.2f}: {listing.url}"
            )

    return messages


def update_tracked_book(
    book: Textbook,
    path: str = DEFAULT_TRACKER_FILE,
) -> list[str]:
    """
    Save the latest search result and return any new-listing notices.

    The first time a book is saved, there is no old record to compare
    against, so the returned list is empty.
    """
    tracker_data = load_tracker(path)
    book_key = get_book_key(book)
    old_record = tracker_data.get(book_key)
    messages = get_new_listing_messages(old_record, book)

    tracker_data[book_key] = textbook_to_record(book)
    save_tracker(tracker_data, path)
    return messages


def _lowest_price_value(book: Textbook) -> float | None:
    """Return only the lowest price value for saved tracker records."""
    lowest_listing = book.get_lowest_price()
    if lowest_listing is None:
        return None
    return lowest_listing.price
