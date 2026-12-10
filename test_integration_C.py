"""test_integration_C.py - Integration tests for Role C and storage."""

import copy
import datetime
import os
import analytics
import habits
import storage

TEST_FILE = "_test_int_C.json"


def _day(days_ago):
    """Return ISO date string for `days_ago` relative to today."""
    delta = datetime.timedelta(days=days_ago)
    return (datetime.date.today() - delta).isoformat()


def test_unsorted_logs_streaks_summary_and_immutability():
    """Verify streaks, summary, and immutability with unsorted logs."""
    data = {"habits": {}, "log": {}}
    hid1 = habits.add_habit(data, "Code Python")
    hid2 = habits.add_habit(data, "Stretch")

    # Mark dates in unsorted order: 3d ago, today, 2d ago, yesterday
    unsorted_dates = [_day(3), _day(0), _day(2), _day(1)]
    for d_str in unsorted_dates:
        assert habits.mark_done(data, hid1, d_str) is True

    # Force unsorted order if mark_done sorted entries
    if data["log"][hid1] == sorted(data["log"][hid1]):
        data["log"][hid1] = list(unsorted_dates)
    assert data["log"][hid1] != sorted(data["log"][hid1])

    snapshot = copy.deepcopy(data)

    # Verify streaks and weekly summary
    assert analytics.current_streak(data, hid1) == 4
    assert analytics.longest_streak(data, hid1) == 4
    assert analytics.current_streak(data, hid2) == 0
    assert analytics.longest_streak(data, hid2) == 0
    assert analytics.weekly_summary(data) == {hid1: 4, hid2: 0}
    assert abs(analytics.completion_rate(data, hid1, 10) - 0.4) < 1e-6

    # Verify analytics functions did not mutate data
    assert data == snapshot


def test_analytics_consistency_after_save_and_load():
    """Verify metrics match before and after storage save/load."""
    if os.path.exists(TEST_FILE):
        os.remove(TEST_FILE)

    try:
        data = {"habits": {}, "log": {}}
        h1 = habits.add_habit(data, "Read")
        h2 = habits.add_habit(data, "Gym")

        # 2-day streak ending yesterday for h1, broken log for h2
        habits.mark_done(data, h1, _day(2))
        habits.mark_done(data, h1, _day(1))
        habits.mark_done(data, h2, _day(5))

        expected_current = analytics.current_streak(data, h1)
        expected_longest = analytics.longest_streak(data, h1)
        expected_summary = analytics.weekly_summary(data)
        expected_rate = analytics.completion_rate(data, h2, 7)

        assert storage.save_data(data, TEST_FILE) is True
        loaded = storage.load_data(TEST_FILE)
        assert loaded == data, (
            f"storage.load_data did not return saved data: {loaded}"
        )

        assert analytics.current_streak(loaded, h1) == expected_current
        assert analytics.longest_streak(loaded, h1) == expected_longest
        assert analytics.weekly_summary(loaded) == expected_summary
        rate = analytics.completion_rate(loaded, h2, 7)
        assert abs(rate - expected_rate) < 1e-6
    finally:
        if os.path.exists(TEST_FILE):
            os.remove(TEST_FILE)


if __name__ == "__main__":
    test_unsorted_logs_streaks_summary_and_immutability()
    test_analytics_consistency_after_save_and_load()
    print("Integration test C passed")
