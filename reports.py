"""reports.py Role D: reports and charts using the Strategy pattern."""

import datetime


class ChartStrategy:
    """Common interface for different chart-rendering strategies."""

    def render(self, values, path=None):
        """Render chart data. Subclasses provide the implementation."""
        raise NotImplementedError("Subclasses must implement render().")


class TextChartStrategy(ChartStrategy):
    """Strategy for creating a text-based bar chart."""

    def render(self, values, path=None):
        """Return an aligned text chart for the supplied values."""
        if not isinstance(values, dict) or not values:
            return "No data."

        cleaned = {}

        for label, value in values.items():
            try:
                number = int(value)
            except (TypeError, ValueError, OverflowError):
                number = 0

            # Replace line breaks to keep chart labels aligned.
            safe_label = str(label).replace("\n", " ").replace("\r", " ")
            cleaned[safe_label] = max(0, number)

        if not cleaned:
            return "No data."

        largest = max(cleaned.values())
        label_width = max(len(label) for label in cleaned)
        lines = []

        for label, number in cleaned.items():
            if largest == 0 or number == 0:
                bar = ""
            else:
                bar_length = max(1, round(number / largest * 40))
                bar = "#" * min(40, bar_length)

            lines.append(
                f"{label:<{label_width}}  {bar:<40} {number}"
            )

        return "\n".join(lines)


class ImageChartStrategy(ChartStrategy):
    """Strategy for saving a chart as a PNG image."""

    def render(self, values, path=None):
        """Save a PNG chart and return True or False."""
        if not isinstance(values, dict) or path is None:
            return False

        try:
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt
        except ImportError:
            return False

        labels = [str(label) for label in values]
        numbers = []

        for value in values.values():
            try:
                numbers.append(max(0, int(value)))
            except (TypeError, ValueError, OverflowError):
                numbers.append(0)

        figure = None

        try:
            figure, axis = plt.subplots(
                figsize=(max(6, len(labels) * 0.8), 4)
            )

            if labels:
                axis.bar(labels, numbers)
                axis.set_ylabel("Completed days")
                axis.set_title("Habit completion – last 7 days")

                # Rotate and right-align labels to prevent overlap.
                axis.tick_params(axis="x", labelrotation=45)
                plt.setp(
                    axis.get_xticklabels(),
                    horizontalalignment="right"
                )

                figure.tight_layout()
            else:
                axis.text(
                    0.5, 0.5, "No data",
                    ha="center", va="center"
                )
                axis.set_axis_off()

            figure.savefig(
                path, format="png", bbox_inches="tight"
            )
            return True

        except (OSError, ValueError, TypeError):
            return False

        finally:
            if figure is not None:
                plt.close(figure)


def parse_date(text):
    """Return a date for YYYY-MM-DD, or None if invalid."""
    if not isinstance(text, str) or len(text) != 10:
        return None

    try:
        return datetime.datetime.strptime(
            text, "%Y-%m-%d"
        ).date()
    except ValueError:
        return None


def text_chart(values):
    """Create a text chart using the text chart strategy."""
    strategy = TextChartStrategy()
    return strategy.render(values)


def save_chart_image(values, path):
    """Save a PNG chart using the image chart strategy."""
    strategy = ImageChartStrategy()
    return strategy.render(values, path)


def build_report(data):
    """Build a report containing habit details and a weekly text chart."""
    today = datetime.date.today()
    start_day = today - datetime.timedelta(days=6)

    if not isinstance(data, dict):
        data = {}

    habits = data.get("habits", {})
    log = data.get("log", {})

    if not isinstance(habits, dict):
        habits = {}

    if not isinstance(log, dict):
        log = {}

    lines = [
        "=" * 48,
        "HABIT TRACKER REPORT",
        f"Date: {today.strftime('%Y-%m-%d')}",
        "=" * 48,
    ]

    if not habits:
        lines.append("No habits found.")
        lines.append("")
        lines.append("LAST 7 DAYS")
        lines.append("No data.")
        return "\n".join(lines)

    weekly_values = {}

    for habit_id, habit_info in habits.items():
        if not isinstance(habit_info, dict):
            habit_info = {}

        name = str(habit_info.get("name", "Unnamed habit"))
        created = habit_info.get("created", "Unknown")
        label = f"{name} ({habit_id})"

        raw_dates = log.get(habit_id, [])

        if not isinstance(raw_dates, (list, tuple, set)):
            raw_dates = []

        valid_dates = set()

        for date_text in raw_dates:
            parsed = parse_date(date_text)

            if parsed is not None and parsed <= today:
                valid_dates.add(parsed)

        total_count = len(valid_dates)

        weekly_count = sum(
            1 for done_date in valid_dates
            if start_day <= done_date <= today
        )

        weekly_values[label] = weekly_count

        lines.append(
            f"{name} (ID: {habit_id}) | Created: {created} | "
            f"Total days: {total_count} | Last 7 days: {weekly_count}"
        )

    lines.extend([
        "",
        "LAST 7 DAYS CHART",
        text_chart(weekly_values)
    ])

    return "\n".join(lines)


def save_report(text, path):
    """Write report text exactly as supplied; return True on success."""
    if not isinstance(text, str):
        return False

    try:
        with open(path, "w", encoding="utf-8") as report_file:
            report_file.write(text)

        return True

    except (OSError, ValueError, TypeError):
        return False
