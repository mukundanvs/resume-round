from pathlib import Path

from resumeround.questions import generate_questions
from resumeround.redaction import redact
from resumeround.resume import extract_resume_text

SAMPLE = Path(__file__).resolve().parent.parent / "samples" / "sample_resume.pdf"


def test_sample_resume_end_to_end():
    text = extract_resume_text(SAMPLE.read_bytes())
    result = redact(text)

    assert result.counts == {"name": 1, "email": 1, "link": 2, "phone": 1}
    lowered = result.text.lower()
    for private in ["arun", "nair", "98765", "example.com", "linkedin.com", "github.com"]:
        assert private not in lowered


def test_sample_resume_keeps_the_useful_content():
    result = redact(extract_resume_text(SAMPLE.read_bytes()))

    for kept in ["Campus Event Planner", "Bus Delay Predictor", "FastAPI", "Sample Tech Solutions"]:
        assert kept in result.text


def test_sample_resume_produces_a_full_practice_interview():
    result = redact(extract_resume_text(SAMPLE.read_bytes()))
    questions = generate_questions(result.text)

    assert {q.category for q in questions} == {"project", "technical", "behavioural"}
    assert any("Campus Event Planner" in q.text for q in questions)
    for q in questions:
        assert "arun" not in q.text.lower()
