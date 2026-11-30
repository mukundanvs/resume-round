from io import BytesIO
from pathlib import Path

from fastapi.testclient import TestClient
from reportlab.pdfgen import canvas

from resumeround.api import MAX_UPLOAD_BYTES, app

SAMPLE = Path(__file__).resolve().parent.parent / "samples" / "sample_resume.pdf"
client = TestClient(app)


def make_pdf(lines: list[str]) -> bytes:
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer)
    for number, line in enumerate(lines):
        pdf.drawString(72, 750 - number * 20, line)
    pdf.save()
    return buffer.getvalue()


def post_pdf(data: bytes, **form):
    return client.post(
        "/questions", files={"file": ("resume.pdf", data, "application/pdf")}, data=form
    )


def preflight(origin: str):
    return client.options(
        "/questions",
        headers={"Origin": origin, "Access-Control-Request-Method": "POST"},
    )


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_sample_resume_returns_a_practice_interview():
    response = post_pdf(SAMPLE.read_bytes())
    body = response.json()

    assert response.status_code == 200
    assert set(body) == {"redacted_text", "removed", "skills", "questions"}
    assert body["removed"] == {"name": 1, "email": 1, "link": 2, "phone": 1}
    assert "Python" in body["skills"]
    assert {q["category"] for q in body["questions"]} == {"project", "technical", "behavioural"}
    assert "arun" not in response.text.lower()


def test_name_field_overrides_the_guess():
    pdf = make_pdf(["Backend Developer", "Priya Sharma built a Flask app in Python."])
    body = post_pdf(pdf, name="Priya Sharma").json()
    assert "Priya" not in body["redacted_text"]
    assert body["removed"]["name"] == 1


def test_rejects_a_file_that_is_not_a_pdf():
    response = post_pdf(b"this is not a pdf")
    assert response.status_code == 422
    assert "could not be read" in response.json()["detail"]


def test_rejects_a_pdf_without_text():
    response = post_pdf(make_pdf([]))
    assert response.status_code == 422


def test_rejects_a_file_over_the_size_limit():
    response = post_pdf(b"x" * (MAX_UPLOAD_BYTES + 1))
    assert response.status_code == 413


def test_requires_a_file():
    assert client.post("/questions").status_code == 422


def test_allows_lovable_and_local_origins():
    for origin in ["https://my-app.lovable.app", "http://localhost:5173"]:
        response = preflight(origin)
        assert response.status_code == 200
        assert response.headers["access-control-allow-origin"] == origin


def test_does_not_allow_other_origins():
    response = preflight("https://evil.example.com")
    assert "access-control-allow-origin" not in response.headers
