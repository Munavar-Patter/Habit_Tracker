"""test_analytics.py - Unit tests for Role C (analytics.py)."""

import copy
import datetime
import analytics


def _day(days_ago):
    """Return ISO date string relative to today."""
    delta = datetime.timedelta(days=days_ago)
    return (datetime.date.today() - delta).isoformat()


def test_parse_date():
    """Verify valid dates parse and invalid inputs return None."""
    assert analytics.parse_date("2026-11-29") == datetime.date(2026, 11, 29)
    assert analytics.parse_date("2026-02-29") is None
    assert analytics.parse_date("2026-1-5") is None
    assert analytics.parse_date("not-a-date") is None
    assert analytics.parse_date(None) is None
    assert analytics.parse_date(20261129) is None


def test_get_valid_dates():
    """Verify filtering, deduplication, sorting, and missing keys."""
    future_delta = datetime.timedelta(days=1)
    future = (datetime.date.today() + future_delta).isoformat()
    data = {
        "habits": {"1": {"name": "Read"}},
        "log": {
            "1": [_day(0), _day(2), _day(2), _day(1), future, "bad-date"],
        },
    }
    expected = [
        datetime.date.today() - datetime.timedelta(days=2),
        datetime.date.today() - datetime.timedelta(days=1),
        datetime.date.today(),
    ]
    assert analytics.get_valid_dates(data, "1") == expected
    assert analytics.get_valid_dates(data, "missing_habit") == []
    assert analytics.get_valid_dates({}, "1") == []


def test_current_streak_today():
    """Verify consecutive streak ending today."""
    data = {
        "habits": {
            "1": {"name": "Read_Python_Codes", "created": "2026-11-26"}
        },
        "log": {"1": [_day(1), _day(0)]},
    }
    assert analytics.current_streak(data, "1") == 2


def test_current_streak_ended_yesterday():
    """Verify streak ending yesterday counts when today is not logged yet."""
    data = {
        "habits": {
            "1": {"name": "Read_Python_Codes", "created": "2026-01-01"}
        },
        "log": {"1": [_day(3), _day(2), _day(1)]},
    }
    assert analytics.current_streak(data, "1") == 3


def test_current_streak_broken_and_unknown():
    """Verify broken streaks and unknown IDs return 0."""
    data = {
        "habits": {
            "1": {"name": "Read_Python_Codes", "created": "2026-01-01"}
        },
        "log": {"1": [_day(3)], "999": [_day(0)]},
    }
    assert analytics.current_streak(data, "1") == 0
    assert analytics.current_streak(data, "999") == 0


def test_longest_streak_unsorted_and_gaps():
    """Verify longest streak handles unsorted logs with gaps."""
    data = {
        "habits": {"1": {"name": "Run", "created": "2026-01-01"}},
        "log": {
            "1": [
                "2026-10-01",
                "2026-10-08",
                "2026-10-03",
                "2026-10-04",
                "2026-10-02",
            ]
        },
    }
    assert analytics.longest_streak(data, "1") == 4


def test_completion_rate_edges():
    """Verify completion rate handles zero days, valid windows, and floats."""
    data = {
        "habits": {"1": {"name": "Meditate", "created": "2026-01-01"}},
        "log": {"1": [_day(0), _day(2), _day(5)]},
    }
    assert analytics.completion_rate(data, "1", 0) == 0.0
    assert analytics.completion_rate(data, "1", -3) == 0.0
    assert abs(analytics.completion_rate(data, "1", 10) - 0.3) < 1e-6


def test_weekly_summary_dirty_data_and_immutability():
    """Verify bad/future dates are ignored and data is not mutated."""
    future_delta = datetime.timedelta(days=2)
    future = (datetime.date.today() + future_delta).isoformat()
    data = {
        "habits": {
            "1": {"name": "Outing", "created": "2026-01-01"},
            "2": {"name": "Nagging", "created": "2026-01-01"},
        },
        "log": {
            "1": [_day(0), _day(0), _day(2), "not-a-date", future],
            "99": [_day(0)],
        },
    }
    snapshot = copy.deepcopy(data)

    summary = analytics.weekly_summary(data)
    assert summary == {"1": 2, "2": 0}
    assert analytics.current_streak(data, "1") == 1
    assert data == snapshot


if __name__ == "__main__":
    test_parse_date()
    test_get_valid_dates()
    test_current_streak_today()
    test_current_streak_ended_yesterday()
    test_current_streak_broken_and_unknown()
    test_longest_streak_unsorted_and_gaps()
    test_completion_rate_edges()
    test_weekly_summary_dirty_data_and_immutability()
    print("All analytics unit tests passed")
