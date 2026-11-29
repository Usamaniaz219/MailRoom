import csv
import sys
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


def main(argv):
    if argv and argv[0] == "subscribers":
        print("total:", count_subscribers())
        for group, count in count_by_group().items():
            print(group + ":", count)
    else:
        print("usage: uv run mailroom.py subscribers")


if __name__ == "__main__":
    main(sys.argv[1:])
