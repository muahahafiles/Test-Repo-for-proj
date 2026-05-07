"""
textbook.py
-----------
Data classes for Trackbook.

The project uses these classes to keep textbook information separate
from the input, search, display, and tracking code.
"""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class PriceListing:
    """
    Represents one textbook listing from one marketplace.

    Attributes:
        source (str): Marketplace name, such as eBay or Amazon.
        price (float): Listing price in dollars.
        url (str): Link or placeholder link for the listing.
        condition (str): Book condition, such as New or Good.
        timestamp (datetime): Time when the listing was created.
    """

    source: str
    price: float
    url: str
    condition: str = "Unknown"
    timestamp: datetime = field(default_factory=datetime.now)

    def __str__(self) -> str:
        """Return a readable one-line version of the listing."""
        return (
            f"[{self.source}] ${self.price:.2f} - "
            f"{self.condition} ({self.url})"
        )


@dataclass
class Textbook:
    """
    Represents one textbook and its collected price listings.

    Attributes:
        title (str): Full title of the textbook.
        isbn (str): ISBN-10 or ISBN-13 identifier, if known.
        author (str): Author name or names.
        edition (str): Edition number or label.
        listings (list[PriceListing]): Listings found for this textbook.
    """

    title: str
    isbn: str
    author: str = "Unknown"
    edition: str = "Unknown"
    listings: list[PriceListing] = field(default_factory=list)

    def add_listing(self, listing: PriceListing) -> None:
        """Add a price listing to this textbook."""
        self.listings.append(listing)

    def get_lowest_price(self) -> PriceListing | None:
        """Return the cheapest listing, or None if there are no listings."""
        if not self.listings:
            return None
        return min(self.listings, key=lambda listing: listing.price)

    def filter_by_source(self, source: str) -> list[PriceListing]:
        """Return listings from a specific source, ignoring capitalization."""
        return [
            listing
            for listing in self.listings
            if listing.source.lower() == source.lower()
        ]

    def filter_by_max_price(self, max_price: float) -> list[PriceListing]:
        """Return listings at or below a maximum price."""
        return [
            listing
            for listing in self.listings
            if listing.price <= max_price
        ]

    def filter_by_condition(self, condition: str) -> list[PriceListing]:
        """Return listings with a matching condition."""
        return [
            listing
            for listing in self.listings
            if listing.condition.lower() == condition.lower()
        ]

    def sorted_listings(self) -> list[PriceListing]:
        """Return all listings sorted from lowest price to highest price."""
        return sorted(self.listings, key=lambda listing: listing.price)

    def __str__(self) -> str:
        """Return a readable one-line summary of the textbook."""
        return (
            f"{self.title} by {self.author} "
            f"(ISBN: {self.isbn}, Edition: {self.edition})"
        )
