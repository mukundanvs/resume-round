import re

import pytest

from resumeround.redaction import redact


def test_redacts_email():
    result = redact("Contact: jane.doe+work@mail.example.com now")
    assert "[EMAIL]" in result.text
    assert "@" not in result.text


@pytest.mark.parametrize(
    "phone",
    ["+91 98765 43210", "(555) 123-4567", "555-123-4567"],
)
def test_redacts_phone_formats(phone):
    result = redact(f"Phone: {phone}")
    assert "[PHONE]" in result.text
    assert not re.search(r"\d{3}", result.text)


def test_keeps_year_ranges():
    text = "B.Tech 2019 - 2023, GPA 8.5"
    result = redact(text)
    assert result.text == text
    assert result.counts["phone"] == 0


@pytest.mark.parametrize(
    "link",
    [
        "https://example.com/portfolio",
        "www.janedoe.dev",
        "linkedin.com/in/jane-doe",
        "github.com/janedoe",
    ],
)
def test_redacts_links(link):
    result = redact(f"Profile: {link} end")
    assert "[LINK]" in result.text
    assert link not in result.text


def test_redacts_name_from_first_line_everywhere():
    text = "Jane Doe\nEmail: jane@example.com\nJane Doe built a Flask app."
    result = redact(text)
    assert result.text.startswith("[NAME]")
    assert "Jane" not in result.text
    assert result.counts["name"] == 2


@pytest.mark.parametrize(
    "first_line",
    ["Curriculum Vitae", "Backend Developer | Python", "Resume 2026"],
)
def test_ignores_headings_as_names(first_line):
    result = redact(f"{first_line}\nPython, SQL")
    assert first_line in result.text
    assert result.counts["name"] == 0


def test_keeps_skills_and_experience():
    text = "Jane Doe\nSkills: Python, SQL, FastAPI\nBuilt a REST API used by 1200 students"
    result = redact(text)
    assert "Skills: Python, SQL, FastAPI" in result.text
    assert "REST API used by 1200 students" in result.text


def test_counts_each_kind():
    text = "Jane Doe\njane@x.com\n+91 98765 43210\nlinkedin.com/in/jane"
    result = redact(text)
    assert result.counts == {"name": 1, "email": 1, "link": 1, "phone": 1}
    assert result.total == 4


def test_empty_text():
    result = redact("")
    assert result.text == ""
    assert result.total == 0


def test_finds_name_when_contact_details_share_the_line():
    text = "MUKUNDAN V.S.+91 98765 43210 | jane@example.com | Kerala\nSkills: Python"
    result = redact(text)
    assert "MUKUNDAN" not in result.text
    assert result.text.startswith("[NAME]")


def test_uses_the_name_you_provide():
    result = redact("Backend Developer\nPriya Sharma built a Flask app.", name="Priya Sharma")
    assert "Priya" not in result.text
    assert result.counts["name"] == 1


def test_blank_name_falls_back_to_the_guess():
    assert redact("Jane Doe\nhello", name="  ").text.startswith("[NAME]")
