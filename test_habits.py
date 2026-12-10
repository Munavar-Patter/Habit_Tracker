"""test_habits.py: unit tests for habits.py (Role B)."""

import datetime

import habits

TODAY = datetime.date.today().isoformat()
PAST = (datetime.date.today() - datetime.timedelta(days=20)).isoformat()
FUTURE = (datetime.date.today() + datetime.timedelta(days=1)).isoformat()
BAD_DATES = ["2026-1-5", "20261005", "2026-W41-1", "05.01.2026",
             "2026-02-30", ""]


def make_data():
    """Return a small data dictionary with three habits."""
    return {
        "habits": {
            "1": {"name": "Read", "created": PAST},
            "2": {"name": "Run", "created": PAST},
            "10": {"name": "Swim", "created": PAST},
        },
        "log": {"1": [PAST], "2": [PAST]},
    }


# ---------- add_habit
def test_add_habit_stores_name_and_created_date():
    """add_habit saves the name and today's date, and returns id "1"."""
    data = {"habits": {}, "log": {}}
    habit_id = habits.add_habit(data, "Read")
    assert habit_id == "1"
    assert data["habits"]["1"]["name"] == "Read"
    assert data["habits"]["1"]["created"] == TODAY


def test_add_habit_strips_spaces():
    """add_habit removes spaces at the start and end of the name."""
    data = {"habits": {}, "log": {}}
    habit_id = habits.add_habit(data, "  Read  ")
    assert data["habits"][habit_id]["name"] == "Read"


def test_add_habit_blank_name_adds_nothing():
    """A blank name returns "" and adds no habit."""
    data = make_data()
    assert habits.add_habit(data, "   ") == ""
    assert len(data["habits"]) == 3


def test_add_habit_new_id_is_highest_plus_one():
    """The new id is the highest number id plus 1 (text ids are ignored)."""
    data = make_data()
    data["habits"]["abc"] = {"name": "Other", "created": PAST}
    assert habits.add_habit(data, "Stretch") == "11"


def test_add_habit_same_name_gets_different_ids():
    """Two habits with the same name get two different ids."""
    data = {"habits": {}, "log": {}}
    first = habits.add_habit(data, "Read")
    second = habits.add_habit(data, "Read")
    assert first != second
    assert len(data["habits"]) == 2


def test_add_habit_name_that_is_not_text_returns_empty():
    """A name that is not text returns "" and adds nothing."""
    data = {"habits": {}, "log": {}}
    assert habits.add_habit(data, None) == ""
    assert habits.add_habit(data, 5) == ""
    assert data["habits"] == {}


def test_add_habit_ignores_strange_digit_ids():
    """An id like "²" is not used when looking for the highest id."""
    data = {"habits": {"²": {"name": "X", "created": PAST}}, "log": {}}
    assert habits.add_habit(data, "Read") == "1"


# ---------- remove_habit
def test_remove_habit_removes_habit_and_log():
    """remove_habit deletes the habit and its log and returns True."""
    data = make_data()
    assert habits.remove_habit(data, "1") is True
    assert "1" not in data["habits"]
    assert "1" not in data["log"]


def test_remove_habit_keeps_other_habits():
    """Removing one habit leaves the other habits and logs unchanged."""
    data = make_data()
    habits.remove_habit(data, "1")
    assert "2" in data["habits"]
    assert data["log"]["2"] == [PAST]


def test_remove_habit_unknown_id_returns_false():
    """An unknown id returns False and removes nothing."""
    data = make_data()
    assert habits.remove_habit(data, "999") is False
    assert len(data["habits"]) == 3


# ---------- list_habits
def test_list_habits_returns_id_name_pairs():
    """list_habits returns (id, name) pairs for every habit."""
    data = make_data()
    items = habits.list_habits(data)
    assert len(items) == 3
    assert ("1", "Read") in items


def test_list_habits_keeps_stored_order():
    """The ids come back in stored order, so "10" is after "2"."""
    data = make_data()
    ids = [item[0] for item in habits.list_habits(data)]
    assert ids == ["1", "2", "10"]


def test_list_habits_skips_broken_entries():
    """A habit entry that is broken is skipped and does not crash."""
    data = make_data()
    data["habits"]["3"] = "Read"  # not a dict
    data["habits"]["4"] = {"created": PAST}  # no name
    ids = [item[0] for item in habits.list_habits(data)]
    assert ids == ["1", "2", "10"]


# ---------- mark_done
def test_mark_done_adds_date_to_log():
    """mark_done adds a valid date to the log and returns True."""
    data = make_data()
    assert habits.mark_done(data, "1", TODAY) is True
    assert TODAY in data["log"]["1"]


def test_mark_done_same_date_twice_returns_false():
    """The same date a second time returns False and is saved once."""
    data = make_data()
    habits.mark_done(data, "1", TODAY)
    assert habits.mark_done(data, "1", TODAY) is False
    assert data["log"]["1"].count(TODAY) == 1


def test_mark_done_works_for_habit_without_log():
    """A habit without a log entry gets one when it is marked."""
    data = make_data()
    assert "10" not in data["log"]
    assert habits.mark_done(data, "10", TODAY) is True
    assert data["log"]["10"] == [TODAY]


def test_mark_done_unknown_id_returns_false():
    """An unknown habit id returns False."""
    data = make_data()
    assert habits.mark_done(data, "999", TODAY) is False


def test_mark_done_invalid_date_returns_false():
    """Every wrong date format returns False and the log stays the same."""
    data = make_data()
    for bad_date in BAD_DATES:
        assert habits.mark_done(data, "1", bad_date) is False
    assert data["log"]["1"] == [PAST]


def test_mark_done_future_date_returns_false():
    """A date after today returns False and is not saved."""
    data = make_data()
    assert habits.mark_done(data, "1", FUTURE) is False
    assert FUTURE not in data["log"]["1"]


def test_mark_done_habit_id_that_is_not_text_returns_false():
    """An id that is not text returns False."""
    data = make_data()
    assert habits.mark_done(data, None, TODAY) is False
    assert habits.mark_done(data, ["1"], TODAY) is False
    assert habits.mark_done(data, 1, TODAY) is False


# ---------- parse_date
def test_parse_date_valid_and_invalid():
    """parse_date accepts real dates and returns None for bad input."""
    assert habits.parse_date("2026-02-28") is not None
    assert habits.parse_date("2026-02-30") is None
    assert habits.parse_date(20261005) is None


# ---------- observer
def test_observer_is_told_after_successful_mark():
    """A listener is called once after a successful mark."""
    data = make_data()
    calls = []

    def listener(habit_id, date):
        calls.append((habit_id, date))

    habits.mark_events.subscribe(listener)
    try:
        habits.mark_done(data, "1", TODAY)
    finally:
        habits.mark_events.unsubscribe(listener)
    assert calls == [("1", TODAY)]


def test_observer_not_told_when_mark_fails():
    """A listener is not called when mark_done returns False."""
    data = make_data()
    calls = []

    def listener(habit_id, date):
        calls.append((habit_id, date))

    habits.mark_events.subscribe(listener)
    try:
        habits.mark_done(data, "1", PAST)      # already logged
        habits.mark_done(data, "999", TODAY)   # unknown id
        habits.mark_done(data, "1", FUTURE)    # future date
        habits.mark_done(data, "1", "bad")     # invalid date
    finally:
        habits.mark_events.unsubscribe(listener)
    assert calls == []


def test_subscribe_rejects_non_callable_and_duplicates():
    """subscribe refuses non-callable and repeated listeners."""
    def listener(habit_id, date):
        pass

    assert habits.mark_events.subscribe("not a function") is False
    assert habits.mark_events.subscribe(listener) is True
    try:
        assert habits.mark_events.subscribe(listener) is False
        assert habits.mark_events.listeners.count(listener) == 1
    finally:
        habits.mark_events.unsubscribe(listener)
    assert habits.mark_events.unsubscribe(listener) is False


def test_failing_listener_does_not_break_mark_done():
    """An error in one listener does not stop mark_done or the others."""
    data = make_data()
    calls = []

    def bad_listener(habit_id, date):
        raise RuntimeError("boom")

    def good_listener(habit_id, date):
        calls.append(habit_id)

    habits.mark_events.subscribe(bad_listener)
    habits.mark_events.subscribe(good_listener)
    try:
        assert habits.mark_done(data, "1", TODAY) is True
    finally:
        habits.mark_events.unsubscribe(bad_listener)
        habits.mark_events.unsubscribe(good_listener)
    assert calls == ["1"]
    assert TODAY in data["log"]["1"]


# ---------- broken data
def test_mark_done_log_that_is_not_a_list_returns_false():
    """A log that is not a list makes mark_done return False."""
    data = make_data()
    data["log"]["1"] = "2026-01-01"
    assert habits.mark_done(data, "1", TODAY) is False


def test_malformed_data_does_not_crash():
    """Broken data gives safe values and never crashes."""
    for bad in (None, {}, {"habits": []}, {"habits": {}, "log": None}):
        assert habits.add_habit(bad, "Read") == ""
        assert habits.remove_habit(bad, "1") is False
        assert habits.list_habits(bad) == []
        assert habits.mark_done(bad, "1", TODAY) is False


# ---------- run the tests
if __name__ == "__main__":
    for test_name, test_func in list(globals().items()):
        if test_name.startswith("test_") and callable(test_func):
            test_func()
    print("All tests passed")
