"""Command-line application for the Habit Tracker project."""

import sys

import analytics
import habits
import reports
import storage
import utils
from sample_data import make_demo_data

DEFAULT_DATA_FILE = "habits.json"
REPORT_FILE = "report.txt"
CHART_FILE = "chart.png"
CSV_FILE = "habits.csv"

MAX_HABIT_ID = 10 ** 18


def show_menu():
    """Display all menu options."""
    print("\n=== Habit Tracker ===")
    print("1. Add habit")
    print("2. Show habits")
    print("3. Mark habit done")
    print("4. Remove habit")
    print("5. Show statistics")
    print("6. Show report")
    print("7. Save report to file")
    print("8. Export CSV")
    print("9. Load demo data (for demos only)")
    print("0. Save and quit")


def save_current_data(data, path):
    """Save data and report a failure if necessary."""
    if not storage.save_data(data, path):
        print("Warning: Failed to save data.")
        return False
    return True


def ask_habit_id():
    """Read a habit ID and return it as a string."""
    value = utils.ask_int("Habit ID: ", 1, MAX_HABIT_ID)
    return str(value)


def handle_add_habit(data):
    """Add a habit and return whether data changed."""
    name = utils.ask_text("Habit name: ")
    habit_id = habits.add_habit(data, name)

    if not habit_id:
        print("Failed to add habit.")
        return False

    print(f"Habit added successfully. ID: {habit_id}")
    return True


def handle_list_habits(data):
    """Display all stored habits."""
    items = habits.list_habits(data)

    if not items:
        print("No habits found.")
        return

    print("\nYour habits:")
    for habit_id, name in items:
        print(f"{habit_id}: {name}")


def handle_mark_done(data):
    """Mark a habit as completed on a selected date."""
    if not data["habits"]:
        print("No habits available.")
        return False

    habit_id = ask_habit_id()
    day = utils.ask_date("Date (YYYY-MM-DD, blank for today): ")

    if not habits.mark_done(data, habit_id, day):
        print("Could not mark habit as done.")
        return False

    print(f"Habit {habit_id} marked as done on {day}.")
    return True


def handle_remove_habit(data):
    """Remove a habit and its completion records."""
    if not data["habits"]:
        print("No habits available.")
        return False

    habit_id = ask_habit_id()

    if not habits.remove_habit(data, habit_id):
        print("Habit not found.")
        return False

    print(f"Habit {habit_id} removed successfully.")
    return True


def handle_statistics(data):
    """Show statistics for every habit."""
    if not data["habits"]:
        print("No habits available for statistics.")
        return

    weekly = analytics.weekly_summary(data)

    print("\n=== Habit Statistics ===")

    for habit_id, info in data["habits"].items():
        name = info["name"]

        current = analytics.current_streak(data, habit_id)
        longest = analytics.longest_streak(data, habit_id)
        rate = analytics.completion_rate(data, habit_id, 30)
        last_week = weekly.get(habit_id, 0)

        print(f"\n{name} (ID: {habit_id})")
        print(f"  Current streak: {current} days")
        print(f"  Longest streak: {longest} days")
        print(f"  30-day completion rate: {rate:.1%}")
        print(f"  Completed in last 7 days: {last_week}")


def build_chart_values(data):
    """Prepare weekly completion counts for the chart."""
    weekly = analytics.weekly_summary(data)

    return {
        f"{info['name']} ({habit_id})": weekly.get(habit_id, 0)
        for habit_id, info in data["habits"].items()
    }


def handle_show_report(data):
    """Display the report and optionally save a chart image."""
    report = reports.build_report(data)

    print("\n=== Habit Report ===")
    print(report)

    if not data["habits"]:
        return

    if utils.ask_yes_no("Save a chart image? (y/n): "):
        values = build_chart_values(data)

        if reports.save_chart_image(values, CHART_FILE):
            print(f"Chart saved to {CHART_FILE}.")
        else:
            print("Failed to save chart image.")


def handle_save_report(data):
    """Generate and save a text report."""
    report = reports.build_report(data)

    if reports.save_report(report, REPORT_FILE):
        print(f"Report saved to {REPORT_FILE}.")
    else:
        print("Failed to save report.")


def handle_export_csv(data):
    """Export habit completion records as CSV."""
    if storage.export_csv(data, CSV_FILE):
        print(f"CSV exported to {CSV_FILE}.")
    else:
        print("Failed to export CSV.")


def handle_demo_data():
    """Generate replacement demo data after confirmation."""
    confirmed = utils.ask_yes_no(
        "Are you sure? This will replace all current data. (y/n): "
    )

    if not confirmed:
        print("Demo data loading cancelled.")
        return None

    new_data = make_demo_data()
    print(f"Loaded demo data with {len(new_data['habits'])} habits.")

    return new_data


# Each entry contains a handler and whether it may modify data.
HANDLERS = {
    1: (handle_add_habit, True),
    2: (handle_list_habits, False),
    3: (handle_mark_done, True),
    4: (handle_remove_habit, True),
    5: (handle_statistics, False),
    6: (handle_show_report, False),
    7: (handle_save_report, False),
    8: (handle_export_csv, False),
}


def main():
    """Run the interactive application."""
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_DATA_FILE

    try:
        data = storage.load_data(path)
    except (OSError, ValueError, TypeError) as error:
        print(f"Warning: Failed to load data: {error}")
        data = {"habits": {}, "log": {}}

    try:
        while True:
            show_menu()

            try:
                choice = utils.ask_int("Choose an option: ", 0, 9)

                # Exit command.
                if choice == 0:
                    break

                # Demo data replaces the whole dictionary.
                if choice == 9:
                    new_data = handle_demo_data()

                    if new_data is not None:
                        data = new_data
                        save_current_data(data, path)

                    continue

                # Dispatch other menu commands.
                handler, modifies_data = HANDLERS[choice]
                result = handler(data)

                # Save only after successful modifications.
                if modifies_data and result is True:
                    save_current_data(data, path)

            except EOFError:
                print("\nEnd of input detected.")
                break

            except (OSError, ValueError, KeyError, TypeError) as error:
                print(f"Operation failed: {error}")

    except KeyboardInterrupt:
        print("\nInterrupted by user.")

    # Save on normal exit, EOF, or keyboard interruption.
    save_current_data(data, path)
    print("Goodbye!")


if __name__ == "__main__":
    main()
