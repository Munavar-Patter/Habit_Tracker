"""Unit tests for the Habit Tracker input utilities."""

import datetime
from unittest.mock import patch

from utils import ask_int, ask_date, ask_yes_no, ask_text, parse_date


def test_ask_text_valid():
    """Test returning non-empty text without surrounding spaces."""
    with patch("builtins.input", return_value="  Read Python  "):
        assert ask_text("Name: ") == "Read Python"


def test_ask_text_invalid():
    """Test rejecting empty or whitespace-only text."""
    inputs = ["", "   ", "\t", "Exercise"]

    with patch("builtins.input", side_effect=inputs) as mock_input:
        assert ask_text("Name: ") == "Exercise"
        assert mock_input.call_count == len(inputs)


def test_ask_int_valid():
    """Test valid integers and inclusive boundaries."""
    for text, expected in [("1", 1), ("5", 5), ("3", 3)]:
        with patch("builtins.input", return_value=text):
            assert ask_int("Number: ", 1, 5) == expected


def test_ask_int_invalid():
    """Test retrying after invalid and out-of-range inputs."""
    inputs = ["abc", "", "2.5", "1e3", "99", "0", "3"]

    with patch("builtins.input", side_effect=inputs) as mock_input:
        assert ask_int("Number: ", 1, 5) == 3
        assert mock_input.call_count == len(inputs)


def test_ask_int_negative():
    """Test signed integers and negative ranges."""
    for text, expected in [("-5", -5), ("+3", 3), ("0", 0)]:
        with patch("builtins.input", return_value=text):
            assert ask_int("Number: ", -10, 10) == expected


def test_ask_int_large_number():
    """Test recovery from an excessively large integer."""
    inputs = ["9" * 10000, "3"]

    with patch("builtins.input", side_effect=inputs):
        assert ask_int("Number: ", 1, 5) == 3


def test_parse_date():
    """Test strict date parsing and leap-year validation."""
    assert parse_date("2024-02-29") == datetime.date(2024, 2, 29)

    invalid_dates = [
        "2026-02-29",
        "2026-02-30",
        "2026-13-01",
        "2026-00-10",
        "2026-1-5",
        "20260105",
        "2026-W41-1",
        "05.01.2026",
        "",
        None,
        20260105,
    ]

    for text in invalid_dates:
        assert parse_date(text) is None


def test_ask_date_valid():
    """Test accepting valid dates, including future dates."""
    for text in ["2000-01-01", "2024-02-29", "2026-12-31"]:
        with patch("builtins.input", return_value=text):
            assert ask_date("Date: ") == text


def test_ask_date_invalid():
    """Test retrying until a valid date is provided."""
    inputs = ["2026-02-29", "2026-1-5", "2026-05-10"]

    with patch("builtins.input", side_effect=inputs) as mock_input:
        assert ask_date("Date: ") == "2026-05-10"
        assert mock_input.call_count == len(inputs)


def test_ask_date_empty():
    """Test that blank input selects today's date."""
    for text in ["", "    ", "\n", "\t"]:
        with patch("builtins.input", return_value=text):
            result = ask_date("Date: ")
            assert result == datetime.date.today().strftime("%Y-%m-%d")


def test_ask_yes_no_valid():
    """Test case-insensitive yes/no responses."""
    cases = [
        ("y", True),
        ("YES", True),
        (" Yes ", True),
        ("n", False),
        ("NO", False),
        (" No ", False),
    ]

    for text, expected in cases:
        with patch("builtins.input", return_value=text):
            assert ask_yes_no("Confirm: ") is expected


def test_ask_yes_no_invalid():
    """Test retrying after invalid confirmation responses."""
    inputs = ["maybe", "", "1", "YES"]

    with patch("builtins.input", side_effect=inputs) as mock_input:
        assert ask_yes_no("Confirm: ") is True
        assert mock_input.call_count == len(inputs)


def test_eof_propagation():
    """Test that input helpers propagate EOFError."""
    functions = [
        (ask_int, ("Number: ", 1, 5)),
        (ask_date, ("Date: ",)),
        (ask_yes_no, ("Confirm: ",)),
        (ask_text, ("Name: ",)),
    ]

    for func, args in functions:
        with patch("builtins.input", side_effect=EOFError):
            try:
                func(*args)
            except EOFError:
                pass
            else:
                raise AssertionError(
                    f"{func.__name__} did not propagate EOFError"
                )


def main():
    """Run all unit tests and display a summary."""
    tests = [
        test_ask_int_valid,
        test_ask_int_invalid,
        test_ask_int_negative,
        test_ask_int_large_number,
        test_parse_date,
        test_ask_date_valid,
        test_ask_date_invalid,
        test_ask_date_empty,
        test_ask_yes_no_valid,
        test_ask_yes_no_invalid,
        test_ask_text_valid,
        test_ask_text_invalid,
        test_eof_propagation,
    ]

    passed = 0

    for test in tests:
        try:
            test()
        except Exception as exc:
            print(f"FAIL: {test.__name__}: {exc}")
        else:
            passed += 1
            print(f"PASS: {test.__name__}")

    print(f"\nResults: {passed} passed, {len(tests) - passed} failed")

    if passed != len(tests):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
