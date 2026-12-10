"""Integration tests for Role D: Reports and Charts."""

import datetime
import os
import re

import habits
import storage
import analytics
import reports


TEST_DATA_FILE = "_test_int_D.json"
TEST_REPORT_FILE = "_test_int_D.txt"


def test_report_matches_habits_storage_and_analytics():
    """Check duplicate names, saved data and weekly report counts."""

    data = {"habits": {}, "log": {}}

    # Create two habits with the same name.
    first_id = habits.add_habit(data, "Read")
    second_id = habits.add_habit(data, "Read")

    assert first_id == "1"
    assert second_id == "2"

    today = datetime.date.today()

    # First habit: 9 completed days in total,
    # with 4 completed days in the last 7 days.
    first_offsets = (0, 1, 2, 3, 7, 8, 9, 10, 11)

    for offset in first_offsets:
        done_date = today - datetime.timedelta(days=offset)
        date_text = done_date.strftime("%Y-%m-%d")

        assert habits.mark_done(data, first_id, date_text) is True

    # Second habit: 3 completed days, all within the last 7 days.
    second_offsets = (0, 2, 4)

    for offset in second_offsets:
        done_date = today - datetime.timedelta(days=offset)
        date_text = done_date.strftime("%Y-%m-%d")

        assert habits.mark_done(data, second_id, date_text) is True

    try:
        # Save the data using Role A.
        assert storage.save_data(data, TEST_DATA_FILE) is True

        # Load the saved data again.
        loaded = storage.load_data(TEST_DATA_FILE)

        # Check that both habits survived saving and loading.
        assert first_id in loaded["habits"]
        assert second_id in loaded["habits"]

        # Build the report using Role D.
        report = reports.build_report(loaded)

        # Both habits must appear, even though their names are identical.
        assert f"Read (ID: {first_id})" in report
        assert f"Read (ID: {second_id})" in report

        # Get the expected weekly numbers from Role C.
        weekly = analytics.weekly_summary(loaded)

        # Check the exact weekly count for each habit.
        for habit_id in (first_id, second_id):

            expected = weekly[habit_id]

            matching_lines = [
                line for line in report.splitlines()
                if f"Read (ID: {habit_id})" in line
            ]

            assert len(matching_lines) == 1

            assert re.search(
                rf"Last 7 days:\s*{expected}\b",
                matching_lines[0]
            )

        # Check the first habit's total completed days.
        first_line = [
            line for line in report.splitlines()
            if f"Read (ID: {first_id})" in line
        ][0]

        assert re.search(r"Total days:\s*9\b", first_line)
        assert re.search(r"Last 7 days:\s*4\b", first_line)

    finally:
        if os.path.exists(TEST_DATA_FILE):
            os.remove(TEST_DATA_FILE)


def test_removed_habit_disappears_from_report():
    """Check that removing a habit removes it from the report."""

    data = {"habits": {}, "log": {}}

    first_id = habits.add_habit(data, "Exercise")
    second_id = habits.add_habit(data, "Read")

    assert first_id == "1"
    assert second_id == "2"

    # Both habits should initially appear.
    report_before = reports.build_report(data)

    assert "Exercise" in report_before
    assert "Read" in report_before

    # Remove the first habit.
    assert habits.remove_habit(data, first_id) is True

    # Generate the report again.
    report_after = reports.build_report(data)

    # The removed habit must disappear.
    assert "Exercise" not in report_after

    # The other habit must remain.
    assert "Read (ID: 2)" in report_after

    # The removed habit must also disappear from weekly_summary.
    weekly = analytics.weekly_summary(data)

    assert first_id not in weekly
    assert second_id in weekly


def test_empty_report_and_save_report():
    """Check empty data and saving and reading back a report."""

    data = {"habits": {}, "log": {}}

    # Check that an empty report works.
    report = reports.build_report(data)

    assert "HABIT TRACKER REPORT" in report
    assert "No habits found." in report
    assert "No data." in report

    try:
        # Save the report using Role D.
        assert reports.save_report(report, TEST_REPORT_FILE) is True

        # Read the report.
        with open(
            TEST_REPORT_FILE, "r", encoding="utf-8"
        ) as saved_file:
            saved_text = saved_file.read()

        # The saved text must be exactly the same.
        assert saved_text == report

    finally:
        if os.path.exists(TEST_REPORT_FILE):
            os.remove(TEST_REPORT_FILE)


if __name__ == "__main__":
    test_report_matches_habits_storage_and_analytics()
    test_removed_habit_disappears_from_report()
    test_empty_report_and_save_report()

    print("All Role D integration tests passed.")
