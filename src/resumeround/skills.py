import re

# Canonical skill name -> lowercase spellings that count as a mention.
SKILLS: dict[str, list[str]] = {
    "Python": ["python"],
    "SQL": ["sql"],
    "JavaScript": ["javascript", "js"],
    "TypeScript": ["typescript"],
    "Java": ["java"],
    "C++": ["c++"],
    "C#": ["c#"],
    "React": ["react", "react.js", "reactjs"],
    "Node.js": ["node.js", "nodejs"],
    "FastAPI": ["fastapi"],
    "Flask": ["flask"],
    "Django": ["django"],
    "Docker": ["docker"],
    "Kubernetes": ["kubernetes", "k8s"],
    "Git": ["git"],
    "GitHub Actions": ["github actions"],
    "PostgreSQL": ["postgresql", "postgres"],
    "MySQL": ["mysql"],
    "MongoDB": ["mongodb"],
    "REST APIs": ["rest api", "rest apis", "restful"],
    "Machine learning": ["machine learning", "scikit-learn", "sklearn"],
    "pandas": ["pandas"],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],
    "AWS": ["aws"],
    "Linux": ["linux"],
    "Data structures": ["data structures"],
}


def _pattern(spelling: str) -> re.Pattern[str]:
    # Not inside a longer word: "java" must not match "javascript", "git" not "github".
    return re.compile(rf"(?<![\w+#.]){re.escape(spelling)}(?![\w+#])", re.IGNORECASE)


_PATTERNS = {
    skill: [_pattern(spelling) for spelling in spellings] for skill, spellings in SKILLS.items()
}


def find_skills(text: str) -> list[str]:
    """Return the skills mentioned in the text, in order of first appearance."""
    found: list[tuple[int, str]] = []
    for skill, patterns in _PATTERNS.items():
        positions = [m.start() for p in patterns if (m := p.search(text))]
        if positions:
            found.append((min(positions), skill))
    return [skill for _, skill in sorted(found)]
