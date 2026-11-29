from datetime import date

from mailroom import count_by_group, count_subscribers, joined_since, next_send

assert count_subscribers() == 24

groups = count_by_group()
assert groups["tea-curious"] == 8
assert groups["gift-buyers"] == 8
assert groups["daily-drinkers"] == 8

run = date(2026, 11, 20)

assert joined_since(run, 30) == 7
assert joined_since(date(2026, 12, 7), 30) == 4

assert next_send(run) == date(2026, 12, 7)
assert next_send(date(2026, 12, 7)) == date(2027, 1, 4)
assert next_send(date(2026, 11, 30)) == date(2026, 12, 7)
assert next_send(date(2026, 12, 31)) == date(2027, 1, 4)

print("all checks pass")
