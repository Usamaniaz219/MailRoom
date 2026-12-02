import sys
from datetime import date

from mailroom.subscribers import count_by_group, count_subscribers, joined_since, next_send


def take_option(argv: list[str], i: int, name: str) -> str:
    if i + 1 >= len(argv):
        print("usage: missing value for " + name)
        sys.exit(1)
    return argv[i + 1]


def main(argv: list[str]) -> None:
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
                print("usage: uv run mailroom subscribers [--since-days N] [--run-date YYYY-MM-DD]")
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
                print("usage: uv run mailroom next-send [--run-date YYYY-MM-DD]")
                sys.exit(1)
        print(next_send(run_date).isoformat())
    else:
        print("usage: uv run mailroom subscribers [--since-days N] [--run-date YYYY-MM-DD]")
        print("       uv run mailroom next-send [--run-date YYYY-MM-DD]")


def run() -> None:
    main(sys.argv[1:])
