# Habit Tracker – Group ACE

A command-line Habit Tracker built in Python. It allows users to create habits, record daily completions, review progress and streaks, generate reports and charts, and export completion records.

## Project overview

The application stores habits and their completion dates in a shared data structure and saves that data as JSON. It provides a menu-driven interface so users can manage habits and view their progress from the terminal.

### Main features

- Add, list and remove habits.
- Mark a habit as completed on a chosen date (or use today by leaving the date blank).
- Prevent invalid, future and duplicate completion dates.
- View each habit's current streak, longest streak, 30-day completion rate and completions in the last seven days.
- Generate a text report containing habit details and a last-seven-days chart.
- Optionally save a PNG chart.
- Save a text report to a file.
- Export completion records to CSV.
- Load generated demo data for demonstrations.

## Project team and module responsibilities

| Role | Responsibility | Main files | Team member |
|---|---|---|---|
| Role A | Storage | `storage.py` | Karim Sayed Ahmad |
| Role B | Habit Manager | `habits.py` | Munavar Patter |
| Role C | Analytics | `analytics.py` | Amit Pandey |
| Role D | Reports and Charts | `reports.py` | Yash Sunil Sharma |
| Role E | Command-Line App and input utilities | `main.py`, `utils.py` | Zhixiao Yang |

### Role A – Storage (`storage.py`)

Handles reading and writing the application's JSON data. It loads existing data, creates an empty data structure when a file is missing or invalid, saves updated data, and exports completion records to CSV.

### Role B – Habit Manager (`habits.py`)

Provides the functions for adding, listing, removing and marking habits as completed. It validates completion dates and prevents duplicate or future completion entries. It also contains the `MarkEvents` observer mechanism, which notifies subscribed listeners after a successful mark.

### Role C – Analytics (`analytics.py`)

Calculates habit progress, including current streaks, longest streaks, completion rates over a selected number of days, and completion totals for the last seven days. The analytics implementation uses `pandas` and `numpy`.

### Role D – Reports and Charts (`reports.py`)

Builds a readable text report for all habits, including creation dates, total completed days and last-seven-days counts. It provides text and PNG chart rendering through the Strategy pattern and can save report text to a file.

### Role E – Command-Line App and Utilities (`main.py`, `utils.py`)

Provides the interactive menu and connects the project's modules. It validates user input, loads and saves the data, and dispatches menu actions such as adding habits, showing statistics, generating reports and exporting CSV files.

## Requirements

- Python 3.12 or newer
- The packages listed in `requirements.txt`:
  - `matplotlib`
  - `pandas`
  - `numpy`

## Installation

### 1. Download or clone the repository

```bash
git clone https://github.com/ksayedahmad/Habit-Tracker_Group_Ace.git
cd Habit-Tracker_Group_Ace
```

### 2. Create a virtual environment (recommended)

**Windows PowerShell:**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks environment activation, use the following command for the current terminal session, then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## How to run

From the project folder, run:

```bash
python main.py
```

The application starts with the default data file, `habits.json`. You can also provide a different JSON data-file path:

```bash
python main.py my_habits.json
```

The application creates or updates the selected data file in the location from which it is run. Habit data is saved after successful changes and when the application exits.

## Menu options

When the application starts, it displays this menu:

```text
=== Habit Tracker ===
1. Add habit
2. Show habits
3. Mark habit done
4. Remove habit
5. Show statistics
6. Show report
7. Save report to file
8. Export CSV
9. Load demo data (for demos only)
0. Save and quit
```

| Option | Action |
|---|---|
| `1` | Add a habit by entering a name. |
| `2` | Display the saved habits and their IDs. |
| `3` | Mark a habit as completed. Enter a habit ID and a date in `YYYY-MM-DD` format, or leave the date blank to use today. |
| `4` | Remove a habit and its completion records. |
| `5` | Display current streak, longest streak, 30-day completion rate and last-seven-days completion count for each habit. |
| `6` | Display the habit report and optionally save a PNG chart. |
| `7` | Save the generated text report as `report.txt`. |
| `8` | Export completion records as `habits.csv`. |
| `9` | Replace the current data with demo data after confirmation and save it to the selected JSON data file (by default, `habits.json`), overwriting its existing contents. Use this option carefully. |
| `0` | Save the data and quit. |

## Example session

The following illustrates a short session. The date prompt is left blank, so the application uses the current date.

```text
=== Habit Tracker ===
1. Add habit
2. Show habits
3. Mark habit done
4. Remove habit
5. Show statistics
6. Show report
7. Save report to file
8. Export CSV
9. Load demo data (for demos only)
0. Save and quit
Choose an option: 1
Habit name: Read
Habit added successfully. ID: 1

=== Habit Tracker ===
1. Add habit
2. Show habits
3. Mark habit done
4. Remove habit
5. Show statistics
6. Show report
7. Save report to file
8. Export CSV
9. Load demo data (for demos only)
0. Save and quit
Choose an option: 3
Habit ID: 1
Date (YYYY-MM-DD, blank for today):
Habit 1 marked as done on YYYY-MM-DD.

=== Habit Tracker ===
1. Add habit
2. Show habits
3. Mark habit done
4. Remove habit
5. Show statistics
6. Show report
7. Save report to file
8. Export CSV
9. Load demo data (for demos only)
0. Save and quit
Choose an option: 2

Your habits:
1: Read

=== Habit Tracker ===
1. Add habit
2. Show habits
3. Mark habit done
4. Remove habit
5. Show statistics
6. Show report
7. Save report to file
8. Export CSV
9. Load demo data (for demos only)
0. Save and quit
Choose an option: 0
Goodbye!
```

`YYYY-MM-DD` above is a placeholder for the actual date used during the session.

## Files generated by the application

By default, files are created in the current working directory (the project folder when you run the command there).

| File | Purpose | Created when |
|---|---|---|
| `habits.json` | Stores habit details and completion dates. | When the application saves data. |
| `report.txt` | Stores the generated text report. | When menu option `7` is selected. |
| `chart.png` | Stores the last-seven-days chart. | When menu option `6` is selected and chart saving is confirmed. |
| `habits.csv` | Stores completion records with `habit_id`, `name` and `date` columns. | When menu option `8` is selected. |

The JSON data structure contains two main dictionaries: `habits` (habit IDs and habit details) and `log` (habit IDs and their completion-date lists).

## Running the tests

Run the contract checker from the project directory:

```bash
python check_contract.py all full
```

You can also run the individual unit and integration test files:

```bash
python test_storage.py
python test_habits.py
python test_analytics.py
python test_reports.py
python test_utils.py

python test_integration_A.py
python test_integration_B.py
python test_integration_C.py
python test_integration_D.py
python test_integration_E.py
```

The contract checker and tests verify the module behaviour and the way the modules work together. Run the checks after installing the dependencies.

## Design patterns

The project includes these design patterns:

- **Observer pattern – `habits.py`:** `MarkEvents` allows listeners to subscribe and receive notifications after a habit is successfully marked as completed.
- **Strategy pattern – `reports.py`:** `ChartStrategy`, `TextChartStrategy` and `ImageChartStrategy` separate chart-rendering approaches so text and image charts can be handled through a common interface.

See [`design_patterns.md`](design_patterns.md) for the group's fuller explanation.

## Repository contents

```text
Habit-Tracker_Group_Ace/
├── analytics.py
├── check_contract.py
├── contract.md
├── design_patterns.md
├── habits.py
├── main.py
├── progress.md
├── README.md
├── reports.py
├── requirements.txt
├── sample_data.py
├── storage.py
├── utils.py
├── test_analytics.py
├── test_habits.py
├── test_reports.py
├── test_storage.py
├── test_utils.py
├── test_integration_A.py
├── test_integration_B.py
├── test_integration_C.py
├── test_integration_D.py
├── test_integration_E.py
├── notes/
└── reviews/
```

---
Group 3 – ACE
