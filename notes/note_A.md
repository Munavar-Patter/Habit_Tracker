# Individual Note — Role A (Storage)

## 1. My role and what I built

I was Role A. My job was to save the shared `data` dictionary to disk and load it again. I built:

* **`storage.py`:** `load_data(path)` reads the JSON file and returns `data`. If the file is missing, empty, not valid JSON, or not a dictionary with `"habits"` and `"log"` (both dictionaries), it returns new empty data and never crashes. `save_data(data, path)` writes `data` as JSON and returns `True` or `False`. `export_csv(data, path)` writes `habits.csv` with the header `habit_id,name,date` and one row for each completed date. Three small helpers: `_empty_data()` gives a new empty dictionary on every call, `_is_valid(data)` checks the shape of the data, and `_remove_bad_habits(data)` removes a single habit that is not a dictionary with a `"name"` (and its dates), so the other habits are kept.
* **`test_storage.py`:** 10 unit tests (missing file, five kinds of broken files, a new dictionary on every call, save then load, missing folder, CSV header and rows, invalid data, a log that is not a list, a bad habit next to good ones).
* **`test_integration_A.py`:** 3 tests with `habits.py`: data built with `add_habit` and `mark_done` survives `save_data` and `load_data`, the CSV has one row for every marked date, and after a broken file `add_habit` still works.
* **Team tasks:** I created the private repository and invited the team, filled in `contract.md` (Sections 1, 3 and 5), added `.gitignore`, `.gitattributes`, `requirements.txt` (`matplotlib`, `pandas`, `numpy`) and the instructor's starter files, and added the instructors (`mobashgr`, `anilkeshav27`) as collaborators. During the Week 5 mini-integration my `storage.py` was still a stub, so the save and load tests failed; after I pushed the real file on 15.11 all integration tests passed.

## 2. What I had to learn on my own, and how

I started this module as a beginner (I studied pharmacy, not programming). I had to learn how to open files with `with open(...)`, the file modes `"r"` and `"w"`, `encoding="utf-8"`, how `json.load` and `json.dump` turn a file into a dictionary and back, why the `csv` module and `newline=""` are needed (a name with a comma, blank lines on Windows), and how `try/except` with `OSError` and `ValueError` stops the app from crashing. I also learned why `load_data` must return a new dictionary every time: the app changes the dictionary it gets. I learned this from the Week 5 lab notebook, the DataCamp course *Introduction to Python for Developers*, a YouTube Python course, the checker output and an AI assistant (see Section 4).

## 3. One bug I found and how I fixed it

**Bug:** Role C's review showed that `export_csv` opened the file before it checked the data. With invalid data it returned `False` but still left an empty CSV file on disk. Also, a log that was a text instead of a list (found by Role B in a broken data file) was looped over character by character.
**Fix:** `save_data` and `export_csv` now call `_is_valid(data)` first and return `False` before any file is opened. `export_csv` skips a log that is not a list. I added two unit tests for this, and the checker still gives 17 passed, 0 failed.

## 4. Tools I used and what for

* **Week 5 lab notebook and the handout:** for files, JSON, CSV and `try/except`, and for the exact rules of my functions.
* **`check_contract.py`:** to see which checks failed and to confirm the final result.
* **DataCamp and a YouTube course:** Python basics (loops, dictionaries, functions).
* **Claude (AI assistant):** it explained the concepts step by step, suggested a first version of `storage.py` and of my tests, and helped me write the changes after the review and the structure of this note and my review. I ran the checker and all tests myself, went through the code line by line, and I can explain every line.
* **Git and GitHub:** pull, commit and push.

## 5. Final outputs

`python check_contract.py storage full`

```text
storage.py
  PASS  load_data returns a dict
  PASS  a missing file gives empty data
  PASS  a broken file gives empty data
  PASS  an empty file gives empty data
  PASS  JSON with the wrong structure gives empty data
  PASS  JSON without the key 'log' gives empty data
  PASS  JSON where 'habits' or 'log' is not a dictionary gives empty data
  PASS  load_data returns a NEW empty dict on every call
  PASS  save_data returns True or False
  PASS  save then load gives the same data
  PASS  save_data returns False for a missing folder
  PASS  export_csv returns True or False
  PASS  the CSV header is habit_id,name,date
  PASS  the CSV has one row per completed date (48)
  PASS  export_csv handles umlauts and commas in a name
  PASS  export_csv skips log entries of ids that are not habits
  PASS  export_csv returns False for a missing folder

Result: 17 passed, 0 failed
```

`python test_integration_A.py`

```text
Integration test A passed
```

`python test_storage.py`

```text
All tests passed
```

## 6. Reviews

* **I wrote:** `reviews/review_of_C_by_A.md` for `analytics.py` (Role C). Main points: a log that is `None` and `days` as text crash two functions, and 13 PEP8 warnings.
* **Role C reviewed my module:** `reviews/review_of_A_by_C.md`.
  1. *Check `_is_valid(data)` before opening files in `save_data` and `export_csv`:* **changed.** Both functions now return `False` before `open()`, so no empty or broken file is made.
  2. *Check the types inside the data (text ids, lists of dates):* **partly changed.** `export_csv` now skips a log that is not a list. Ids in a loaded JSON file are always text, because JSON keys are always text. I did not make `load_data` reject the whole file because of one bad entry, because that would delete all the user's other habits.
* **Role E's crash test (29.11):** a habit that is a text, or a habit without `"name"`, in the data file made option 5 print `Operation failed: string indices must be integers` (no crash). **Changed:** `load_data` now skips only that bad habit and its dates, and keeps the other habits. I added one unit test for this (10 in total), and the checker still gives 17 passed, 0 failed.
* **Crash test of `main.py`:** I tried letters, empty lines, very large numbers, unknown ids, wrong and future dates, Ctrl+D and broken data files. The app never crashed (exit code 0, no traceback). I sent Role E one report: with a log that is `null` in the data file, option 5 prints a raw Python error (`Operation failed: 'NoneType' object is not iterable`) instead of a short, clear message.

## 7. File name

`notes/note_A.md`
