# Trackbook testing procedure

Most helper functions are covered by `test_trackbook.py`. The steps below
are for the parts that use `input()` or print directly to the terminal.

## 1. Interactive title search

1. Run `python main.py`.
2. Enter `1` when asked whether to search by title or ISBN.
3. Enter `Calculus` as the title.
4. Press Enter for all filters.
5. Expected result: Trackbook prints several listings and shows the lowest
   price as the best deal.

## 2. Interactive ISBN search

1. Run `python main.py`.
2. Enter `2` when asked whether to search by title or ISBN.
3. Enter `978-0-13-468599-1`.
4. Press Enter for all filters.
5. Expected result: Trackbook searches by ISBN and prints mock listings.

## 3. Max price filter

1. Run `python main.py --title "Calculus" --max-price 25`.
2. Expected result: only listings at or below `$25.00` appear.

## 4. Condition filter

1. Run `python main.py --title "Calculus" --condition New`.
2. Expected result: only listings with the condition `New` appear.

## 5. Source filter

1. Run `python main.py --title "Calculus" --source eBay`.
2. Expected result: only eBay listings appear.

## 6. Save and monitor a textbook

1. Delete `tracked_books.json` if it already exists.
2. Run `python main.py --title "Calculus" --save`.
3. Expected result: Trackbook creates `tracked_books.json` and saves the
   textbook record.
4. Run the same command again.
5. Expected result: Trackbook saves again and says there are no new listings
   because the mock data has not changed.

## 7. Help message

1. Run `python main.py --help`.
2. Expected result: Python prints the available command line options and
   exits normally.
