def check_issue(text: str) -> list[str]:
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
