"""
display.py
----------
Output helpers for Trackbook.

This module only formats and prints information. It does not search for
books or change the saved tracker file.
"""

from textbook import PriceListing, Textbook


def display_results(book: Textbook, filters: dict | None = None) -> None:
    """
    Print search results for a textbook.

    Args:
        book (Textbook): Textbook whose listings should be shown.
        filters (dict | None): Optional filter values for max price,
            condition, and source.
    """
    print("\n" + "=" * 55)
    print(f"  Results for: {book.title}")
    print(
        f"  Author: {book.author}  |  "
        f"Edition: {book.edition}  |  ISBN: {book.isbn}"
    )
    print("=" * 55)

    listings = book.sorted_listings()

    if filters:
        listings = _apply_filters(listings, filters)

    if not listings:
        print("  No listings found matching your filters.")
        print("=" * 55)
        return

    display_lowest_price(listings)

    print(f"\n  {'#':<4} {'Source':<12} {'Price':>8}  {'Condition':<12}  URL")
    print("  " + "-" * 53)

    for number, listing in enumerate(listings, start=1):
        print(
            f"  {number:<4} {listing.source:<12} "
            f"${listing.price:>7.2f}  {listing.condition:<12}  "
            f"{listing.url}"
        )

    print("=" * 55)
    print(f"  {len(listings)} listing(s) shown.\n")


def display_lowest_price(listings: list[PriceListing] | Textbook) -> None:
    """
    Print the lowest listing from a list or from a Textbook object.

    Accepting both keeps the helper easy to use in tests and in the app.
    """
    if isinstance(listings, Textbook):
        best = listings.get_lowest_price()
    elif listings:
        best = min(listings, key=lambda listing: listing.price)
    else:
        best = None

    if best:
        print(
            f"\n  Best deal: ${best.price:.2f} on "
            f"{best.source} ({best.condition})"
        )
        print(f"    {best.url}")


def display_no_results() -> None:
    """Print a friendly message when no listings were found."""
    print("\n  No listings found. Try a different title or ISBN.")


def display_tracking_messages(messages: list[str]) -> None:
    """Print tracker notices, if there are any."""
    if not messages:
        print("Saved. No new listings since the last saved check.")
        return

    print("Saved. New listing notice:")
    for message in messages:
        print(f"- {message}")


def _apply_filters(
    listings: list[PriceListing],
    filters: dict,
) -> list[PriceListing]:
    """
    Apply filter choices to a list of listings.

    Args:
        listings (list[PriceListing]): Listings to filter.
        filters (dict): May contain max_price, condition, and source.

    Returns:
        list[PriceListing]: Filtered listings.
    """
    result = listings

    if filters.get("max_price") is not None:
        result = [
            listing
            for listing in result
            if listing.price <= filters["max_price"]
        ]

    if filters.get("condition"):
        result = [
            listing
            for listing in result
            if listing.condition.lower() == filters["condition"].lower()
        ]

    if filters.get("source"):
        result = [
            listing
            for listing in result
            if listing.source.lower() == filters["source"].lower()
        ]

    return result
