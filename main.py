"""
main.py
-------
Command line entry point for Trackbook.

The program can run in two ways:
1. Interactive mode: python main.py
2. One-search mode: python main.py --title "Calculus" --max-price 30
"""

import argparse

from display import (
    display_no_results,
    display_results,
    display_tracking_messages,
)
from search import search_by_isbn, search_by_title
from textbook import Textbook
from tracker import DEFAULT_TRACKER_FILE, update_tracked_book
from user_input import (
    ask_to_save_book,
    clean_isbn,
    get_filter_options,
    get_search_query,
    parse_max_price,
)


def build_parser() -> argparse.ArgumentParser:
    """Build the command line parser for Trackbook."""
    parser = argparse.ArgumentParser(
        description=(
            "Trackbook compares mock textbook listings and helps students "
            "find the lowest price."
        )
    )
    search_group = parser.add_mutually_exclusive_group()
    search_group.add_argument(
        "--title",
        help="textbook title to search for, like 'Calculus'",
    )
    search_group.add_argument(
        "--isbn",
        help="ISBN to search for, with or without hyphens",
    )
    parser.add_argument(
        "--max-price",
        type=parse_max_price,
        help="only show listings at or below this price",
    )
    parser.add_argument(
        "--condition",
        help="only show one condition, such as New or Good",
    )
    parser.add_argument(
        "--source",
        help="only show one source, such as eBay or Amazon",
    )
    parser.add_argument(
        "--save",
        action="store_true",
        help="save the search to the local tracker file",
    )
    parser.add_argument(
        "--tracker-file",
        default=DEFAULT_TRACKER_FILE,
        help="tracker JSON file to read and update",
    )
    return parser


def filters_from_args(args: argparse.Namespace) -> dict:
    """Collect filter options from command line arguments."""
    return {
        "max_price": args.max_price,
        "condition": args.condition,
        "source": args.source,
    }


def search_from_args(args: argparse.Namespace) -> Textbook:
    """Run a title or ISBN search from command line arguments."""
    if args.isbn:
        isbn = clean_isbn(args.isbn)
        print(f"\nSearching for ISBN: {isbn} ...")
        return search_by_isbn(isbn)

    print(f"\nSearching for title: '{args.title}' ...")
    return search_by_title(args.title)


def run_one_search(
    book: Textbook,
    filters: dict,
    should_save: bool = False,
    tracker_file: str = DEFAULT_TRACKER_FILE,
) -> None:
    """Display one search result and optionally save it to the tracker."""
    if not book.listings:
        display_no_results()
        return

    display_results(book, filters)

    if should_save:
        messages = update_tracked_book(book, tracker_file)
        display_tracking_messages(messages)


def run_interactive() -> None:
    """Run Trackbook as a small interactive terminal program."""
    print("\nWelcome to Trackbook - Find the best textbook prices.")

    while True:
        query = get_search_query()

        if query["type"] == "isbn":
            print(f"\nSearching for ISBN: {query['value']} ...")
            book = search_by_isbn(query["value"])
        else:
            print(f"\nSearching for title: '{query['value']}' ...")
            book = search_by_title(query["value"])

        if not book.listings:
            display_no_results()
        else:
            filters = get_filter_options()
            display_results(book, filters)

            if ask_to_save_book():
                messages = update_tracked_book(book)
                display_tracking_messages(messages)

        again = input("Search for another textbook? [y/n]: ").strip().lower()
        if again != "y":
            print("\nThanks for using Trackbook. Goodbye!\n")
            break


def main() -> None:
    """Start Trackbook in either interactive mode or one-search mode."""
    parser = build_parser()
    args = parser.parse_args()

    if args.title or args.isbn:
        book = search_from_args(args)
        run_one_search(
            book,
            filters_from_args(args),
            should_save=args.save,
            tracker_file=args.tracker_file,
        )
    else:
        run_interactive()


if __name__ == "__main__":
    main()
