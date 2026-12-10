# Peer Review: Integration Tests (Role E)

**Reviewer:** Zhixiao Yang (Role E)  
**Files reviewed:** `test_integration_A.py`, `test_integration_B.py`, `test_integration_C.py`, `test_integration_D.py`  
**Additional self-check:** `test_integration_E.py`  
**Scope:** Static code review against the five-person Habit Tracker project requirements. This review assesses assertions and coverage; it does not claim that the tests were executed against the other roles' final implementations.

## Overall assessment

| Role | Tests defined | Assessment | Main action |
|---|---:|---|---|
| **A** | 3 | Meets the minimum; good storage/habits integration | Strengthen CSV content checks |
| **B** | 3 | Meets the minimum; covers analytics, reports and persistence | Check deletion results and complete cleanup |
| **C** | **1** | **Does not meet the minimum of 2 integration tests** | Add a distinct test with exact expected values |
| **D** | 3 | Meets the minimum; strong report and cross-module scenarios | Make report-field assertions unambiguous |
| **E (self-check)** | 3 | Meets the minimum; tests the real CLI process | Strengthen negative-input and report assertions |

## Role A: `test_integration_A.py`

**What works well:** The tests build data through `habits.py` and pass it through `storage.py`. They cover JSON round-trip persistence, CSV export, and recovery from malformed JSON. All three test functions contain meaningful assertions.

**Issues and improvements:**
1. `test_csv_has_one_row_for_every_marked_date()` checks the header, row count and only two of the three expected records. Verify the **entire CSV content**, including yesterday's `Read` entry, preferably using `csv.reader` and a comparison of all expected rows. This would catch wrong records hidden by a correct row count.
2. `build_data()` calls `mark_done()` without checking that it succeeded. Assert each result before testing storage, so failures are attributed more clearly.
3. `test_app_can_go_on_after_a_broken_file()` tests the `storage` and `habits` functions, not the running CLI. Its scenario is useful; the test name should describe what it actually checks.

**Useful additional case:** CSV export of a habit name containing a comma or a non-ASCII character, which requires correct CSV quoting and UTF-8 handling.

## Role B: `test_integration_B.py`

**What works well:** Three tests connect habit creation/marking to analytics, deletion to analytics/reports, and habit IDs/logs to JSON persistence. They use real cross-module behavior rather than only checking return types.

**Issues and improvements:**
1. In `test_removed_habit_gone_from_summary_and_report()`, assert `habits.remove_habit(data, drop) is True` and confirm that `drop` is absent from both `data["habits"]` and `data["log"]`. Checking the report and summary alone does not directly verify the underlying deletion.
2. In `test_ids_are_text_after_save_and_load()`, assert that `storage.save_data(...)` returned `True` before loading the file. Use `try/finally` for cleanup so a failed assertion does not leave the temporary JSON file behind.
3. For the removed-habit test, also verify that the retained habit still has its expected weekly count (for example, `summary[keep] == 1`), rather than checking only key membership.

**Useful additional case:** Mark the same habit twice on the same date; verify that the second operation fails and does not inflate the analytics result.

## Role C: `test_integration_C.py`

**What works well:** It uses a shared `habits`/`log` dictionary, tests all four analytics functions in one scenario, and includes a habit with no completion history.

**Issues requiring attention:**
1. **Only one `test_...` function is defined.** The project requires at least **two integration tests per role**. Add a second independent test with a different scenario.
2. Several assertions are too weak: `longest_streak >= 2` allows incorrect values, `isinstance(rate, float)` does not check the completion rate, and the weekly-summary assertions only check that keys exist. Verify precise results. For the current two-day streak, `completion_rate(..., 7)` should be checked against `2 / 7`, and weekly counts should be checked explicitly, given the current test dates.
3. The comment says the log contains duplicates, but the supplied dates are merely out of order (apart from possible date coincidences). Either add a genuine duplicate or correct the comment.
4. Despite its name, the test does not integrate with `storage.py` or `habits.py`: it constructs data manually and calls only analytics functions. A stronger second test would create data with `habits.py`, save and reload it with `storage.py`, then verify that analytics results are unchanged. Check that analytics does not mutate the original data using `copy.deepcopy()`.

**Useful additional cases:** A streak ending yesterday, gaps in a streak, duplicate dates, nonexistent habit IDs and a habit without a `log` entry (as distinct from an empty list).

## Role D: `test_integration_D.py`

**What works well:** Three substantial tests cover duplicate habit names with different IDs, report consistency after saving/loading, deleted habits disappearing from reports, and exact UTF-8 text persistence. The dated completion records make the weekly-count scenario meaningful.

**Issues and improvements:**
1. In the duplicate-name test, `re.search(rf"\b{expected}\b", matching_lines[0])` could find the expected number in an **unrelated field**, such as a habit ID or total count. Match the labelled `Last 7 days:` field explicitly for both habits, as already done for the first habit later in the test.
2. The test takes `weekly_summary()` as the oracle for report counts. That checks agreement between modules but could let **two equally wrong results** pass. Also assert the independently known expected values, `4` and `3`.
3. `test_report_matches_habits_storage_and_analytics()` verifies presence of IDs after loading, but not that saved data equals original data. `assert loaded == data` would strengthen the round-trip check.

**Useful additional case:** `save_chart_image()` generating a nonempty PNG file; the existing tests cover text reports but not the image-reporting contract.

## Additional self-check: Role E (`test_integration_E.py`)

**What works well:** Three subprocess-based tests exercise a real CLI session, including add/mark/report/quit, invalid inputs, and persistence across application restarts. They assert successful exit and inspect the actual JSON file.

**Improvements:**
1. In `test_invalid_input()`, asserting that ID `999` has no log entry is weak: it could pass even if the application accidentally marked habit `1` as done. Also assert that the valid habit's log was **not** changed, and check for an informative rejection message.
2. In `test_add_mark_report_quit()`, the report option is selected but its **output is not verified**. Assert that the output includes the added habit's name or another distinctive expected report element.
3. `test_restart_preserves_data()` compares two files that the CLI may have written itself on consecutive runs; additionally checking the expected habit's name and ID in the stored JSON makes the assertion more diagnostic.

**Useful additional case:** Selecting demo data (option 9), declining confirmation, and verifying the existing JSON data remains unchanged. An EOF-driven save-and-exit scenario is also valuable.

## Review conclusion

The review focuses on whether the assertions would detect incorrect business behavior and whether each integration test connects relevant modules. The **highest-priority fix is Role C's missing second integration test and weak expected-value checks**. Roles A, B and D satisfy the minimum count but should tighten the assertions highlighted above. Role E's own tests satisfy the count and can be strengthened independently.

**Recommended follow-up:** Each file owner should make changes only in their own test file, rerun the affected tests, and report the outcome. This review does not modify teammates' code.
