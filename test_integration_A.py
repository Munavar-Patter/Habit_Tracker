"""test_integration_A.py: storage.py together with habits.py (Role A).

Run with: python test_integration_A.py
"""

import datetime
import os

import habits
import storage

JSON_FILE = "_test_int_A.json"
CSV_FILE = "_test_int_A.csv"
TODAY = datetime.date.today()
DAY_1 = TODAY.isoformat()
DAY_2 = (TODAY - datetime.timedelta(days=1)).isoformat()
DAY_3 = (TODAY - datetime.timedelta(days=2)).isoformat()


def build_data():
    """Build data with the functions of habits.py."""
    data = {"habits": {}, "log": {}}
    read_id = habits.add_habit(data, "Read")
    run_id = habits.add_habit(data, "Run")
    habits.mark_done(data, read_id, DAY_1)
    habits.mark_done(data, read_id, DAY_2)
    habits.mark_done(data, run_id, DAY_3)
    return data, read_id, run_id


def cleanup():
    """Delete the files made by the tests."""
    for name in [JSON_FILE, CSV_FILE]:
        if os.path.exists(name):
            os.remove(name)


def test_data_from_habits_survives_save_and_load():
    data, read_id, run_id = build_data()
    assert isinstance(read_id, str)
    assert storage.save_data(data, JSON_FILE) is True
    loaded = storage.load_data(JSON_FILE)
    assert loaded == data
    assert read_id in loaded["habits"]


def test_csv_has_one_row_for_every_marked_date():
    data, read_id, run_id = build_data()
    assert storage.export_csv(data, CSV_FILE) is True
    with open(CSV_FILE, encoding="utf-8") as file:
        lines = file.read().splitlines()
    assert lines[0] == "habit_id,name,date"
    assert len(lines) - 1 == 3
    assert read_id + ",Read," + DAY_1 in lines
    assert run_id + ",Run," + DAY_3 in lines


def test_app_can_go_on_after_a_broken_file():
    with open(JSON_FILE, "w", encoding="utf-8") as file:
        file.write("{this is not json")
    data = storage.load_data(JSON_FILE)
    assert data == {"habits": {}, "log": {}}
    new_id = habits.add_habit(data, "Read")
    assert new_id == "1"
    assert data["habits"]["1"]["name"] == "Read"


test_data_from_habits_survives_save_and_load()
test_csv_has_one_row_for_every_marked_date()
test_app_can_go_on_after_a_broken_file()
cleanup()
print("Integration test A passed")
