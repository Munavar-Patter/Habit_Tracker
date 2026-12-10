# Review of reports.py (Role D) by Role B
**Reviewer:** Munavar Patter (Role B) 
**Reviewed:** reports.py, test_reports.py 
**Date:** 29.11.2026

## Checker result
`python check_contract.py reports full` on the Strategy version:
```
  PASS  text_chart returns a string
  PASS  text_chart shows every label
  PASS  text_chart gives a message for empty input
  PASS  text_chart: the longest bar is made of 1 to 40 '#' characters
  PASS  text_chart: every value above 0 gets at least one '#'
  PASS  text_chart does not crash when all values are 0
  PASS  save_chart_image returns True or False
  PASS  save_chart_image creates a PNG file
  PASS  save_chart_image returns False for a missing folder
  PASS  build_report returns a string
  PASS  build_report lists every habit
  PASS  build_report works for empty data
  PASS  build_report shows two habits with the same name
  PASS  build_report: the line of a habit shows 3 days in total and 2 in the last 7 days
  PASS  build_report ignores invalid, duplicate and future log entries
  PASS  save_report returns True or False
  PASS  save_report writes the text to the file
  PASS  save_report writes UTF-8 (umlauts and symbols)
Result: 18 passed, 0 failed
```
On 15.11 the first real version failed 2 checks (the habit line, and invalid/duplicate/future entries), because dates after today were counted in the total.

Role D updated the implementation using the Strategy pattern. I ran the checker again and all 18 pass, so this review is about the new version.

## How I understand the code
- `text_chart()`: one line per label, the biggest number gets 40 `#`, the others are scaled. Empty input gives "No data."
- `save_chart_image()`: saves the numbers as a PNG with matplotlib and returns False if it can't save (for example, a missing folder).
- `build_report()`: header, one line per habit (created, total days, last 7 days) and a small chart. Every date counts once, bad and future dates are skipped.
- `save_report()`: Writes the report to a file using UTF-8 encoding and returns True or False depending on whether saving succeeds.
- `ChartStrategy` is the base class. `TextChartStrategy` and `ImageChartStrategy` have their own render, and text_chart and save_chart_image just call them, so the contract names stayed the same.

## What is good
- All 18 checks pass. Empty data, wrong types and bad dates don't crash it.
- Habits with the same name can be told apart (the id is in the label and in the report line). Every function and class has a docstring, and no other project file is imported.
- The `Strategy` code is easy to read, and `test_reports.py` has 13 tests, also for the strategy classes.

## Wrong data I tried
- `text_chart` with nan, infinity, None, "5", True and a negative number.
- `build_report` with None, a habit that is a string, log entries that are numbers or None, and 1000 habits.
- `save_report` and save_chart_image with a missing folder. The functions handled these inputs without raising unexpected errors.

## What could be better
1. In the chart with 11 habits the labels of habits 8 and 9 overlap. Aligning the x-axis labels to the right fixes it. (Fixed by Role D.)
2. The PNG in `test_image_chart_strategy_creates_png` should start with `_test_unit_`. (Fixed by Role D.)
3. `test_text_chart_scales_to_maximum_40` splits the line at two spaces. Counting the `#` is safer. (Fixed by Role D.)
4. `build_report` should give the same numbers as `analytics.weekly_summary`, so `test_integration_D` should compare them. (Fixed by Role D.)
5. `parse_date` is copied in several files. The contract allows it, but a change must be made in every copy.

My `test_integration_B.py` uses `build_report`: a removed habit is gone from the report and the other habit stays. Please keep the four contract names and the `parsed <= today` check.

## Checklist
- [x] Exact contract names and signatures
- [x] Docstring for every function
- [x] PEP 8 (no lines over 79 characters)
- [x] No crash on empty data or 10+ habits (tested with 12 habits)
- [x] No "# STUB" line left
