"""Input validation utilities for the Habit Tracker CLI."""

import datetime
import re


def parse_date(text):
    """Return a datetime.date for 'YYYY-MM-DD', or None if invalid."""
    if not isinstance(text, str) or len(text) != 10:
        return None
    try:
        return datetime.datetime.strptime(text, "%Y-%m-%d").date()
    except ValueError:
        return None


def ask_text(prompt):
    """Ask for non-empty text, removing surrounding whitespace."""
    while True:
        text = input(prompt).strip()

        if text:
            return text

        print("Input cannot be empty. Please try again.")


def ask_int(prompt, low, high):
    """Ask for an integer within the given range."""
    while True:
        text = input(prompt).strip()

        # Accept only ordinary decimal digits, without signs or decimals.
        if not re.fullmatch(r"[+-]?[0-9]+", text):
            print("Invalid input. Please enter a valid integer.")
            continue

        try:
            value = int(text)
        except ValueError:
            # Includes integers exceeding Python's conversion limit.
            print("Invalid input. The number is too large.")
            continue

        if low <= value <= high:
            return value

        print(f"Please enter a number between {low} and {high}.")


def ask_date(prompt):
    """Ask for a valid date in YYYY-MM-DD format, or use today if blank."""
    while True:
        text = input(prompt).strip()

        if not text:
            return datetime.date.today().strftime("%Y-%m-%d")

        if parse_date(text) is not None:
            return text

        print("Invalid date. Please use YYYY-MM-DD (e.g. 2026-01-05).")


def ask_yes_no(prompt):
    """Ask a yes/no question until a valid response is entered."""
    while True:
        text = input(prompt).strip()

        if re.fullmatch(r"y|yes", text, flags=re.IGNORECASE):
            return True

        if re.fullmatch(r"n|no", text, flags=re.IGNORECASE):
            return False

        print("Invalid input. Please enter y, yes, n, or no.")
