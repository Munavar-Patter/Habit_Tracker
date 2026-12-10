"""analytics.py - Role C: Habit analytics and streak calculations."""

import datetime

import pandas as pd
import numpy as np


def parse_date(text):
    """Return a datetime.date for 'YYYY-MM-DD', or None if invalid."""
    if not isinstance(text, str) or len(text) != 10:
        return None
    try:
        return datetime.datetime.strptime(text, "%Y-%m-%d").date()
    except ValueError:
        return None


def get_valid_dates(data, habit_id):
    """Return a sorted list of unique valid dates up to today for a habit."""
    habits = data.get("habits") or {}
    if habit_id not in habits:
        return []

    logs = data.get("log") or {}
    raw_log = logs.get(habit_id) or []
    today = datetime.date.today()

    valid_dates = set()
    for date in raw_log:
        d = parse_date(date)
        if d is not None and d <= today:
            valid_dates.add(d)

    return sorted(valid_dates)


def current_streak(data, habit_id):
    """Return consecutive completion days ending today or yesterday."""
    dates = set(get_valid_dates(data, habit_id))
    if not dates:
        return 0

    today = datetime.date.today()
    yesterday = today - datetime.timedelta(days=1)

    if today in dates:
        current = today
    elif yesterday in dates:
        current = yesterday
    else:
        return 0

    streak = 0
    while current in dates:
        streak += 1
        current -= datetime.timedelta(days=1)

    return int(streak)


def longest_streak(data, habit_id):
    """Return the longest consecutive run of completed days."""
    dates = get_valid_dates(data, habit_id)
    if not dates:
        return 0

    max_streak = 0
    current_run = 0
    prev_date = None

    for d in dates:
        if prev_date is None:
            current_run = 1
        elif d == prev_date + datetime.timedelta(days=1):
            current_run += 1
        else:
            current_run = 1

        max_streak = max(max_streak, current_run)
        prev_date = d

    return int(max_streak)


def completion_rate(data, habit_id, days):
    """Return the fraction of `days` the habit was completed."""
    if days <= 0 or habit_id not in (data.get("habits") or {}):
        return 0.0

    dates = get_valid_dates(data, habit_id)
    if not dates:
        return 0.0

    today = datetime.date.today()
    start_date = today - datetime.timedelta(days=days - 1)

    date_arr = pd.date_range(start=start_date, end=today).date
    completed_count = int(np.sum(np.isin(date_arr, dates)))

    return float(completed_count / days)


def weekly_summary(data):
    """Return dict mapping every habit ID to completions in the last 7 days."""
    summary = {}

    habits = data.get("habits") or {}
    today = datetime.date.today()
    start_date = today - datetime.timedelta(days=6)

    for habit_id in habits:
        dates = get_valid_dates(data, habit_id)
        count = sum(1 for d in dates if start_date <= d <= today)
        summary[str(habit_id)] = int(count)

    return summary
