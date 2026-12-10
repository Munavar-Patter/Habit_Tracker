# Individual Note — Role B (Habit Manager)

## 1. My Role and What I Built
I was Role B. My job was to change the shared data dictionary: add, remove, list and mark habits. I built:
* **`habits.py`**: `add_habit`, `remove_habit`, `list_habits`, `mark_done` and a `parse_date` helper. `mark_done` returns `False` for an unknown id, a wrong date, a future date, a date that is already in the log, or a log that is not a list. `add_habit` removes spaces around the name, returns `""` for an empty name, and the new id is text (highest number id + 1). After Role D's review I added `_is_valid`, which checks that `data` has a `habits` dictionary and a `log` dictionary.
* **`MarkEvents` (Observer pattern)**: a small class in `habits.py`. After every successful mark it tells its listeners. `subscribe` refuses listeners that are not callable or already added, `unsubscribe` removes one, and `notify` catches an error from one listener so the others still run.
* **`test_habits.py`**: 27 unit tests. They cover every `return False` case, duplicate dates, ids that are not numbers, a habit without a log, a log that is not a list, wrong input types, broken data and the observer.
* **`test_integration_B.py`**: 5 tests. A marked habit has a streak in `analytics.py`. A removed habit is gone from the summary and the report, and the other habit stays. Marking the same date twice does not change the numbers. Ids stay text after `save_data` and `load_data`. A listener only sees real marks, not the duplicate.
* **Team task**: I made `progress.md` and the skeleton of `design_patterns.md`, and I keep the group part of `progress.md`. I wrote Pattern 1(Observer) in `design_patterns.md`

## 2. What I Had to Learn on My Own, and How
I learned how to check a date with `datetime.strptime`. It also rejects dates like `2026-02-30`. I learned why ids must be text: after saving to JSON the keys come back as text, so a number id would not be found again. We had no classes in the course, so I read about classes and the Observer pattern and tried small examples. After Role D's review I learned that a listener can fail, so I put `try/except` in `notify`. I also learned that `isdigit()` is `True` for characters like `"²"` that `int()` cannot read, so I use `isdecimal()`. I learned this from the Python documentation, from the checker, and from my own tests and their errors.

## 3. Bugs I Found and How I Fixed Them
**Bug 1:** I wrote the name of the listeners list in two different ways in `habits.py`, so `mark_done` crashed with an `AttributeError`.
**Fix 1:** The error message showed the other spelling. I used `listeners` everywhere.

**Bug 2:** With a broken data file where the log of a habit is a string, `mark_done` crashed with `'str' object has no attribute 'append'`. I found it in a bad-input test of `main.py`.
**Fix 2:** I added `if not isinstance(dates, list): return False` and a unit test. I told Role A and Role E, because `_is_valid` in `storage.py` does not check what is inside the log.

**Bug 3:** If a listener raised an error, `mark_done` crashed after the date was already saved. Role D's review pointed to this.
**Fix 3:** `notify` now catches the error and prints it, and the other listeners still run. I added a test for it.

**Other problems:**
* `test_integration_B.py` failed with `KeyError: '1'` because `storage.py` was still a stub. It passed after Role A pushed the real file.
* My first check of `reports.py` showed 2 failed checks (future dates were counted). After Role D's change all 18 pass.
* I had Git problems (a merge conflict, a rejected push, an unfinished merge). I fixed the conflict, finished the merge and pushed again.
* I tried wrong input in `main.py` with the demo data. I typed text at the menu and the app asked again. I added a habit (ID 11) and it showed 0 days in the report and the chart. After I restarted, the data was still there. No crash.
* In the chart image the labels overlapped with 11 habits. I told Role D, and now the labels are right-aligned, so it is fixed.
* A test name had a typo (`does_does_not`). I renamed it to `test_same_date_twice_does_not_inflate_analytics`.

## 4. Tools I Used and What For
* **Course notebook, handout and Python documentation**: for `datetime`, dictionaries, lists and classes.
* **`check_contract.py`**: to see which checks still failed.
* **Git and GitHub Codespaces**: to pull, commit and push, and to fix a merge conflict.
* **Claude (AI assistant)**: to explain checker output and errors (for example `KeyError: '1'`), to find missing cases in my tests, to help with the changes after the peer reviews, and to explain Git problems. I ran all commands and tests myself and I can explain every line of my code.

## 5. Results
Final run on 29.11.2026:

`python check_contract.py habits full`
```
Result: 31 passed, 0 failed
```

`python test_habits.py`
```
Listener error: boom
All tests passed
```
(The line `Listener error: boom` comes from the test with a failing
listener.)

`python test_integration_B.py`
```
All integration tests passed
```

## 6. Peer Reviews
* **I wrote:** `reviews/review_of_D_by_B.md` for `reports.py` (18 passed, 0 failed). Suggestions: overlapping chart labels (now fixed), temporary PNG name `_test_unit_`, compare `build_report` with `weekly_summary`, `parse_date` copied in several files. Answer from Role D: Role D changed the first four points. The copied `parse_date` stays, because the contract allows it.
* **Role D reviewed me:** `reviews/review_of_B_by_D.md`. No crash found. Suggestions: check broken data, stop duplicate or non-callable listeners, test listener errors, use a `__main__` block. **Changed:** all of these (`_is_valid`, `subscribe`/`unsubscribe`, `notify`, new tests, `__main__` block).
* **Role E reviewed my integration test:** `reviews/review_integration_tests_by_E.md`. **Changed:** I check the return of `remove_habit`, the removal from `habits` and `log`, `summary[keep] == 1`, the return of `save_data`, cleanup with `try/finally`, and a same-date test. Later I added the observer test.

## 7. File Name
`notes/note_B.md`
