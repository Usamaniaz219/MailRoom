import csv
import sys
from datetime import date, timedelta
from pathlib import Path

DATA = Path(__file__).parent / "data" / "subscribers.csv"


def read_rows(path=DATA):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def count_subscribers(path=DATA):
    return len(read_rows(path))


def count_by_group(path=DATA):
    counts = {}
    for row in read_rows(path):
        group = row["group"]
        counts[group] = counts.get(group, 0) + 1
    return counts


def joined_since(run_date, days, path=DATA):
    start = run_date - timedelta(days=days)
    total = 0
    for row in read_rows(path):
        joined = date.fromisoformat(row["joined_on"])
        if start <= joined <= run_date:
            total += 1
    return total


def next_send(run_date):
    if run_date.month == 12:
        year, month = run_date.year + 1, 1
    else:
        year, month = run_date.year, run_date.month + 1
    first = date(year, month, 1)
    days_until_monday = (0 - first.weekday()) % 7
    return first + timedelta(days=days_until_monday)


def check_issue(text):
    problems = []
    lines = text.splitlines()

    subject = lines[0][len("Subject: "):]
    if len(subject) > 50:
        problems.append("subject is " + str(len(subject)) + " characters, limit is 50")

    preview = lines[1][len("Preview: "):]
    if len(preview) > 90:
        problems.append("preview is " + str(len(preview)) + " characters, limit is 90")

    if "{{first_name}}" not in text:
        problems.append("no {{first_name}} greeting")

    links = 0
    for line in lines:
        if "](https://" in line:
            links += 1
    if links != 1:
        problems.append("found " + str(links) + " links, need exactly 1")

    footer_ok = lines[-2].startswith("You're getting this because") and "Unsubscribe: {{unsubscribe_url}}" in lines[-1]
    if not footer_ok:
        problems.append("footer is missing or not the last two lines")

    return problems


def take_option(argv, i, name):
    if i + 1 >= len(argv):
        print("usage: missing value for " + name)
        sys.exit(1)
    return argv[i + 1]


def main(argv):
    if argv and argv[0] == "subscribers":
        run_date = date.today()
        days = None
        i = 1
        while i < len(argv):
            if argv[i] == "--run-date":
                run_date = date.fromisoformat(take_option(argv, i, "--run-date"))
                i += 2
            elif argv[i] == "--since-days":
                days = int(take_option(argv, i, "--since-days"))
                i += 2
            else:
                print("usage: uv run mailroom.py subscribers [--since-days N] [--run-date YYYY-MM-DD]")
                sys.exit(1)
        if days is None:
            print("total:", count_subscribers())
            for group, count in count_by_group().items():
                print(group + ":", count)
        else:
            print("joined in last", str(days) + "d:", joined_since(run_date, days))
    elif argv and argv[0] == "next-send":
        run_date = date.today()
        i = 1
        while i < len(argv):
            if argv[i] == "--run-date":
                run_date = date.fromisoformat(take_option(argv, i, "--run-date"))
                i += 2
            else:
                print("usage: uv run mailroom.py next-send [--run-date YYYY-MM-DD]")
                sys.exit(1)
        print(next_send(run_date).isoformat())
    else:
        print("usage: uv run mailroom.py subscribers [--since-days N] [--run-date YYYY-MM-DD]")
        print("       uv run mailroom.py next-send [--run-date YYYY-MM-DD]")


if __name__ == "__main__":
    main(sys.argv[1:])
