from datetime import date
from pathlib import Path

from mailroom.checks import check_issue
from mailroom.issues import Issue, read_issue
from mailroom.subscribers import count_by_group, count_subscribers, joined_since, next_send

ISSUE_01 = Path(__file__).parent / "issues" / "issue-01.md"


def read_issue_01() -> str:
    with open(ISSUE_01, encoding="utf-8") as f:
        return f.read()


def test_total_subscribers() -> None:
    assert count_subscribers() == 24


def test_counts_by_group() -> None:
    groups = count_by_group()
    assert groups["tea-curious"] == 8
    assert groups["gift-buyers"] == 8
    assert groups["daily-drinkers"] == 8


def test_joined_since_counts_last_30_days() -> None:
    run = date(2026, 11, 20)
    assert joined_since(run, 30) == 7


def test_joined_since_counts_from_a_later_run_date() -> None:
    assert joined_since(date(2026, 12, 7), 30) == 4


def test_next_send_is_the_first_monday_of_next_month() -> None:
    run = date(2026, 11, 20)
    assert next_send(run) == date(2026, 12, 7)


def test_next_send_on_a_monday_gives_next_month() -> None:
    assert next_send(date(2026, 11, 30)) == date(2026, 12, 7)


def test_next_send_in_december_rolls_into_january() -> None:
    assert next_send(date(2026, 12, 7)) == date(2027, 1, 4)


def test_next_send_on_the_last_day_of_december() -> None:
    assert next_send(date(2026, 12, 31)) == date(2027, 1, 4)


def test_issue_01_has_no_problems() -> None:
    assert check_issue(Issue(read_issue_01())) == []


def test_subject_of_51_characters_is_one_problem() -> None:
    text = read_issue_01()
    text = text.replace("Subject: The Steep Club opens Monday", "Subject: " + "x" * 51)
    assert len(check_issue(Issue(text))) == 1


def test_subject_counts_each_emoji_piece_as_a_character() -> None:
    # "👍🏽" looks like one character but is two to Python, so this subject is 51
    text = read_issue_01()
    text = text.replace("Subject: The Steep Club opens Monday", "Subject: 👍🏽 " + "x" * 48)
    assert len(check_issue(Issue(text))) == 1


def test_preview_of_91_characters_is_one_problem() -> None:
    text = read_issue_01()
    old = "Preview: Your monthly tea box, chosen by our blenders. Founding members get the first box free."
    text = text.replace(old, "Preview: " + "x" * 91)
    assert len(check_issue(Issue(text))) == 1


def test_no_first_name_in_the_body_is_one_problem() -> None:
    text = read_issue_01()
    text = text.replace("Hi {{first_name}},", "Hi there,")
    assert len(check_issue(Issue(text))) == 1


def test_two_links_is_one_problem() -> None:
    text = read_issue_01()
    text = text.replace("Steep well,", "[Read our blog](https://kettlebird.example/blog)\n\nSteep well,")
    assert len(check_issue(Issue(text))) == 1


def test_no_footer_and_no_greeting_is_two_problems() -> None:
    text = read_issue_01()
    text = text.replace("Hi {{first_name}},\n\n", "")
    text = text.replace("You're getting this because you joined the Kettlebird Tea waitlist.\n", "")
    text = text.replace("Kettlebird Tea, {{company_address}} · Unsubscribe: {{unsubscribe_url}}", "")
    assert len(check_issue(Issue(text))) == 2


def test_joined_since_with_run_date_as_text() -> None:
    assert joined_since(date.fromisoformat("2026-11-20"), 30) == 7


def test_issue_01_has_one_link() -> None:
    issue = read_issue(ISSUE_01)
    assert issue.links == ["https://kettlebird.example/steep-club"]


def test_personalize_fills_first_name_and_keeps_unsubscribe_url() -> None:
    text = read_issue(ISSUE_01).personalize("Ayesha")
    assert "Hi Ayesha," in text
    assert "{{first_name}}" not in text
    assert "{{unsubscribe_url}}" in text
