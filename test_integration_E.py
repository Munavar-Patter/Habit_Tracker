"""Integration tests for the Habit Tracker CLI."""

import json
import subprocess
import sys
from datetime import date
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
MAIN_FILE = PROJECT_DIR / "main.py"

TEST_FILE = PROJECT_DIR / "_test_int_E.json"
TODAY = date.today().strftime("%Y-%m-%d")


def run_app(answers):
    """Run the CLI with simulated user input."""
    return subprocess.run(
        [sys.executable, str(MAIN_FILE), str(TEST_FILE)],
        input="\n".join(answers) + "\n",
        capture_output=True,
        text=True,
        timeout=30,
        cwd=PROJECT_DIR,
    )


def reset_test_file():
    """Remove previous test data."""
    TEST_FILE.unlink(missing_ok=True)


def read_test_data():
    """Read the JSON file created by the application."""
    assert TEST_FILE.exists(), "The application did not save the data file."

    with TEST_FILE.open(encoding="utf-8") as file:
        return json.load(file)


def assert_app_success(result):
    """Check that the application exits normally."""
    assert result.returncode == 0, result.stderr
    assert "Traceback" not in result.stderr


def test_add_mark_report_quit():
    """Test adding a habit, marking it done, and saving."""
    reset_test_file()

    result = run_app([
        "1",  # Add habit
        "Read",  # Habit name
        "3",  # Mark habit done
        "1",  # Habit ID
        "",  # Today
        "6",  # Show report
        "n",  # Do not save chart
        "0",  # Save and quit
    ])

    assert_app_success(result)

    data = read_test_data()

    assert data["habits"]["1"]["name"] == "Read"
    assert TODAY in data["log"]["1"]


def test_invalid_input():
    """Test invalid menu choices and an unknown habit ID."""
    reset_test_file()

    result = run_app([
        "abc",  # Invalid menu input
        "99",  # Out-of-range menu input
        "",  # Empty menu input
        "1",  # Add habit
        "Exercise",  # Habit name
        "3",  # Mark habit done
        "999",  # Unknown habit ID
        "",  # Today
        "0",  # Save and quit
    ])

    assert_app_success(result)

    data = read_test_data()

    assert data["habits"]["1"]["name"] == "Exercise"
    assert "999" not in data["habits"]
    assert "999" not in data["log"]
    assert data["habits"]["1"]["name"] == "Exercise"


def test_restart_preserves_data():
    """Test that saved habits survive an application restart."""
    reset_test_file()

    first = run_app([
        "1",
        "Study Python",
        "0",
    ])

    assert_app_success(first)

    original_data = read_test_data()

    second = run_app([
        "2",  # Show habits
        "0",  # Save and quit
    ])

    assert_app_success(second)

    restored_data = read_test_data()

    assert restored_data == original_data
    assert "Study Python" in second.stdout


def test_eof_saves_data():
    """Check that EOF triggers saving without option 0."""
    reset_test_file()

    result = run_app([
        "1",
        "Read",
        # No option 0. Input ends here.
    ])

    assert_app_success(result)

    data = read_test_data()
    assert data["habits"]["1"]["name"] == "Read"


def test_corrupted_json():
    """Check that invalid JSON does not prevent normal operation."""
    reset_test_file()

    TEST_FILE.write_text("{invalid json", encoding="utf-8")

    result = run_app([
        "1",
        "Read",
        "0",
    ])

    assert_app_success(result)

    data = read_test_data()
    assert data["habits"]["1"]["name"] == "Read"
    assert "log" in data


def main():
    """Run all integration tests and display their results."""
    tests = [
        test_add_mark_report_quit,
        test_invalid_input,
        test_restart_preserves_data,
        test_eof_saves_data,
        test_corrupted_json,
    ]

    passed = 0

    try:
        for test in tests:
            try:
                test()
            except Exception as exc:
                print(f"FAIL: {test.__name__}: {exc}")
            else:
                passed += 1
                print(f"PASS: {test.__name__}")
    finally:
        reset_test_file()

    failed = len(tests) - passed
    print(f"\nResults: {passed} passed, {failed} failed")

    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
