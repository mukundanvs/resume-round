from dataclasses import asdict
from typing import Annotated

from fastapi import FastAPI, File, Form, HTTPException, UploadFile

from resumeround import __version__
from resumeround.questions import generate_questions
from resumeround.redaction import redact
from resumeround.resume import ResumeError, extract_resume_text
from resumeround.skills import find_skills

MAX_UPLOAD_BYTES = 2 * 1024 * 1024

app = FastAPI(title="ResumeRound", version=__version__)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "version": __version__}


@app.post("/questions")
async def create_questions(
    file: Annotated[UploadFile, File()],
    name: Annotated[str, Form()] = "",
) -> dict:
    """Read a resume PDF in memory and return a practice interview. Nothing is stored."""
    data = await file.read(MAX_UPLOAD_BYTES + 1)
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="The file is larger than 2 MB.")

    try:
        text = extract_resume_text(data)
    except ResumeError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    result = redact(text, name=name)
    return {
        "redacted_text": result.text,
        "removed": result.counts,
        "skills": find_skills(result.text),
        "questions": [asdict(question) for question in generate_questions(result.text)],
    }
