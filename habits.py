"""habits.py (Role B): add, remove, list and mark habits."""

import datetime
import sys


def parse_date(text):
    """Return a datetime.date for 'YYYY-MM-DD', or None if invalid."""
    if not isinstance(text, str) or len(text) != 10:
        return None
    try:
        return datetime.datetime.strptime(text, "%Y-%m-%d").date()
    except ValueError:
        return None


def _is_valid(data):
    """Return True if data has a 'habits' dict and a 'log' dict."""
    return (isinstance(data, dict)
            and isinstance(data.get("habits"), dict)
            and isinstance(data.get("log"), dict))


class MarkEvents:
    """Observer: tells listeners after every successful mark."""

    def __init__(self):
        """Start with no listeners."""
        self.listeners = []

    def subscribe(self, listener):
        """Add a function called as listener(habit_id, date).

        Return False if it is not callable or already subscribed.
        """
        if not callable(listener) or listener in self.listeners:
            return False
        self.listeners.append(listener)
        return True

    def unsubscribe(self, listener):
        """Remove a listener. Return False if it was not subscribed."""
        if listener in self.listeners:
            self.listeners.remove(listener)
            return True
        return False

    def notify(self, habit_id, date):
        """Tell all listeners that a habit was marked.

        A listener that raises an error must not break mark_done,
        so the error is reported and the other listeners still run.
        """
        for listener in list(self.listeners):
            try:
                listener(habit_id, date)
            except Exception as error:  # a bad listener must not crash us
                print(f"Listener error: {error}", file=sys.stderr)


mark_events = MarkEvents()


def add_habit(data, name):
    """Add a habit and return its new id as text.

    The name is stripped of spaces. If the name is empty (or not text),
    or data is malformed, nothing is added and "" is returned.
    The new id is the highest numeric id plus 1 ("1" in empty data).
    The creation date is today.
    """
    if not _is_valid(data) or not isinstance(name, str):
        return ""
    name = name.strip()
    if name == "":
        return ""
    highest = 0
    for existing_id in data["habits"]:
        if isinstance(existing_id, str) and existing_id.isdecimal():
            highest = max(highest, int(existing_id))
    new_id = str(highest + 1)
    data["habits"][new_id] = {
        "name": name,
        "created": datetime.date.today().isoformat(),
    }
    return new_id


def remove_habit(data, habit_id):
    """Remove a habit and its log. Return False if the id does not exist."""
    if not _is_valid(data) or not isinstance(habit_id, str):
        return False
    if habit_id not in data["habits"]:
        return False
    del data["habits"][habit_id]
    data["log"].pop(habit_id, None)
    return True


def list_habits(data):
    """Return a list of (id, name) pairs in the stored order.
    A broken habit entry is skipped so that one damaged habit
    does not break the whole list.
    """
    if not _is_valid(data):
        return []
    result = []
    for habit_id, info in data["habits"].items():
        if isinstance(info, dict) and isinstance(info.get("name"), str):
            result.append((habit_id, info["name"]))
    return result


def mark_done(data, habit_id, date):
    """Add a date (YYYY-MM-DD) to a habit's log.

    Return False if the id is unknown, the date is invalid, the date is in
    the future, the date is already logged or the log is broken.
    Otherwise return True.
    """
    if not _is_valid(data) or not isinstance(habit_id, str):
        return False
    if habit_id not in data["habits"]:
        return False
    parsed = parse_date(date)
    if parsed is None:
        return False
    if parsed > datetime.date.today():
        return False
    dates = data["log"].setdefault(habit_id, [])
    if not isinstance(dates, list):
        return False
    if date in dates:
        return False
    dates.append(date)
    mark_events.notify(habit_id, date)
    return True
