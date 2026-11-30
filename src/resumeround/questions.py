from dataclasses import dataclass

from resumeround.bank import BEHAVIOURAL, GENERIC_TECHNICAL, PROJECT, TECHNICAL
from resumeround.projects import find_projects
from resumeround.skills import find_skills


@dataclass(frozen=True)
class Question:
    category: str  # "project", "technical" or "behavioural"
    text: str
    good_answer: str


def project_questions(text: str, max_projects: int = 2) -> list[Question]:
    questions = []
    for title in find_projects(text)[:max_projects]:
        for template, guide in PROJECT:
            questions.append(Question("project", template.format(title=title), guide))
    return questions


def technical_questions(text: str, limit: int = 6) -> list[Question]:
    """One question per skill first, then a second question for each, up to the limit."""
    skills = find_skills(text)
    rounds: list[list[Question]] = [[], []]
    for skill in skills:
        entries = TECHNICAL.get(skill) or [
            (GENERIC_TECHNICAL[0].format(skill=skill), GENERIC_TECHNICAL[1])
        ]
        for index, (question, guide) in enumerate(entries[:2]):
            rounds[index].append(Question("technical", question, guide))
    return (rounds[0] + rounds[1])[:limit]


def behavioural_questions(count: int = 3) -> list[Question]:
    return [Question("behavioural", q, guide) for q, guide in BEHAVIOURAL[:count]]


def generate_questions(text: str) -> list[Question]:
    """Build a practice interview from (already redacted) resume text."""
    return project_questions(text) + technical_questions(text) + behavioural_questions()
