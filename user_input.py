"""
user_input.py
-------------
Input helpers for Trackbook.

The functions in this file ask the user for search choices and clean up
those choices before the rest of the program uses them.
"""

import re


def get_search_query() -> dict:
    """
    Ask the user whether they want to search by title or ISBN.

    Returns:
        dict: Search type and cleaned value, such as
            {"type": "isbn", "value": "9780134685991"}.
    """
    print("\n=== Trackbook: Textbook Price Tracker ===")
    print("Search by: (1) Title  (2) ISBN")
    choice = input("Enter choice [1/2]: ").strip()

    if choice == "2":
        isbn = input("Enter ISBN (10 or 13 digits): ").strip()
        if not validate_isbn(isbn):
            print("Invalid ISBN format. Trackbook will still try it.")
        return {"type": "isbn", "value": clean_isbn(isbn)}

    title = input("Enter textbook title: ").strip()
    if not validate_title(title):
        print("That title is very short. Trackbook will still try it.")
    return {"type": "title", "value": title}


def validate_isbn(isbn: str) -> bool:
    """
    Return True when an ISBN looks like ISBN-10 or ISBN-13.

    Hyphens and spaces are ignored. This checks the basic format, not the
    full ISBN checksum.
    """
    cleaned = clean_isbn(isbn)
    if len(cleaned) == 10:
        return bool(re.fullmatch(r"[0-9]{9}[0-9X]", cleaned))
    if len(cleaned) == 13:
        return bool(re.fullmatch(r"97[89][0-9]{10}", cleaned))
    return False


def clean_isbn(isbn: str) -> str:
    """Remove spaces and hyphens from an ISBN string."""
    return re.sub(r"[\s\-]", "", isbn).upper()


def validate_title(title: str) -> bool:
    """Return True when the title is at least 3 characters long."""
    return len(title.strip()) >= 3


def parse_max_price(raw_price: str) -> float | None:
    """
    Convert a typed price into a float.

    Blank input means the user does not want a max price filter.
    """
    if not raw_price.strip():
        return None

    price = float(raw_price)
    if price < 0:
        raise ValueError("Max price cannot be negative.")
    return price


def get_filter_options() -> dict:
    """
    Ask the user for optional filters.

    Returns:
        dict: Filter values for max_price, condition, and source.
    """
    print("\n--- Optional Filters (press Enter to skip) ---")
    filters = {}

    while True:
        max_price = input("Max price (e.g. 50.00): ").strip()
        try:
            filters["max_price"] = parse_max_price(max_price)
            break
        except ValueError:
            print("Please enter a number, like 35 or 35.50.")

    condition = input("Condition (New / Good / Acceptable): ").strip()
    filters["condition"] = condition or None

    source = input("Preferred source (eBay / Amazon / AbeBooks): ").strip()
    filters["source"] = source or None

    return filters


def ask_to_save_book() -> bool:
    """Ask whether the user wants to save the current textbook search."""
    answer = input("Save this textbook to your tracker? [y/n]: ").strip()
    return answer.lower() == "y"
