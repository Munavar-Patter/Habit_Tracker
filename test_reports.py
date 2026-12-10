"""Unit tests for Role D's reports.py."""

import datetime
import os
import reports


def test_text_chart_normal_values():
    chart = reports.text_chart({"Read": 5, "Run": 3})

    assert "Read" in chart and "Run" in chart
    assert "#####" in chart
    assert chart.count("\n") == 1


def test_text_chart_empty_and_zero_values():
    assert reports.text_chart({}) == "No data."

    chart = reports.text_chart({"Read": 0, "Run": 0})

    assert "Read" in chart and "Run" in chart
    assert "#" not in chart


def test_text_chart_scales_to_maximum_40():
    chart = reports.text_chart({"Long": 1000, "Short": 1})

    bars = [
        line.count("#")
        for line in chart.splitlines()
    ]

    assert max(bars) == 40
    assert min(bars) >= 1


def test_text_chart_handles_newline_in_label():
    chart = reports.text_chart({"Read\nDaily": 5})

    assert "Read Daily" in chart
    assert "\n" not in chart.splitlines()[0].split("  ")[0]


def test_text_chart_strategy():
    strategy = reports.TextChartStrategy()

    expected = reports.text_chart({"Read": 5, "Run": 3})
    actual = strategy.render({"Read": 5, "Run": 3})

    assert actual == expected


def test_base_chart_strategy_requires_implementation():
    strategy = reports.ChartStrategy()

    try:
        strategy.render({"Read": 5})
        assert False, "Base strategy should raise NotImplementedError"
    except NotImplementedError:
        pass


def test_build_report_includes_details_and_weekly_count():
    today = datetime.date.today()

    data = {
        "habits": {
            "1": {"name": "Read", "created": "2026-10-01"},
        },
        "log": {
            "1": [
                (today - datetime.timedelta(days=day)).strftime(
                    "%Y-%m-%d"
                )
                for day in range(9)
            ] + ["not-a-date", "2026-1-2"]
        },
    }

    report = reports.build_report(data)

    assert "HABIT TRACKER REPORT" in report
    assert "Read (ID: 1)" in report
    assert "Created: 2026-10-01" in report
    assert "Total days: 9" in report
    assert "Last 7 days: 7" in report


def test_build_report_ignores_duplicates_invalid_and_future_dates():
    today = datetime.date.today()

    yesterday = today - datetime.timedelta(days=1)
    older_date = today - datetime.timedelta(days=8)
    future_date = today + datetime.timedelta(days=1)

    data = {
        "habits": {
            "1": {"name": "Exercise", "created": "2026-10-01"},
        },
        "log": {
            "1": [
                today.strftime("%Y-%m-%d"),
                today.strftime("%Y-%m-%d"),
                yesterday.strftime("%Y-%m-%d"),
                yesterday.strftime("%Y-%m-%d"),
                older_date.strftime("%Y-%m-%d"),
                future_date.strftime("%Y-%m-%d"),
                "invalid-date",
                "2026-1-2",
            ],
        },
    }

    report = reports.build_report(data)

    assert "Total days: 3" in report
    assert "Last 7 days: 2" in report


def test_build_report_empty_habits():
    report = reports.build_report({"habits": {}, "log": {}})

    assert "No habits found." in report
    assert "No data." in report


def test_build_report_duplicate_names_are_distinguished():
    data = {
        "habits": {
            "1": {"name": "Read", "created": "2026-10-01"},
            "2": {"name": "Read", "created": "2026-10-02"},
        },
        "log": {
            "1": [],
            "2": [],
        },
    }

    report = reports.build_report(data)

    assert "Read (ID: 1)" in report
    assert "Read (ID: 2)" in report


def test_save_report_writes_exact_text():
    path = "_test_unit_report.txt"
    expected = "Report line 1\nReport line 2"

    try:
        assert reports.save_report(expected, path) is True

        with open(path, "r", encoding="utf-8") as saved_file:
            assert saved_file.read() == expected

    finally:
        if os.path.exists(path):
            os.remove(path)


def test_save_chart_image_creates_png():
    path = "_test_unit_chart.png"

    try:
        result = reports.save_chart_image(
            {"Read": 3, "Run": 2}, path
        )

        assert result is True
        assert os.path.isfile(path)
        assert os.path.getsize(path) > 0

    finally:
        if os.path.exists(path):
            os.remove(path)


def test_image_chart_strategy_creates_png():
    path = "_test_unit_strategy_chart.png"
    strategy = reports.ImageChartStrategy()

    try:
        result = strategy.render({"Read": 4, "Run": 2}, path)

        assert result is True
        assert os.path.isfile(path)
        assert os.path.getsize(path) > 0

    finally:
        if os.path.exists(path):
            os.remove(path)


if __name__ == "__main__":
    test_text_chart_normal_values()
    test_text_chart_empty_and_zero_values()
    test_text_chart_scales_to_maximum_40()
    test_text_chart_handles_newline_in_label()
    test_text_chart_strategy()
    test_base_chart_strategy_requires_implementation()
    test_build_report_includes_details_and_weekly_count()
    test_build_report_ignores_duplicates_invalid_and_future_dates()
    test_build_report_empty_habits()
    test_build_report_duplicate_names_are_distinguished()
    test_save_report_writes_exact_text()
    test_save_chart_image_creates_png()
    test_image_chart_strategy_creates_png()

    print("All Role D unit tests passed.")
