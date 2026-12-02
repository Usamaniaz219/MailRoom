import csv
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path

DATA = Path(__file__).parent.parent.parent / "data" / "subscribers.csv"


@dataclass
class Subscriber:
    first_name: str
    last_name: str
    email: str
    group: str
    joined_on: date
    consent: str


def read_subscribers(path: Path = DATA) -> list[Subscriber]:
    subscribers: list[Subscriber] = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            subscribers.append(Subscriber(
                row["first_name"],
                row["last_name"],
                row["email"],
                row["group"],
                date.fromisoformat(row["joined_on"]),
                row["consent"],
            ))
    return subscribers


def count_subscribers(path: Path = DATA) -> int:
    return len(read_subscribers(path))


def count_by_group(path: Path = DATA) -> dict[str, int]:
    counts = {}
    for subscriber in read_subscribers(path):
        counts[subscriber.group] = counts.get(subscriber.group, 0) + 1
    return counts


def joined_since(run_date: date, days: int, path: Path = DATA) -> int:
    start = run_date - timedelta(days=days)
    total = 0
    for subscriber in read_subscribers(path):
        if start <= subscriber.joined_on <= run_date:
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
