# Individual Note – Role E

## 1. Role and Contribution

I was responsible for `main.py` and `utils.py`, including the CLI menu, input validation, error handling, and coordination between the four other modules. I also wrote 13 unit tests and 5 integration tests.

## 2. Independent Learning

I explored dictionary-based command dispatch, regular expressions for input validation, and subprocess-based integration testing through Python documentation and practical experiments.

## 3. Bug and Solution

Extremely large numeric inputs could cause integer conversion errors in `ask_int()`. I added exception handling to reject such inputs and allow the user to retry without crashing the application.

## 4. Tools and AI Usage

I used the Python documentation as a technical reference and ChatGPT for code review and testing suggestions.

## 5. Peer Review and Crash Testing

I reviewed the integration tests of Roles A, B, C, and D, focusing on correctness, test coverage, contract compliance, and potential false positives. My findings are documented in `reviews/review_integration_tests_by_E.md`.

The crash tests performed by my teammates revealed no issues. Therefore, no additional changes were required.

## 6. Final Verification

The application was successfully tested from a clean clone of the repository.

| Test | Passed | Failed |
|---|---:|---:|
| Utils full contract check | 17 | 0 |
| Main full contract check | 31 | 0 |
| Utils unit tests | 13 | 0 |
| Role E integration tests | 5 | 0 |

## 7. Final Test Outputs

Utils Contract Check: `python check_contract.py utils full`

```
utils.py
  PASS  ask_int returns an int
  PASS  ask_int asks again after wrong input and out-of-range numbers
  PASS  ask_int accepts both limits
  PASS  ask_date returns text (a str)
  PASS  ask_date returns the date as typed
  PASS  ask_date refuses every wrong format and asks again
  PASS  ask_date: an empty line means today
  PASS  ask_yes_no returns a bool
  PASS  ask_yes_no: y, yes and Y mean True
  PASS  ask_yes_no: n, no and NO mean False
  PASS  ask_yes_no asks again after another answer
  PASS  ask_text returns a str
  PASS  ask_text asks again after an empty line
  PASS  ask_int lets EOFError through at the end of input (no endless loop)
  PASS  ask_date lets EOFError through at the end of input (no endless loop)
  PASS  ask_yes_no lets EOFError through at the end of input (no endless loop)
  PASS  ask_text lets EOFError through at the end of input (no endless loop)

Result: 17 passed, 0 failed
```

Main Contract Check: `python check_contract.py main full`

```
main.py
  PASS  main.py starts and option 0 quits (exit code 0, no Traceback, no hang)
  PASS  the menu is shown
  PASS  option 0 saves the data file (JSON with 'habits' and 'log')
  PASS  end of input (Ctrl+D) quits like option 0 (exit code 0, no Traceback, no hang)
  PASS  end of input saves the data file
  PASS  wrong menu input is refused (exit code 0, no Traceback, no hang)
  PASS  menu option 2 with no habits does not crash (exit code 0, no Traceback, no hang)
  PASS  menu option 3 with no habits does not crash (exit code 0, no Traceback, no hang)
  PASS  menu option 4 with no habits does not crash (exit code 0, no Traceback, no hang)
  PASS  menu option 5 with no habits does not crash (exit code 0, no Traceback, no hang)
  PASS  menu option 6 with no habits does not crash (exit code 0, no Traceback, no hang)
  PASS  menu option 7 with no habits does not crash (exit code 0, no Traceback, no hang)
  PASS  menu option 8 with no habits does not crash (exit code 0, no Traceback, no hang)
  PASS  option 9 + yes loads the demo data (exit code 0, no Traceback, no hang)
  PASS  the demo data has 10 habits
  PASS  option 9 + no keeps the data (exit code 0, no Traceback, no hang)
  PASS  answering no changes nothing
  PASS  a data file in a missing folder does not crash the app (exit code 0, no Traceback, no hang)
  PASS  a broken data file does not crash the app (exit code 0, no Traceback, no hang)
  PASS  option 5 (statistics) with 10 habits does not crash (exit code 0, no Traceback, no hang)
  PASS  option 5 shows the habits of the demo data
  PASS  options 6, 7 and 8 with 10 habits do not crash (exit code 0, no Traceback, no hang)
  PASS  option 7 writes report.txt with the habit names
  PASS  option 8 writes habits.csv with the header habit_id,name,date
  PASS  the demo data is still saved after these options
  PASS  option 6 + yes (chart image) does not crash (exit code 0, no Traceback, no hang)
  PASS  option 6 + yes writes chart.png
  PASS  a journey (add, mark done, report, quit) (exit code 0, no Traceback, no hang)
  PASS  the habit and today's date are saved
  PASS  a second start of the app (exit code 0, no Traceback, no hang)
  PASS  the data is still there after a restart

Result: 31 passed, 0 failed
```

Unit Tests: `python test_utils.py `

```
PASS: test_ask_int_valid
Invalid input. Please enter a valid integer.
Invalid input. Please enter a valid integer.
Invalid input. Please enter a valid integer.
Invalid input. Please enter a valid integer.
Please enter a number between 1 and 5.
Please enter a number between 1 and 5.
PASS: test_ask_int_invalid
PASS: test_ask_int_negative
Invalid input. The number is too large.
PASS: test_ask_int_large_number
PASS: test_parse_date
PASS: test_ask_date_valid
Invalid date. Please use YYYY-MM-DD (e.g. 2026-01-05).
Invalid date. Please use YYYY-MM-DD (e.g. 2026-01-05).
PASS: test_ask_date_invalid
PASS: test_ask_date_empty
PASS: test_ask_yes_no_valid
Invalid input. Please enter y, yes, n, or no.
Invalid input. Please enter y, yes, n, or no.
Invalid input. Please enter y, yes, n, or no.
PASS: test_ask_yes_no_invalid
PASS: test_ask_text_valid
Input cannot be empty. Please try again.
Input cannot be empty. Please try again.
Input cannot be empty. Please try again.
PASS: test_ask_text_invalid
PASS: test_eof_propagation

Results: 13 passed, 0 failed
```

Integration Tests: `python test_integration_E.py`

```
PASS: test_add_mark_report_quit
PASS: test_invalid_input
PASS: test_restart_preserves_data
PASS: test_eof_saves_data
PASS: test_corrupted_json

Results: 5 passed, 0 failed
```
