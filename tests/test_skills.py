import pytest

from resumeround.skills import find_skills


def test_finds_skills_in_order_of_appearance():
    assert find_skills("Built APIs with FastAPI and Python, deployed using Docker") == [
        "FastAPI",
        "Python",
        "Docker",
    ]


def test_matching_ignores_case():
    assert find_skills("python and DOCKER") == ["Python", "Docker"]


@pytest.mark.parametrize(
    ("text", "unexpected"),
    [
        ("I know JavaScript well", "Java"),
        ("Hosted on GitHub", "Git"),
        ("Used PostgreSQL daily", "SQL"),
        ("Built it with Node.js", "JavaScript"),
        ("Reactive programming course", "React"),
    ],
)
def test_does_not_match_inside_longer_words(text, unexpected):
    assert unexpected not in find_skills(text)


def test_handles_symbols_in_names():
    assert find_skills("Languages: C++, C#, Java.") == ["C++", "C#", "Java"]


def test_alternative_spellings_map_to_one_skill():
    assert find_skills("scikit-learn and machine learning") == ["Machine learning"]


def test_no_skills_found():
    assert find_skills("Enjoys hiking and cooking") == []
