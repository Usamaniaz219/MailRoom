from pathlib import Path


class Issue:
    def __init__(self, text: str) -> None:
        lines = text.splitlines()
        self.subject = lines[0][len("Subject: "):]
        self.preview = lines[1][len("Preview: "):]
        self.body = "\n".join(lines[2:]).strip()
        self.links: list[str] = []
        for line in lines:
            if "](https://" in line:
                start = line.index("](") + 2
                end = line.index(")", start)
                self.links.append(line[start:end])

    def personalize(self, first_name: str) -> str:
        return self.body.replace("{{first_name}}", first_name)


def read_issue(path: Path) -> Issue:
    with open(path, encoding="utf-8") as f:
        return Issue(f.read())
