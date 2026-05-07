"""
test_trackbook.py
-----------------
Unit tests for Trackbook.

Run with:
    python -m unittest test_trackbook.py
"""

import tempfile
import unittest

from display import _apply_filters
from search import search_by_isbn, search_by_title
from textbook import PriceListing, Textbook
from tracker import (
    get_book_key,
    get_new_listing_messages,
    load_tracker,
    update_tracked_book,
)
from user_input import (
    clean_isbn,
    parse_max_price,
    validate_isbn,
    validate_title,
)


class TestPriceListing(unittest.TestCase):
    """Tests for the PriceListing class."""

    def test_str_output(self):
        """The string version should show the main listing details."""
        listing = PriceListing(
            source="eBay",
            price=25.00,
            url="http://example.com",
            condition="Good",
        )
        result = str(listing)
        self.assertIn("eBay", result)
        self.assertIn("25.00", result)
        self.assertIn("Good", result)

    def test_default_condition(self):
        """A listing should use 'Unknown' when no condition is given."""
        listing = PriceListing(
            source="Amazon",
            price=10.00,
            url="http://example.com",
        )
        self.assertEqual(listing.condition, "Unknown")


class TestTextbook(unittest.TestCase):
    """Tests for Textbook methods."""

    def setUp(self):
        """Create a textbook with sample listings before each test."""
        self.book = Textbook(
            title="Test Book",
            isbn="1234567890",
            author="Test Author",
        )
        self.book.add_listing(
            PriceListing("eBay", 30.00, "http://a.com", "Good")
        )
        self.book.add_listing(
            PriceListing("Amazon", 50.00, "http://b.com", "New")
        )
        self.book.add_listing(
            PriceListing("AbeBooks", 15.00, "http://c.com", "Acceptable")
        )

    def test_add_listing(self):
        """add_listing should increase the listings count."""
        self.assertEqual(len(self.book.listings), 3)

    def test_get_lowest_price(self):
        """get_lowest_price should return the cheapest listing."""
        best = self.book.get_lowest_price()
        self.assertEqual(best.price, 15.00)
        self.assertEqual(best.source, "AbeBooks")

    def test_get_lowest_price_empty(self):
        """get_lowest_price should return None if there are no listings."""
        empty_book = Textbook(title="Empty", isbn="0000000000")
        self.assertIsNone(empty_book.get_lowest_price())

    def test_filter_by_source(self):
        """filter_by_source should return only listings from that source."""
        results = self.book.filter_by_source("eBay")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].source, "eBay")

    def test_filter_by_source_case_insensitive(self):
        """filter_by_source should ignore capitalization."""
        results = self.book.filter_by_source("ebay")
        self.assertEqual(len(results), 1)

    def test_filter_by_max_price(self):
        """filter_by_max_price should exclude listings above the limit."""
        results = self.book.filter_by_max_price(30.00)
        self.assertEqual(len(results), 2)
        for listing in results:
            self.assertLessEqual(listing.price, 30.00)

    def test_filter_by_condition(self):
        """filter_by_condition should return matching condition listings."""
        results = self.book.filter_by_condition("New")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].condition, "New")

    def test_sorted_listings(self):
        """sorted_listings should return listings in price order."""
        sorted_list = self.book.sorted_listings()
        prices = [listing.price for listing in sorted_list]
        self.assertEqual(prices, sorted(prices))

    def test_str_output(self):
        """The string version should include title and ISBN."""
        result = str(self.book)
        self.assertIn("Test Book", result)
        self.assertIn("1234567890", result)


class TestInputValidation(unittest.TestCase):
    """Tests for non-interactive input helper functions."""

    def test_valid_isbn13(self):
        """validate_isbn should accept a valid ISBN-13."""
        self.assertTrue(validate_isbn("9780134685991"))

    def test_valid_isbn13_with_hyphens(self):
        """validate_isbn should accept a hyphenated ISBN-13."""
        self.assertTrue(validate_isbn("978-0-13-468599-1"))

    def test_valid_isbn10(self):
        """validate_isbn should accept a valid ISBN-10."""
        self.assertTrue(validate_isbn("0134685997"))

    def test_invalid_isbn_too_short(self):
        """validate_isbn should reject strings that are too short."""
        self.assertFalse(validate_isbn("12345"))

    def test_invalid_isbn_letters(self):
        """validate_isbn should reject ISBNs with invalid letters."""
        self.assertFalse(validate_isbn("97801346859XX"))

    def test_clean_isbn_removes_hyphens(self):
        """clean_isbn should remove hyphens and spaces."""
        self.assertEqual(clean_isbn("978-0-13-468599-1"), "9780134685991")

    def test_validate_title_valid(self):
        """validate_title should accept a title with 3 or more characters."""
        self.assertTrue(validate_title("Calculus"))

    def test_validate_title_too_short(self):
        """validate_title should reject titles shorter than 3 characters."""
        self.assertFalse(validate_title("AB"))

    def test_validate_title_whitespace(self):
        """validate_title should reject blank titles."""
        self.assertFalse(validate_title("   "))

    def test_parse_max_price_blank(self):
        """Blank max price input means no max price filter."""
        self.assertIsNone(parse_max_price(""))

    def test_parse_max_price_number(self):
        """parse_max_price should convert valid numbers to floats."""
        self.assertEqual(parse_max_price("25.50"), 25.50)

    def test_parse_max_price_negative(self):
        """parse_max_price should reject negative prices."""
        with self.assertRaises(ValueError):
            parse_max_price("-1")


class TestSearch(unittest.TestCase):
    """Tests for the mock search functions."""

    def test_search_by_isbn_returns_textbook(self):
        """search_by_isbn should return a Textbook instance."""
        book = search_by_isbn("9780134685991")
        self.assertIsInstance(book, Textbook)

    def test_search_by_isbn_has_listings(self):
        """search_by_isbn should return at least one listing."""
        book = search_by_isbn("9780134685991")
        self.assertGreater(len(book.listings), 0)

    def test_search_by_title_returns_textbook(self):
        """search_by_title should return a Textbook with the given title."""
        book = search_by_title("Calculus")
        self.assertIsInstance(book, Textbook)
        self.assertEqual(book.title, "Calculus")

    def test_search_by_title_has_listings(self):
        """search_by_title should return at least one listing."""
        book = search_by_title("Calculus")
        self.assertGreater(len(book.listings), 0)


class TestDisplayFilters(unittest.TestCase):
    """Tests for filtering search results before display."""

    def setUp(self):
        self.listings = [
            PriceListing("eBay", 20.00, "http://a.com", "Good"),
            PriceListing("Amazon", 55.00, "http://b.com", "New"),
            PriceListing("AbeBooks", 10.00, "http://c.com", "Acceptable"),
        ]

    def test_filter_max_price(self):
        """_apply_filters should remove listings above max_price."""
        result = _apply_filters(self.listings, {"max_price": 25.00})
        self.assertEqual(len(result), 2)

    def test_filter_condition(self):
        """_apply_filters should keep only matching conditions."""
        result = _apply_filters(self.listings, {"condition": "New"})
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].source, "Amazon")

    def test_filter_source(self):
        """_apply_filters should keep only the requested source."""
        result = _apply_filters(self.listings, {"source": "eBay"})
        self.assertEqual(len(result), 1)

    def test_no_filters(self):
        """_apply_filters with an empty dict should return all listings."""
        result = _apply_filters(self.listings, {})
        self.assertEqual(len(result), 3)


class TestTracker(unittest.TestCase):
    """Tests for saving and monitoring textbooks."""

    def _sample_book(self):
        book = Textbook("Calculus", "N/A", "Test Author", "1st")
        book.add_listing(PriceListing("eBay", 20.00, "http://a.com", "Good"))
        book.add_listing(PriceListing("Amazon", 30.00, "http://b.com", "New"))
        return book

    def test_get_book_key_prefers_isbn(self):
        """Tracker keys should use ISBN when one is available."""
        book = Textbook("Calculus", "9780134685991")
        self.assertEqual(get_book_key(book), "9780134685991")

    def test_get_book_key_uses_title_if_no_isbn(self):
        """Tracker keys should fall back to a cleaned title."""
        book = Textbook("  Calculus  ", "N/A")
        self.assertEqual(get_book_key(book), "calculus")

    def test_update_tracked_book_saves_file(self):
        """update_tracked_book should create a usable tracker record."""
        book = self._sample_book()
        with tempfile.NamedTemporaryFile() as temp_file:
            messages = update_tracked_book(book, temp_file.name)
            saved_data = load_tracker(temp_file.name)

        self.assertEqual(messages, [])
        self.assertIn("calculus", saved_data)
        self.assertEqual(saved_data["calculus"]["lowest_price"], 20.00)

    def test_get_new_listing_messages(self):
        """New listing notices should only mention new URLs."""
        book = self._sample_book()
        old_record = {
            "listings": [
                {
                    "source": "eBay",
                    "price": 20.00,
                    "condition": "Good",
                    "url": "http://a.com",
                }
            ]
        }
        messages = get_new_listing_messages(old_record, book)
        self.assertEqual(len(messages), 1)
        self.assertIn("Amazon", messages[0])


if __name__ == "__main__":
    unittest.main()
