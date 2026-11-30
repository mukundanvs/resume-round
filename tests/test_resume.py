from io import BytesIO

import pytest
from reportlab.pdfgen import canvas

from resumeround.resume import MAX_PAGES, ResumeError, clean_text, extract_resume_text


def make_pdf(pages: list[str]) -> bytes:
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer)
    for text in pages:
        if text:
            pdf.drawString(72, 750, text)
        pdf.showPage()
    pdf.save()
    return buffer.getvalue()


def test_extracts_text_from_pdf():
    text = extract_resume_text(make_pdf(["Jane Doe Python developer"]))
    assert "Jane Doe" in text
    assert "Python developer" in text


def test_clean_text_collapses_whitespace():
    assert clean_text("  Jane   Doe \t\n Python,  SQL ") == "Jane Doe\nPython, SQL"


def test_clean_text_limits_blank_lines():
    assert clean_text("a   b \n\n\n\n c  ") == "a b\n\nc"


def test_blank_pdf_raises():
    with pytest.raises(ResumeError, match="No selectable text"):
        extract_resume_text(make_pdf([""]))


def test_invalid_file_raises():
    with pytest.raises(ResumeError, match="could not be read"):
        extract_resume_text(b"this is not a pdf")


def test_too_many_pages_raises():
    with pytest.raises(ResumeError, match=str(MAX_PAGES)):
        extract_resume_text(make_pdf(["x"] * (MAX_PAGES + 1)))
