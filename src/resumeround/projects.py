import re

MAX_PROJECTS = 4
BULLETS = ("•", "-", "*", "●", "▪", "◦")
HEADING_RE = re.compile(r"[A-Z][A-Z &/]{2,28}")


def _is_heading(line: str) -> bool:
    return bool(HEADING_RE.fullmatch(line))


def _clean_title(line: str) -> str:
    line = re.sub(r"\s*\(.*?\)", "", line)  # drop the tech stack in brackets
    line = line.split("|")[0]
    return line.strip(" -–—:")


def find_projects(text: str) -> list[str]:
    """Find project titles under a PROJECTS heading (a best-effort guess)."""
    lines = [line.strip() for line in text.splitlines()]
    start = next(
        (i for i, line in enumerate(lines) if _is_heading(line) and "PROJECT" in line),
        None,
    )
    if start is None:
        return []

    titles: list[str] = []
    for line in lines[start + 1 :]:
        if _is_heading(line):
            break
        if not line or line.startswith(BULLETS) or len(line) > 80:
            continue
        if line.endswith((".", ";", ",")) or ":" in line:
            continue
        title = _clean_title(line)
        if len(title) >= 3 and title not in titles:
            titles.append(title)
    return titles[:MAX_PROJECTS]
