# Progress Log: Habit Tracker
**Group Number:** 3

**Group Name:** Team ACE

**How to use this file:**
1. **Role B** copies it, names the copy `progress.md` and puts it in your group repository (Week 3).
2. Update **your own section** once a week, on the day you chose in your contract. Do not edit another student's section.
3. Keep it short: one or two lines in each cell.
4. Run `git pull` right before you edit this file and again before `git push`, so that you work on the latest version (or edit the file in the browser on GitHub, which always uses the latest version). If Git shows a conflict, keep **both** versions and follow the steps in the handout (Section 4.1, "Git without clashes").

**Integration test** means the state of your own `test_integration_X.py`. Write it like this: `not started`, `2 written, 1 passes`, or `2 written, 2 pass`.

**Checker result** means the last result of `python check_contract.py <module>` (quick) or `python check_contract.py <module> full`. Write it like this: `quick: 4 passed, 0 failed` or `full: 9 passed, 3 failed`. Role E writes two results, for `utils` and for `main`, for example `utils full: 14 passed, 0 failed; main full: 23 passed, 0 failed`.

**Example row:**

| Week | Done this week | Blocked / need help | Plan for next week | Checker result | Integration test |
|---|---|---|---|---|---|
| 4 | `add_habit` and `remove_habit` work. Wrote 2 tests. | `mark_done`: it accepts a date in the future. | Read about `datetime.date.today()`. Fix `mark_done`. | `full: 22 passed, 9 failed` | not started |

---

## Group section (Role B updates this section)

**Weekly check-ins**

| Week | Did we meet? (yes / no) | Main decision or problem |
|---|---|---|
| 4 | yes | Met offline on Saturday and online on Sunday. Our first check failed a few cases in `reports.py`, because the repository still had the stub. We pushed all real files, and then everything passed. |
| 5 | yes | Met offline on Saturday and online on Sunday. The integration tests found failures after save and load, because `storage.py` was still a stub. Role A pushed the real file, and all the tests passed. |
| 6 | yes | Met offline on Saturday and online on Sunday. We wrote and pushed the peer reviews. Each owner fixed the points from the reviews. |
| 7 | yes | Met offline on Friday and online on Sunday. Final integration check and freeze checklist before the submission. |

**Week 5 mini-integration** (which real modules did we have, what worked, what failed; Role A tells Role B, Role B writes it):

Real modules: storage.py, habits.py, analytics.py, reports.py, main.py, and utils.py. At first storage.py was still the stub, so the integration tests failed after save and load. After Role A pushed the real storage.py my test B and test A passed, and python main.py works with the menu.

**Week 6 peer reviews** (are all 5 reviews pushed? what did the owners change afterwards?):

* Yes, all 5 reviews are pushed in `reviews/`. A reviewed `analytics.py` (C), C reviewed `storage.py` (A), B reviewed `reports.py` (D), D reviewed `habits.py` (B), and E reviewed the four integration test files. 
* Changes afterwards: A added an `_is_valid` check before writing and skips logs that are not lists in `storage.py` (+2 tests). B added `_is_valid`, Observer checks, `try/except` in `notify` and a list check in `mark_done`, and improved `test_integration_B.py`. D rotated and right-aligned the chart labels in `reports.py`. E expanded the integration tests to 5 cases.

**Week 7 integration** (which problems did we find, who fixed them; did all five integration tests pass?):

No new problems in the final run. All five integration tests pass: A (3), B (5), C, D (5) and E (5).

**Final check before submission** (Role C runs it and posts it; Role B pastes the last lines of `python check_contract.py all full` and of `python check_contract.py main full`):

python check_contract.py all full
```
Result: 99 passed, 0 failed
```
python check_contract.py main full
```
Result: 31 passed, 0 failed
```
---

## Role A: Storage (`storage.py`)

**Name:** Karim Sayed Ahmad

**Team tasks:** `contract.md` (Week 3), `.gitignore`, `.gitattributes`, `requirements.txt`, lead the Week 5 mini-integration.  
**Integration test:** `test_integration_A.py`  
**Review task (Week 6):** review `analytics.py` (Role C) -> `reviews/review_of_C_by_A.md`

| Week | Done this week | Blocked / need help | Plan for next week | Checker result | Integration test |
|---|---|---|---|---|---|
| 3 (stub) | Created the private repo and invited the team. Filled in `contract.md` (Sections 1, 3, 5). Added `.gitignore`, `.gitattributes`, `requirements.txt` and the starter files. Pushed `storage.py` stub. | Nothing blocked. | Learn JSON, CSV and `try/except` (Week 5 notebook). | quick: 3 passed, 0 failed | not started |
| 4 | Added `.venv/` to `.gitignore`. | Nothing blocked. | Lead the mini-integration on Fri 13.11. Start the real `load_data` and `save_data`. | quick: 3 passed, 0 failed | not started |
| 5 | Replaced the stub with the real `storage.py` (`load_data`, `save_data`, `export_csv`). Added `test_storage.py` (7 tests) and `test_integration_A.py` (3 tests). | Nothing blocked. | Go through every line of my module again. Review `analytics.py` (Role C). Crash-test `main.py`. | full: 17 passed, 0 failed | 3 written, 3 pass |
| 6 | Reviewed `analytics.py` (Role C) and pushed `reviews/review_of_C_by_A.md`. Crash-tested `main.py` (no crash, one report sent to Role E). Changed `storage.py` after Role C's review (`_is_valid` check before writing, skip a log that is not a list) and added 2 unit tests (9 in total). | Nothing blocked. | Freeze checklist, write `notes/note_A.md`, add the instructors as collaborators. | full: 17 passed, 0 failed | 3 written, 3 pass |
| 7 | Freeze checklist (Role A): no `# STUB` line in a file with real code, `requirements.txt` matches the imports (`matplotlib`, `pandas`, `numpy`). Added `mobashgr` and `anilkeshav27` as collaborators. Wrote `notes/note_A.md`. After Role E's crash test (29.11), `load_data` now skips a bad habit (not a dictionary, or no name) and keeps the others; added 1 unit test (10 in total). | Nothing blocked. | Submit the repository link on Moodle and CampusWeb. Prepare for the oral exam (explain every line of `storage.py`). | full: 17 passed, 0 failed | 3 written, 3 pass |

---

## Role B: Habit Manager (`habits.py`)

**Name:** Munavar Patter

**Team tasks:** in Week 3 copy `progress_template.md` to `progress.md` and create the `design_patterns.md` skeleton; keep the group section of this file; write the Week 5 lines.  
**Integration test:** `test_integration_B.py`  
**Review task (Week 6):** review `reports.py` (Role D) -> `reviews/review_of_D_by_B.md`

| Week | Done this week | Blocked / need help | Plan for next week | Checker result | Integration test |
|---|---|---|---|---|---|
| 3 (stub) | Copied progress template to `progress.md`. Created `design_patterns.md` skeleton. Pushed `habits.py` stub. | Nothing blocked. | Build the four functions in `habits.py`. | `quick: 4 passed, 0 failed`. | not started. |
| 4 | Wrote real `habits.py` (all 4 functions + `parse_date`) | Nothing blocked. | Write `test_habits.py` . Start `test_integration_B.py` when the other modules are ready. | `full: 31 passed, 0 failed.` | not started |
| 5 | Wrote `test_habits.py` (unit tests) and `test_integration_B.py` (3 tests). Ran the mini-integration test. | `test_integration_B.py` fails with `KeyError: '1'` because of `storage.py`. Role A fixed `storage.py` and the test now passes. | Add observer tests to `test_habits.py`. Finish and push the review of `reports.py` (Role D). | `full: 31 passed, 0 failed` | `3 written, 3 pass` |
| 6 | Reviewed `reports.py`. Improved `test_integration_B.py` after Role E's review. Added a list check in `mark_done`. Got Role D's review of `habits.py` and fixed the points: Observer checks, `_is_valid` data checks, Observer error handling, `__main__` block. Wrote my note. | Chart labels overlap (told Role D, now fixed). A broken log crashed `mark_done`, now fixed. | Paste the final `all full` and `main full` output after Role C posts it. | `full: 31 passed, 0 failed` | `5 written, 5 pass` |
| 7 | Re-ran all my checks on 29.11.2026. Pasted the final outputs into `notes/note_B.md`. Updated `review_of_D_by_B.md` to the current version of `reports.py`. | Nothing blocked. | Prepare for the oral exam (explain every line of `habits.py`). | `full: 31 passed, 0 failed` | `5 written, 5 pass` |

---

## Role C: Analytics (`analytics.py`)

**Name:** Amit Pandey

**Team tasks:** run `python check_contract.py all full` and `python check_contract.py main full` in Week 7 and post both outputs.  
**Integration test:** `test_integration_C.py`  
**Review task (Week 6):** review `storage.py` (Role A) -> `reviews/review_of_A_by_C.md`

| Week | Done this week | Blocked / need help | Plan for next week | Checker result | Integration test |
|---|---|---|---|---|---|
| 3 (stub) | Pushed analytics.py | Nothing Blocked | Implement datetime parsing & error handling  | quick: 4 passe, 0 failed | not started |
| 4 | Refined analytics logic design, planned NumPy/Pandas architecture, and coordinated interface requirements with Roles A & B.| None | Implement real functions and execute mini integration | quick: PASSED | not started |
| 5 | Implemented core analytical functions (current_streak, longest_streak, completion_rate, weekly_summary) using NumPy/Pandas; wrote unit & integration tests (test_analytics.py, test_integration_C.py).| None | Prepare project defense, draft Role A peer review | full: PASSED | Passed successfully (test_integration_C.py)| 
| 6	| Completed peer review of Role A, finalized individual note. | None | Finalize any post-review polish and prepare for project defense | full: PASSED	| Passed (unit, integration & full CLI crash-test passed)
| 7 | Refined code formatting and linting compliance with `flake8`; verified all unit tests, integration tests, and full CLI crash-tests pass | None | Deliver project defense | full: PASSED | integration & CLI crash-tests passed |

---

## Role D: Reports and Charts (`reports.py`)

**Name:** Yash Sharma

**Team tasks:** `README.md` (skeleton in Week 3, install, run, example session).  
**Integration test:** `test_integration_D.py`  
**Review task (Week 6):** review `habits.py` (Role B) -> `reviews/review_of_B_by_D.md`

| Week | Done this week | Blocked / need help | Plan for next week | Checker result | Integration test |
|---|---|---|---|---|---|
| 3 (stub) | Created and uploaded the `reports.py` skeleton with the required function definitions. Created `test_reports.py` for unit testing and `test_integration_D.py` for integration testing. Updated the `README.md` with project setup, installation, running instructions, and an example workflow. | Nothing blocked | Start implementing the report and chart functions in `reports.py`. Run unit tests, check integration with other modules, and fix any issues found. | `quick: 9 passed, 8 failed` | Not Started |
| 4 | Implemented all functions in `reports.py` and completed `test_reports.py` | Nothing blocked | Complete `test_integration_D.py` and test integration with other modules. | `full: 18 passed, 0 failed` | Not Started |
| 5 | Implemented the Strategy Design Pattern in `reports.py` using `ChartStrategy`, `TextChartStrategy`, and `ImageChartStrategy`. Updated `test_reports.py` to test the strategy classes and chart-rendering functionality. Updated `design_patterns.md` with the Pattern 2 implementation and its purpose. | Nothing blocked | Review the completed implementation, ensure all integration tests are covered, and prepare the Role D code and documentation for final submission. | `full: 18 passed, 0 failed` | `3 written, 3 pass` |
| 6 | Reviewed Role B's `habits.py` and documented the feedback in `reviews/review_of_B_by_D.md`. Improved the chart display in `reports.py` by rotating and right-aligning labels to prevent overlapping. Updated my individual note in `notes/note_D.md`. | Nothing blocked. | Finalize post-review improvements and prepare for the project defense. |  `full: 18 passed, 0 failed` | `5 written, 5 pass` |
| 7 | Pulled and merged GitHub updates. Completed CLI testing, configured Flake8. | Nothing blocked. | Prepare for the final project presentation and oral examination. | `full: 18 passed, 0 failed` | `5 written, 5 pass` |

---

## Role E: Command-Line App (`main.py`, `utils.py`)

**Name:** Zhixiao Yang

**Team tasks:** none beyond the app.  
**Integration test:** `test_integration_E.py`  
**Review task (Week 6):** review the four integration test files -> `reviews/review_integration_tests_by_E.md`; fix the crash-test reports from Roles A to D

Role E has two checks: `python check_contract.py utils` (`full`) for `utils.py` and `python check_contract.py main` (`full`) for the app. Write both results in the column "Checker result". In the column "What works in the app", write what works in `main.py` (for example: "menu 1 to 3 work with the stubs").

| Week | Done this week | Blocked / need help | Plan for next week | Checker result (`utils` / `main`) | What works in the app | Integration test |
|---|---|---|---|---|---|---|
| 3 (stub) | Created main.py and utils.py stubs with the required function signatures and menu. | None.| Implement input validation in utils.py and start developing main.py. | utils quick: 4 passed, 0 failed; main quick: 2 passed, 0 failed | Menu displays correctly; option 0 exits the app. Other options are placeholders. | Not started.|
| 4 | Implemented main.py and utils.py with input validation, command dispatch, and error handling. Completed 13 unit tests, all passed. | None. | Perform mini-integration with teammates and prepare for peer review. | utils full: 17 passed, 0 failed; main full: 31 passed, 0 failed | All menu options work, including habit management, statistics, reports, CSV export, and data persistence. | 3 written, 3 passed. |
| 5 | Completed mini-integration with the team and verified the interaction between all modules. Extended integration test coverage to include additional error-handling scenarios. | None. | Review the integration tests of Roles A to D, address crash-test feedback, and prepare for final integration. | utils full: 17 passed, 0 failed; main full: 31 passed, 0 failed | All menu options work with the integrated modules, including error handling and data persistence. | 5 written, 5 passed. |
| 6 | Reviewed integration tests from Roles A to D and completed the peer review report. Completed crash testing and expanded integration tests to 5 cases.| None.| Perform final integration checks, verify the app from a clean clone, finalize the individual note, and prepare for the demo.| utils full: 17 passed, 0 failed; main full: 31 passed, 0 failed| All CLI features work, including input validation, error handling, data persistence, reporting, and CSV export. No issues found during crash testing. | 5 written, 5 passed.|
| 7 | Completed final integration, clean-clone verification, and individual documentation. Participated in code freeze and demo preparation. | None. | Attend the final demo and oral examination. | utils full: 17 passed, 0 failed; main full: 31 passed, 0 failed | All CLI features work with the final integrated modules. Clean-clone verification and crash tests completed successfully. | 5 written, 5 passed. |
