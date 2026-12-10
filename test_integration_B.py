"""test_integration_B.py: integration tests for Role B."""
import datetime
import os

import analytics
import habits
import reports
import storage

TODAY = datetime.date.today().isoformat()
TEMP_FILE = "_test_int_B.json"


def cleanup():
    """Remove the temporary file if it exists."""
    if os.path.exists(TEMP_FILE):
        os.remove(TEMP_FILE)


def test_marked_habit_has_streak():
    """A habit marked today has a streak of 1 in analytics."""
    data = {"habits": {}, "log": {}}
    habit_id = habits.add_habit(data, "Read")
    assert habits.mark_done(data, habit_id, TODAY) is True
    assert analytics.current_streak(data, habit_id) == 1


def test_removed_habit_gone_from_summary_and_report():
    """A removed habit disappears, the other one stays."""
    data = {"habits": {}, "log": {}}
    keep = habits.add_habit(data, "Keepme")
    drop = habits.add_habit(data, "Dropme")
    assert habits.mark_done(data, keep, TODAY) is True
    assert habits.mark_done(data, drop, TODAY) is True
    assert habits.remove_habit(data, drop) is True
    assert drop not in data["habits"]
    assert drop not in data["log"]
    summary = analytics.weekly_summary(data)
    report = reports.build_report(data)
    assert drop not in summary
    assert summary[keep] == 1
    assert "Dropme" not in report
    assert "Keepme" in report


def test_same_date_twice_does_not_inflate_analytics():
    """A second mark on the same date fails and changes no number."""
    data = {"habits": {}, "log": {}}
    habit_id = habits.add_habit(data, "Read")
    assert habits.mark_done(data, habit_id, TODAY) is True
    assert habits.mark_done(data, habit_id, TODAY) is False
    assert data["log"][habit_id].count(TODAY) == 1
    assert analytics.weekly_summary(data)[habit_id] == 1
    assert analytics.current_streak(data, habit_id) == 1


def test_ids_are_text_after_save_and_load():
    """Habit ids stay text after storage.save_data and load_data."""
    cleanup()
    try:
        data = {"habits": {}, "log": {}}
        habit_id = habits.add_habit(data, "Swim")
        habits.mark_done(data, habit_id, TODAY)
        assert storage.save_data(data, TEMP_FILE) is True
        loaded = storage.load_data(TEMP_FILE)
    finally:
        cleanup()
    assert all(isinstance(key, str) for key in loaded["habits"])
    assert loaded["habits"][habit_id]["name"] == "Swim"
    assert loaded["log"][habit_id] == [TODAY]


def test_observer_counts_marks_with_real_modules():
    """A listener counts only the marks that really went into the data."""
    data = {"habits": {}, "log": {}}
    habit_id = habits.add_habit(data, "Read")
    marks = []

    def listener(hid, date):
        marks.append((hid, date))

    habits.mark_events.subscribe(listener)
    try:
        habits.mark_done(data, habit_id, TODAY)
        habits.mark_done(data, habit_id, TODAY)   # duplicate, no event
    finally:
        habits.mark_events.unsubscribe(listener)
    assert marks == [(habit_id, TODAY)]
    assert analytics.weekly_summary(data)[habit_id] == len(marks)


if __name__ == "__main__":
    test_marked_habit_has_streak()
    test_removed_habit_gone_from_summary_and_report()
    test_same_date_twice_does_not_inflate_analytics()
    test_ids_are_text_after_save_and_load()
    test_observer_counts_marks_with_real_modules()
    print("All integration tests passed")
