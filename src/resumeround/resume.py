import re
from io import BytesIO

from pypdf import PdfReader
from pypdf.errors import PdfReadError

MAX_PAGES = 5
MAX_CHARS = 20_000


class ResumeError(ValueError):
    """Raised when a resume file cannot be turned into usable text."""


def clean_text(text: str) -> str:
    """Tidy spacing so the text is easier to process and to show."""
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.splitlines()]
    joined = "\n".join(lines)
    return re.sub(r"\n{3,}", "\n\n", joined).strip()


def extract_resume_text(pdf_bytes: bytes) -> str:
    """Read a resume PDF and return its cleaned text."""
    try:
        reader = PdfReader(BytesIO(pdf_bytes))
        page_count = len(reader.pages)
        if page_count > MAX_PAGES:
            raise ResumeError(f"This resume has {page_count} pages; the limit is {MAX_PAGES}.")
        raw = "\n".join(page.extract_text() or "" for page in reader.pages)
    except PdfReadError as exc:
        raise ResumeError("This file could not be read as a PDF.") from exc

    text = clean_text(raw)
    if not text:
        raise ResumeError("No selectable text was found. Scanned resumes are not supported yet.")
    return text[:MAX_CHARS]
