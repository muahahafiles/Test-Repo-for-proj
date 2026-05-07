# Trackbook

Trackbook is a command line textbook price tracker. It lets a student
search by textbook title or ISBN, compares mock listings from multiple
sources, shows the lowest price, filters the results, and optionally saves
books to a local tracker file so they can be checked again later.

## Project status

This draft uses mock data instead of real web scraping. That keeps the
program reliable for grading and matches the proposal's backup plan of
using mock data or APIs for the search module. A future version could
replace the mock listings in `search.py` with real marketplace scrapers.

## Files

- `main.py` - starts the program and connects the modules.
- `textbook.py` - stores textbook and listing objects.
- `search.py` - returns mock marketplace results.
- `display.py` - prints results in a readable way.
- `user_input.py` - validates and cleans user input.
- `tracker.py` - saves selected textbooks to a local JSON file.
- `test_trackbook.py` - unit tests for the non-interactive parts.
- `TESTING.md` - manual testing steps for the interactive parts.

## How to run the program

From the project folder, run:

```bash
python main.py
```

You can also run one search directly from the command line:

```bash
python main.py --title "Calculus" --max-price 30
python main.py --isbn 978-0-13-468599-1 --condition Good
python main.py --title "Calculus" --save
```

Use this command to see every option:

```bash
python main.py --help
```

## How to use the output

Trackbook prints a sorted list of listings with the cheapest option first.
The "Best deal" line shows the lowest price from the listings currently
being displayed. If you use filters, the best deal is based on the filtered
results.

If you choose to save a search, Trackbook writes the current results to
`tracked_books.json`. The next time the same textbook is saved, Trackbook
compares the current listing URLs to the old saved URLs and prints a short
notice if it sees a new listing.

## How to run the tests

The tests use Python's built-in `unittest` module:

```bash
python -m unittest test_trackbook.py
```

If pytest is installed, this also works:

```bash
python -m pytest test_trackbook.py -v
```

## Known limitations

- The listings are mock listings, not live marketplace data.
- The tracker is a small local JSON file, not a full database.
- The notification feature prints notices in the terminal; it does not send
  emails or text messages.
- The ISBN validator checks the basic format but does not calculate the full
  ISBN checksum.

## Annotated bibliography

- Python Software Foundation. "argparse - Parser for command-line options,
  arguments and subcommands." Python documentation. Used to build the
  optional command line search arguments in `main.py`.
- Python Software Foundation. "dataclasses - Data Classes." Python
  documentation. Used for the `Textbook` and `PriceListing` classes.
- Python Software Foundation. "json - JSON encoder and decoder." Python
  documentation. Used to save and load the local tracker file.
- Python Software Foundation. "re - Regular expression operations." Python
  documentation. Used to clean and validate ISBN input.
- Python Software Foundation. "unittest - Unit testing framework." Python
  documentation. Used to organize and run the unit tests.
- pytest documentation. Used as an optional way to run the unit tests with
  more detailed output.
