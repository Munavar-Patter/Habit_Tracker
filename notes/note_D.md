**Individual Note — Role D (Reports and Charts)**
---
**1. My Role and What I Built******

I was Role D, responsible for generating habit reports and charts. I built:

reports.py: Implemented build_report, save_report, text_chart, save_chart_image, and parse_date. The report displays each habit's creation date, total completed days, and completions in the last seven days. Invalid, duplicate, and future dates are ignored.

Strategy pattern: Created ChartStrategy as the common interface, with TextChartStrategy for text-based charts and ImageChartStrategy for PNG charts using Matplotlib.

test_reports.py: Wrote 13 unit tests covering chart generation, scaling, empty data, invalid dates, duplicate dates, future dates, report content, file saving, and both chart strategies.

test_integration_D.py: Wrote 3 integration tests checking that reports work with habits.py, storage.py, and analytics.py. They cover saving and loading data, duplicate habit names, weekly counts, removed habits, empty reports, and saving report files.

Team task: Created the README structure and contributed installation instructions, running instructions, and an example session.

**2. What I Had to Learn on My Own, and How**

I learned how to use classes and inheritance to implement the Strategy design pattern. I also learned how to generate PNG charts using Matplotlib, including creating figures, adding bar charts, formatting labels, and closing figures after saving. I improved my understanding of date validation using datetime.strptime, file handling with UTF-8 encoding, and exception handling. I used the Python documentation, course handout, checker results, tests, and an AI assistant to understand these concepts and solve problems.

**3. One Bug I Found and How I Fixed It**

Bug: When the chart displayed several habits, especially with longer names, the labels overlapped and became difficult to read.

Fix: After Role B's peer review, I updated ImageChartStrategy to rotate the x-axis labels by 45 degrees and right-align them using plt.setp(). I also used tight_layout() to improve the chart spacing. The labels are now easier to read.

Other improvements: I updated the text chart to replace newline and carriage-return characters in labels with spaces, preventing labels from breaking the chart layout. I also improved the chart scaling test and used a separate temporary PNG filename for the strategy test.

**4. Tools I Used and What For**

Course handout and Python documentation: To understand date handling, file operations, classes, inheritance, and exception handling.

Matplotlib documentation: To learn how to create and save PNG charts and format chart labels.

check_contract.py: To check whether reports.py followed the project contract.

Git and GitHub: To commit, push, and integrate my work with the team's files.

AI assistant (ChatGPT): To explain errors, understand the Strategy pattern, improve test coverage, and work through feedback from peer reviews. I used the explanations to understand the code and make the changes.

**5. Contract Check and Integration Test Outputs**

python check_contract.py reports full

Previously verified result:

Result: 18 passed, 0 failed

python test_reports.py

All Role D unit tests passed.

python test_integration_D.py

All Role D integration tests passed.

Before submission, rerun the contract checker and both test files after the latest changes, and replace these outputs with the actual final terminal results.

**6. Peer Reviews**

I reviewed Role B (habits.py): I wrote reviews/review_of_B_by_D.md. My feedback included checking broken data, validating listeners, handling listener errors, and improving defensive checks. Role B addressed these suggestions by adding _is_valid, improving subscribe() and unsubscribe(), handling errors in notify(), adding tests, and including a __main__ block.

Role B reviewed my reports.py: The main suggestion was that chart labels overlapped when many habits were displayed. Changed: I rotated and right-aligned the labels. I also improved the text-chart scaling test and used a temporary PNG filename beginning with _test_unit_.

Integration review: I improved my integration tests to check weekly report values against analytics.weekly_summary() and verify that removed habits no longer appear in reports.

**7. File Name**

notes/note_D.md
