"""Programming Bootcamp pre-test.

Complete each function below. Replace `pass` with your code.
Do not change function names or parameters.
Run `python check_pretest.py` at any time to see which tasks pass.
"""
# Add any import statements you need here.


# ---------------------------------------------------------------------------
# Section A – Python basics and decisions (Week 2)
# ---------------------------------------------------------------------------

def calculate_gst(amount):
    """Return the GST (10%) on an amount, rounded to 2 decimal places.

    calculate_gst(100)  -> 10.0
    calculate_gst(45.5) -> 4.55
    """
    pass


def total_incl_gst(amount):
    """Return the amount plus GST, rounded to 2 decimal places.

    total_incl_gst(100) -> 110.0
    """
    pass


def parcel_size(weight_kg):
    """Return the size band for a parcel weight in kg.

    'Invalid' if the weight is 0 or less, or more than 30
    'Small'   if under 2
    'Medium'  if 2 up to and including 10
    'Large'   if over 10 (up to 30)
    """
    pass


def days_between(start_date, end_date):
    """Return the number of days from start_date to end_date.

    Dates are strings in 'YYYY-MM-DD' format. Use Python's datetime library.
    days_between('2026-03-01', '2026-03-15') -> 14
    """
    pass


# ---------------------------------------------------------------------------
# Section B – Loops and errors (Week 3)
# ---------------------------------------------------------------------------

def count_over_limit(amounts, limit):
    """Return how many amounts in the list are greater than the limit.

    Use a loop (don't use sum() or a list comprehension for this one).
    count_over_limit([50, 120, 300], 100) -> 2
    """
    pass


def parse_amount(text):
    """Convert text to a float. Return None if it isn't a valid number or is negative.

    Use try/except to handle text that isn't a number.
    parse_amount('45.50') -> 45.5
    parse_amount('abc')   -> None
    parse_amount('-5')    -> None
    """
    pass


# ---------------------------------------------------------------------------
# Section C – Strings and data structures (Week 4)
# ---------------------------------------------------------------------------

def tidy_name(raw_name):
    """Remove extra spaces and capitalise each word of a name.

    tidy_name('  jane   SMITH ') -> 'Jane Smith'
    """
    pass


def category_totals(expenses):
    """Return a dictionary of category -> total amount.

    expenses is a list of dictionaries, e.g.
    [{'date': '2026-03-01', 'description': 'Taxi', 'category': 'Travel', 'amount': 40.0},
     {'date': '2026-03-03', 'description': 'Train', 'category': 'Travel', 'amount': 10.0}]
    -> {'Travel': 50.0}
    """
    pass


def unique_categories(expenses):
    """Return an alphabetically sorted list of the distinct categories (no repeats).

    Hint: a set is useful here.
    """
    pass


# ---------------------------------------------------------------------------
# Section D – Files and data (Week 5)
# ---------------------------------------------------------------------------

def parse_expense_line(line):
    """Turn one line of a data file into an expense dictionary.

    The line format is date|description|category|amount, for example
    '2026-03-01|Taxi to client|Travel|45.50\\n'
    -> {'date': '2026-03-01', 'description': 'Taxi to client',
        'category': 'Travel', 'amount': 45.5}
    Return None if the line doesn't have exactly 4 fields or the amount is invalid.
    """
    pass


def save_lines(filename, lines):
    """Write each string in the list to the file, one per line.

    Replace any existing contents of the file.
    """
    pass


def load_lines(filename):
    """Return a list of the lines in the file, without the newline characters.

    If the file doesn't exist, return an empty list instead of crashing.
    """
    pass


# ---------------------------------------------------------------------------
# Section E – Testing (Week 6)
# ---------------------------------------------------------------------------

def test_parcel_size():
    """Test parcel_size using assert statements.

    Write at least 4 asserts. Your test should pass when parcel_size is correct
    and fail (raise AssertionError) when it has a bug, including bugs at the
    boundaries between bands.
    """
    pass
