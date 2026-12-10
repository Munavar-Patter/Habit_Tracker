# Peer Review of Role A (`storage.py`) by Role C

## 1. Checks
- **PEP8 & Readability:** Very clean and easy to follow. Indentation, naming, imports (`csv`, `json`), and function sizes all look solid.
- **Docstrings:** Every helper and public function has a clear docstring explaining what it expects and returns.
- **Data Mutation:** Nothing mutates the passed-in `data` dictionary unexpectedly.
- **Inputs Tested to Break the Code:**
  1. **`load_data("missing_folder/test.json")` (missing file):** Handled cleanly—caught `OSError` and fell back to `{"habits": {}, "log": {}}`.
  2. **`load_data` with valid JSON in the wrong shape (e.g., `["a", "b"]`):** Handled cleanly—`_is_valid` caught it and returned empty data instead of crashing.
  3. **`export_csv` when `data["log"]["1"]` is `None` (verified fixed):** Testing this earlier caught a `TypeError` that left an empty CSV behind, which prompted Role A to add `if not isinstance(dates, list): continue`. Verified working now—non-list logs are skipped smoothly without blowing up.
  4. **`export_csv` when a habit entry is missing `"name"` (e.g., `data["habits"]["1"] = {}`):** Caught `KeyError` and returned `False`, though it still opened the file and wrote the header row first, leaving a header-only CSV on disk.

## 2. Understanding
- **`load_data(path)`:** Reads the JSON file and returns the habit data dict. If the file doesn't exist, isn't valid JSON, or doesn't have `"habits"` and `"log"` dicts, it safely falls back to `{"habits": {}, "log": {}}`.
- **`export_csv(data, path)`:** Checks `_is_valid(data)`, writes `habit_id,name,date`, and loops through habits and their logged dates in stored order (skipping missing logs, unknown IDs, or non-list log values), returning `True` when it succeeds and `False` if something goes wrong.

## 3. Improvements
1. **Check habit `"name"` before opening the CSV file in `export_csv`:**
   - *Where:* `_is_valid(data)` or right before `open()` in `export_csv`.
   - *What to change:* Make sure habit entries are dicts with a string `"name"` before opening the file for writing.
   - *Why:* Top-level `_is_valid(data)` already stops empty files when `"habits"` or `"log"` is bad, so checking `"name"` upfront avoids leaving a header-only CSV file behind when `KeyError` is caught.
2. **Enforce `str` habit IDs and `YYYY-MM-DD` date items:**
   - *Where:* `_is_valid(data)` and inside the `for date in dates:` loop in `export_csv`.
   - *What to change:* Check that keys in `habits`/`log` are strings (`"1"`, `"2"`) and that items inside `dates` are 10-character `YYYY-MM-DD` strings.
   - *Why:* Non-list logs are already skipped nicely, so checking individual items inside `dates` (like `None` or `123`) and string IDs keeps everything aligned with our shared data format.

## 4. Good Points
- **Solid safety net and fixes:** `_is_valid` and `_empty_data` keep `load_data` from crashing, checking `_is_valid(data)` upfront in `save_data` and `export_csv` avoids writing broken files, and the recent guard on non-list `dates` plus `return True` at the end of `export_csv` makes it much more reliable.

## 5. Integration Notes
- **Stub Observation:** `test_integration_C.py` used to fail against the stub `load_data`, and now cross-module save/load works properly with the full implementation.
- **Change:** Validate habit `"name"` values before opening the CSV file in `export_csv`, and keep enforcing string habit IDs and `YYYY-MM-DD` date strings per the shared spec.
- **Do NOT Change:** Keep `_is_valid(data)` at the start of `save_data` and `export_csv`, keep `data["log"].get(habit_id, [])` for uncompleted habits, keep original log date ordering in `export_csv` (no sorting), keep returning empty data on missing files in `load_data`, and keep `ensure_ascii=False` in `save_data`.