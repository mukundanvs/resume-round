# ResumeRound

[![CI](https://github.com/mukundanvs/resume-round/actions/workflows/ci.yml/badge.svg)](https://github.com/mukundanvs/resume-round/actions/workflows/ci.yml)

Upload your resume and get a practice interview built from it: questions about
your own projects, skills and experience, each with a note on what a good
answer covers.

## Planned features
- Resume PDF reading with clear error messages
- Removal of personal details before anything leaves the server
- Questions in categories: projects, technical, behavioural
- Practice mode with a timer
- A built-in question bank so the site still works without a language model

## Status

| Stage | State |
|---|---|
| Resume PDF reading and cleaning | done |
| Redaction of contact details | done |
| Question generation from a built-in question bank | done |
| API | done |
| React frontend | planned |
| Model-written questions | planned |
| Docker and deployment | planned |

## Privacy
Resumes are processed in memory and never stored. Contact details are removed
before any text is sent to a model.

## Development
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
python -m ruff check .
python -m pytest
```
## Run the API
```bash
python -m uvicorn resumeround.api:app --reload --app-dir src
```
Open http://127.0.0.1:8000/docs, choose **POST /questions**, upload a PDF, and press Execute.

## Run with Docker
```bash
docker build -t resume-round .
docker run -p 8000:8000 resume-round
```
The API is then at http://127.0.0.1:8000/docs.

## Licence
MIT