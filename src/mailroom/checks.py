from mailroom.issues import Issue


def check_issue(issue: Issue) -> list[str]:
    problems = []

    if len(issue.subject) > 50:
        problems.append("subject is " + str(len(issue.subject)) + " characters, limit is 50")

    if len(issue.preview) > 90:
        problems.append("preview is " + str(len(issue.preview)) + " characters, limit is 90")

    if "{{first_name}}" not in issue.body:
        problems.append("no {{first_name}} greeting")

    if len(issue.links) != 1:
        problems.append("found " + str(len(issue.links)) + " links, need exactly 1")

    body_lines = issue.body.splitlines()
    footer_ok = (
        len(body_lines) >= 2
        and body_lines[-2].startswith("You're getting this because")
        and "Unsubscribe: {{unsubscribe_url}}" in body_lines[-1]
    )
    if not footer_ok:
        problems.append("footer is missing or not the last two lines")

    return problems
