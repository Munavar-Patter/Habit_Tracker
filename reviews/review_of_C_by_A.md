# Review of `analytics.py` (Role C) by Role A

**Reviewer:** Karim Sayed Ahmad (Role A)  **Reviewed:** `analytics.py`  **Date:** 24.11.2026

## 1. Checks

* **Checker:** `python check_contract.py analytics full` gives `Result: 16 passed, 0 failed`.
* **Docstrings:** every function has a docstring, also the helpers `parse_date` and `_get_valid_dates`.
* **Data not changed:** no function changes `data`. `_get_valid_dates` builds a new `set` and returns `sorted(...)`, so the log in `data` stays as it is. The checker test "the functions do not change the data" passes.
* **PEP8:** `pycodestyle analytics.py` shows 13 warnings: only one blank line between functions (needs two), spaces on empty lines (lines 38, 44, 59), three lines longer than 79 characters (lines 41, 77, 95) and no new line at the end of the file.
* **Inputs I tried to break the code:**
  1. A log that is `None` (`data["log"]["1"] = None`): `current_streak` **crashes** with `TypeError: 'NoneType' object is not iterable`. In `main.py`, option 5 then prints `Operation failed: 'NoneType' object is not iterable`.
  2. A log that is a text instead of a list (`data["log"]["1"] = "2026-11-20"`): no crash, the function loops over the characters, `parse_date` rejects each one and the result is 0.
  3. `completion_rate(data, "1", "7")` with `days` as text: **crashes** with `TypeError` at `days <= 0`.
  4. A number id (`current_streak(data, 1)`) and empty data (`weekly_summary({"habits": {}, "log": {}})`): no crash, the results are `0` and `{}`.

## 2. Understanding

* **`current_streak(data, habit_id)`:** it first gets the clean dates of the habit as a set. If today is done, it starts counting at today; if not, it starts at yesterday; if neither is done, the streak is 0. Then it goes back one day at a time with `timedelta(days=1)` and adds 1 while that day is in the set.
* **`longest_streak(data, habit_id)`:** it walks through the sorted dates. When a date is exactly one day after the previous date, the current run grows by 1; otherwise the run starts again at 1. It keeps the biggest run in `max_streak` and returns it.

## 3. Improvements

1. **`_get_valid_dates`, line 22:** check the type of the log before the loop, for example `if not isinstance(raw_log, list): return []`. Why: a broken data file with `null` as a log makes options 5 and 6 of the app fail (input 1 above).
2. **`completion_rate`, line 78:** check that `days` is a whole number (`isinstance(days, int)`) and return `0.0` otherwise. Why: a wrong type now crashes instead of giving `0.0` (input 3 above).
3. **PEP8 in the whole file:** two blank lines between functions, no spaces on empty lines, split the three long lines and add a new line at the end. Why: the handout asks for PEP8, and it makes the file easier to read.

## 4. Good point

`_get_valid_dates` is a good idea: format check, future dates, duplicates and sorting are done in one place, and all four contract functions use it. So every function treats bad log entries the same way, and none of them changes `data`.
