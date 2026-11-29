from mailroom import count_by_group, count_subscribers

assert count_subscribers() == 24

groups = count_by_group()
assert groups["tea-curious"] == 8
assert groups["gift-buyers"] == 8
assert groups["daily-drinkers"] == 8

print("all checks pass")
