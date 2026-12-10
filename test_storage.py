"""test_storage.py: unit tests for storage.py (Role A).

Run with: python test_storage.py
"""

import os

import storage

JSON_FILE = "_test_unit_storage.json"
CSV_FILE = "_test_unit_storage.csv"
EMPTY = {"habits": {}, "log": {}}


def make_data():
    """Return a small data dictionary for the tests."""
    return {
        "habits": {
            "1": {"name": "Read", "created": "2026-11-01"},
            "2": {"name": "Run, slowly", "created": "2026-11-02"},
        },
        "log": {"1": ["2026-11-03", "2026-11-02"], "99": ["2026-11-03"]},
    }


def write_text(text):
    """Write text into the test JSON file."""
    with open(JSON_FILE, "w", encoding="utf-8") as file:
        file.write(text)


def cleanup():
    """Delete the files made by the tests."""
    for name in [JSON_FILE, CSV_FILE]:
        if os.path.exists(name):
            os.remove(name)


def test_missing_file_gives_empty_data():
    assert storage.load_data("_test_unit_no_such_file.json") == EMPTY


def test_broken_files_give_empty_data():
    for text in ["", "{not json", "[1, 2, 3]", '{"habits": {}}',
                 '{"habits": [], "log": []}']:
        write_text(text)
        assert storage.load_data(JSON_FILE) == EMPTY


def test_load_returns_a_new_dictionary_every_time():
    first = storage.load_data("_test_unit_no_such_file.json")
    first["habits"]["1"] = {"name": "Read", "created": "2026-11-01"}
    second = storage.load_data("_test_unit_no_such_file.json")
    assert second == EMPTY


def test_save_then_load_gives_the_same_data():
    data = make_data()
    assert storage.save_data(data, JSON_FILE) is True
    assert storage.load_data(JSON_FILE) == data


def test_save_returns_false_for_a_missing_folder():
    data = make_data()
    assert storage.save_data(data, "_test_unit_no_folder/x.json") is False


def test_export_csv_writes_header_and_one_row_per_date():
    data = make_data()
    assert storage.export_csv(data, CSV_FILE) is True
    with open(CSV_FILE, encoding="utf-8") as file:
        lines = file.read().splitlines()
    assert lines[0] == "habit_id,name,date"
    # Habit "1" has 2 dates. The log of id "99" is skipped (not a habit).
    assert lines[1:] == ["1,Read,2026-11-03", "1,Read,2026-11-02"]


def test_export_csv_returns_false_for_a_missing_folder():
    data = make_data()
    assert storage.export_csv(data, "_test_unit_no_folder/x.csv") is False


def test_invalid_data_is_not_saved_or_exported():
    cleanup()
    assert storage.save_data([1, 2, 3], JSON_FILE) is False
    assert storage.export_csv({"habits": {}}, CSV_FILE) is False
    assert not os.path.exists(JSON_FILE)
    assert not os.path.exists(CSV_FILE)


def test_export_csv_skips_a_log_that_is_not_a_list():
    data = make_data()
    data["log"]["2"] = "2026-11-03"
    assert storage.export_csv(data, CSV_FILE) is True
    with open(CSV_FILE, encoding="utf-8") as file:
        lines = file.read().splitlines()
    # Only the 2 dates of habit "1"; the text log of habit "2" is skipped.
    assert len(lines) == 3


def test_load_skips_bad_habits_and_keeps_the_others():
    text = ('{"habits": {"1": {"name": "Read"}, "2": "Run", "3": {}},'
            ' "log": {"1": ["2026-11-03"], "2": ["2026-11-03"],'
            ' "3": ["2026-11-03"]}}')
    write_text(text)
    data = storage.load_data(JSON_FILE)
    # Habit "2" is a text and habit "3" has no name: both are removed,
    # with their dates. Habit "1" is kept.
    assert data == {"habits": {"1": {"name": "Read"}},
                    "log": {"1": ["2026-11-03"]}}


test_missing_file_gives_empty_data()
test_broken_files_give_empty_data()
test_load_returns_a_new_dictionary_every_time()
test_save_then_load_gives_the_same_data()
test_save_returns_false_for_a_missing_folder()
test_export_csv_writes_header_and_one_row_per_date()
test_export_csv_returns_false_for_a_missing_folder()
test_invalid_data_is_not_saved_or_exported()
test_export_csv_skips_a_log_that_is_not_a_list()
test_load_skips_bad_habits_and_keeps_the_others()
cleanup()
print("All tests passed")
