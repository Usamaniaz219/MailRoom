import csv
from datetime import date, timedelta
from pathlib import Path

DATA = Path(__file__).parent.parent.parent / "data" / "subscribers.csv"


def read_rows(path: Path = DATA) -> list[dict[str, str]]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def count_subscribers(path: Path = DATA) -> int:
    return len(read_rows(path))


def count_by_group(path: Path = DATA) -> dict[str, int]:
    counts = {}
    for row in read_rows(path):
        group = row["group"]
        counts[group] = counts.get(group, 0) + 1
    return counts


def joined_since(run_date: date, days: int, path: Path = DATA) -> int:
    start = run_date - timedelta(days=days)
    total = 0
    for row in read_rows(path):
        joined = date.fromisoformat(row["joined_on"])
        if start <= joined <= run_date:
            total += 1
    return total


def next_send(run_date: date) -> date:
    if run_date.month == 12:
        year, month = run_date.year + 1, 1
    else:
        year, month = run_date.year, run_date.month + 1
    first = date(year, month, 1)
    days_until_monday = (0 - first.weekday()) % 7
    return first + timedelta(days=days_until_monday)
