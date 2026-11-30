import re
from dataclasses import dataclass

EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
LINK_RE = re.compile(
    r"(?:https?://|www\.)\S+|\b(?:linkedin\.com|github\.com|gitlab\.com)/\S+",
    re.IGNORECASE,
)
PHONE_RE = re.compile(r"(?<!\w)\+?\(?\d[\d ().-]{7,}\d(?!\w)")
NAME_WORD_RE = re.compile(r"[^\W\d_](?:[^\W\d_]|[.'-])*")
NAME_END_RE = re.compile(r"[|@,\d+(•·]")

# First lines that look like a name but are really headings or job titles.
NOT_NAMES = {
    "resume", "cv", "curriculum", "vitae", "developer", "engineer", "summary",
    "profile", "objective", "education", "experience", "skills", "projects",
    "student", "intern", "analyst", "software",
}  # fmt: skip


@dataclass(frozen=True)
class RedactionResult:
    text: str
    counts: dict[str, int]

    @property
    def total(self) -> int:
        return sum(self.counts.values())


def find_name(text: str) -> str | None:
    """Guess the person's name: resumes almost always start with it."""
    first_line = next((line.strip() for line in text.splitlines() if line.strip()), "")
    name_part = NAME_END_RE.split(first_line, maxsplit=1)[0]
    words = name_part.split()
    if not 2 <= len(words) <= 4:
        return None
    if not all(NAME_WORD_RE.fullmatch(word) for word in words):
        return None
    if any(word.lower().strip(".") in NOT_NAMES for word in words):
        return None
    return " ".join(words)


def redact(text: str, name: str | None = None) -> RedactionResult:
    """Replace personal details with placeholders and count what was removed.

    A name given by the user is used as is; otherwise the name is guessed from the
    first line of the text.
    """
    counts = {"name": 0, "email": 0, "link": 0, "phone": 0}

    name = name.strip() if name and name.strip() else find_name(text)
    if name:
        pattern = r"\s+".join(re.escape(word) for word in name.split())
        text, counts["name"] = re.subn(pattern, "[NAME]", text, flags=re.IGNORECASE)

    text, counts["email"] = EMAIL_RE.subn("[EMAIL]", text)
    text, counts["link"] = LINK_RE.subn("[LINK]", text)

    def replace_phone(match: re.Match[str]) -> str:
        digits = re.sub(r"\D", "", match.group())
        groups = re.findall(r"\d+", match.group())
        looks_like_years = all(len(group) == 4 for group in groups)
        if not 10 <= len(digits) <= 13 or looks_like_years:
            return match.group()
        counts["phone"] += 1
        return "[PHONE]"

    text = PHONE_RE.sub(replace_phone, text)
    return RedactionResult(text=text, counts=counts)
