"""
search.py
---------
Search helpers for Trackbook.

For this class project, the search functions use mock listings instead
of live web scraping. The rest of the program treats the mock results the
same way it would treat real marketplace results later.
"""

from textbook import PriceListing, Textbook


# Mock data keeps the project easy to run from any computer. A real version
# of Trackbook would replace this list with API calls or web scrapers.
_MOCK_LISTINGS = [
    {
        "source": "eBay",
        "price": 34.99,
        "condition": "Good",
        "url": "https://ebay.com/itm/mock1",
    },
    {
        "source": "eBay",
        "price": 22.50,
        "condition": "Acceptable",
        "url": "https://ebay.com/itm/mock2",
    },
    {
        "source": "Amazon",
        "price": 45.00,
        "condition": "New",
        "url": "https://amazon.com/dp/mock1",
    },
    {
        "source": "Amazon",
        "price": 29.95,
        "condition": "Good",
        "url": "https://amazon.com/dp/mock2",
    },
    {
        "source": "AbeBooks",
        "price": 18.75,
        "condition": "Acceptable",
        "url": "https://abebooks.com/mock1",
    },
    {
        "source": "AbeBooks",
        "price": 40.00,
        "condition": "New",
        "url": "https://abebooks.com/mock2",
    },
]

_MOCK_METADATA = {
    "title": "Introduction to Algorithms",
    "author": "Cormen, Leiserson, Rivest, Stein",
    "edition": "4th",
}


def search_by_isbn(isbn: str) -> Textbook:
    """
    Search for a textbook by ISBN and return a populated Textbook object.

    Args:
        isbn (str): Cleaned ISBN-10 or ISBN-13 search value.

    Returns:
        Textbook: Textbook object with mock listings added.
    """
    book = Textbook(
        title=_MOCK_METADATA["title"],
        isbn=isbn,
        author=_MOCK_METADATA["author"],
        edition=_MOCK_METADATA["edition"],
    )
    _populate_listings(book)
    return book


def search_by_title(title: str) -> Textbook:
    """
    Search for a textbook by title and return a populated Textbook object.

    Args:
        title (str): Textbook title entered by the user.

    Returns:
        Textbook: Textbook object with mock listings added.
    """
    book = Textbook(
        title=title,
        isbn="N/A",
        author=_MOCK_METADATA["author"],
        edition=_MOCK_METADATA["edition"],
    )
    _populate_listings(book)
    return book


def _populate_listings(book: Textbook) -> None:
    """
    Add mock listings to a Textbook object.

    This helper is private because the rest of the program should call
    search_by_isbn() or search_by_title() instead.
    """
    for item in _MOCK_LISTINGS:
        listing = PriceListing(
            source=item["source"],
            price=item["price"],
            url=item["url"],
            condition=item["condition"],
        )
        book.add_listing(listing)
