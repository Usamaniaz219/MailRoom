from datetime import date

from mailroom import count_by_group, count_subscribers, joined_since, next_send


def test_total_subscribers():
    assert count_subscribers() == 24


def test_counts_by_group():
    groups = count_by_group()
    assert groups["tea-curious"] == 8
    assert groups["gift-buyers"] == 8
    assert groups["daily-drinkers"] == 8


def test_joined_since_counts_last_30_days():
    run = date(2026, 11, 20)
    assert joined_since(run, 30) == 7


def test_joined_since_counts_from_a_later_run_date():
    assert joined_since(date(2026, 12, 7), 30) == 4


def test_next_send_is_the_first_monday_of_next_month():
    run = date(2026, 11, 20)
    assert next_send(run) == date(2026, 12, 7)


def test_next_send_on_a_monday_gives_next_month():
    assert next_send(date(2026, 11, 30)) == date(2026, 12, 7)


def test_next_send_in_december_rolls_into_january():
    assert next_send(date(2026, 12, 7)) == date(2027, 1, 4)


def test_next_send_on_the_last_day_of_december():
    assert next_send(date(2026, 12, 31)) == date(2027, 1, 4)
