"""storage.py (Role A): save the habit data to disk and load it again."""

import csv
import json


def _empty_data():
    """Return a new, empty data dictionary."""
    return {"habits": {}, "log": {}}


def _is_valid(data):
    """Return True if data looks like {"habits": {...}, "log": {...}}."""
    if not isinstance(data, dict):
        return False
    if not isinstance(data.get("habits"), dict):
        return False
    if not isinstance(data.get("log"), dict):
        return False
    return True


def _remove_bad_habits(data):
    """Keep only the habits that are a dictionary with a "name".

    A bad habit is removed together with its dates in the log, so a new
    habit that later gets the same id does not start with old dates.
    The other habits are kept.
    """
    good_habits = {}
    for habit_id, habit in data["habits"].items():
        if isinstance(habit, dict) and "name" in habit:
            good_habits[habit_id] = habit
        else:
            data["log"].pop(habit_id, None)
    data["habits"] = good_habits


def load_data(path):
    """Read the JSON file at path and return the data dictionary.

    If the file is missing, empty, not valid JSON, or does not have the
    keys "habits" and "log" (both dictionaries), return new empty data.
    A single bad habit (not a dictionary, or without a "name") is
    skipped, and the other habits are kept. This function never crashes.
    """
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, ValueError, TypeError):
        return _empty_data()

    if not _is_valid(data):
        return _empty_data()
    _remove_bad_habits(data)
    return data


def save_data(data, path):
    """Write data to the JSON file at path.

    Return True if it worked and False if not (for example, when the
    folder does not exist). Data without the keys "habits" and "log"
    (both dictionaries) is not written, so no broken file is made.
    """
    if not _is_valid(data):
        return False
    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
    except (OSError, ValueError, TypeError):
        return False
    return True


def export_csv(data, path):
    """Write a CSV file with one row for each completed date.

    The header is habit_id,name,date. The dates of each habit are written
    in the order stored in the log. Log entries of ids that are not in
    data["habits"] are skipped, and so are logs that are not lists.
    Invalid data writes no file. Return True if it worked, False if not.
    """
    if not _is_valid(data):
        return False
    try:
        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["habit_id", "name", "date"])
            for habit_id, habit in data["habits"].items():
                dates = data["log"].get(habit_id, [])
                if not isinstance(dates, list):
                    continue
                for date in dates:
                    writer.writerow([habit_id, habit["name"], date])
    except (OSError, KeyError, TypeError, AttributeError):
        return False
    return True
