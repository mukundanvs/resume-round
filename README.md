# ResumeRound

[![CI](https://github.com/mukundanvs/resume-round/actions/workflows/ci.yml/badge.svg)](https://github.com/mukundanvs/resume-round/actions/workflows/ci.yml)

Upload your resume and get a practice interview built from it: questions about your own
projects and skills, each with a note on what a good answer covers. Your name, email, phone
number and links are removed first.

**Live demo:** https://resume-powered-interview-coach.lovable.app
The API runs on a free host that sleeps when idle, so the first request can take up to a minute.

![Landing page](docs/landing.png)
![Practice room](docs/practice.png)

## How it works

1. **Read.** The PDF is read in memory with `pypdf` (limits: 2 MB, 5 pages) and the text is cleaned.
2. **Redact.** The name, emails, phone numbers and links are replaced with `[NAME]`, `[EMAIL]`,
   `[PHONE]` and `[LINK]` before any other step sees the text.
3. **Understand.** Skills are matched against a vocabulary and project titles are found under a
   PROJECTS heading.
4. **Ask.** Questions come from a built-in bank: two per project, technical questions for the skills
   found, and behavioural questions. Each has a note on what a good answer covers.

The API returns the redacted text, what was removed, the skills and the questions, so the
frontend can show exactly what was used.

## Privacy

- Resumes are processed in memory and never written to disk or logged.
- Redaction is rule-based and runs before anything else. It is best-effort: the name is taken from
  the first line of the resume unless you type it in, so check the redacted text shown in the app.
- No language model is used yet, so no resume text goes to a third party.

## API

`POST /questions` (multipart form): `file` (PDF, required), `name` (optional, your name as written).

```json
{
  "redacted_text": "[NAME]\n[PHONE] | [EMAIL] | Kochi, Kerala, India ...",
  "removed": { "name": 1, "email": 1, "link": 2, "phone": 1 },
  "skills": ["Python", "SQL", "Docker"],
  "questions": [
    { "category": "project", "text": "Walk me through ...", "good_answer": "..." }
  ]
}
```

Errors return `{ "detail": "..." }` with status 422 (unreadable or empty PDF) or 413 (over 2 MB).
`GET /health` returns the status and version. Interactive docs are at `/docs`.

Browser access is allowed from localhost and `*.lovable.app`. To allow another site, set
`RESUMEROUND_ORIGINS` (comma-separated).

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
pip install -r requirements-dev.txt
python -m pytest
python -m uvicorn resumeround.api:app --reload --app-dir src
```

Open http://127.0.0.1:8000/docs, choose **POST /questions** and upload `samples/sample_resume.pdf`
(a fictional resume made for testing).

### Docker

```bash
docker build -t resume-round .
docker run -p 8000:8000 resume-round
```

## Project layout

```
src/resumeround/
  resume.py      PDF to clean text, with clear errors
  redaction.py   name, email, phone and link removal
  skills.py      skill detection
  projects.py    project title detection
  bank.py        the question bank
  questions.py   builds the practice interview
  api.py         FastAPI app
tests/           60 tests, including the sample resume end to end
```

CI runs Ruff, the tests and a Docker build-and-start check on every pull request.

## Status

| Stage | State |
|---|---|
| Resume PDF reading and cleaning | done |
| Redaction of contact details | done |
| Question generation from a built-in question bank | done |
| API | done |
| React frontend ([resume-round-web](https://github.com/mukundanvs/resume-round-web)) | done |
| Docker and hosting | done |
| Model-written questions | planned |

## Licence

MIT