<div align="center">

# 🎯 ResumeRound

### Privacy-first, résumé-powered interview practice

**Turn your projects and skills into a focused practice interview — after removing personal details.**

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)](https://pytest.org/)

[![CI](https://github.com/mukundanvs/resume-round/actions/workflows/ci.yml/badge.svg)](https://github.com/mukundanvs/resume-round/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**[🚀 Live Demo](https://resume-powered-interview-coach.lovable.app)** · **[🖥️ React Frontend](https://github.com/mukundanvs/resume-round-web)** · **[📡 API](#-api-reference)** · **[⚡ Setup](#-quick-start)**

</div>

---

## 🌟 What Is ResumeRound?

**ResumeRound** takes a résumé PDF, removes common personal identifiers, identifies skills and projects, and assembles a practice interview from a built-in question bank. Each question includes guidance on what a good answer could cover.

It is built as a **FastAPI backend** with a companion **React frontend** — designed to make interview practice more relevant to your experience without immediately sharing raw résumé contents with an external language model.

<div align="center">

<img src="docs/landing.png" alt="ResumeRound application landing screen" width="90%" />

<img src="docs/practise.png" alt="ResumeRound interview practice screen" width="90%" />

*The companion frontend provides an upload flow, redaction preview, and practice room.*

</div>

## ✨ Key Features

| Capability | Details |
| :--- | :--- |
| 📄 **Résumé parsing** | Reads text-based PDF résumés using `pypdf` (2 MB, 5-page limits). |
| 🔐 **Personal-data redaction** | Replaces detected names, email addresses, phone numbers, and links with markers. |
| 🧠 **Skill detection** | Matches skills against a predefined vocabulary. |
| 🛠️ **Project discovery** | Identifies project titles under the résumé's projects section. |
| 🎤 **Tailored questions** | Builds project, technical, and behavioural practice questions from a built-in bank. |
| 💡 **Answer guidance** | Returns a note on what a strong answer should cover. |
| 🧪 **Testing and CI** | Automated tests, Ruff checks, and Docker build/start checks. |

## 🏗️ Architecture

```mermaid
flowchart TD
    A["📄 Résumé PDF"] --> B["pypdf · text extraction"]
    B --> C["🔒 Personal detail redaction"]
    C --> D["Skill detection"]
    C --> E["Project title detection"]
    D --> F["📚 Built-in question bank"]
    E --> F
    F --> G["FastAPI · POST /questions"]
    G --> H["🖥️ ResumeRound Web"]
```

### 🔄 Processing Pipeline

1. **Read** the uploaded PDF in memory and extract text.
2. **Redact** detected names, emails, phone numbers, and links.
3. **Analyse** the remaining text for skills and project titles.
4. **Generate** practice questions using predefined templates and a question bank.
5. **Return** the redacted résumé, removal counts, detected skills, and questions to the frontend.

## 🔒 Privacy by Design

- Résumés are processed **in memory**, not saved to disk or written to logs.
- Redaction happens before skill/project extraction.
- The current question generator is **rule-based**, not powered by an LLM.
- Redaction is **best-effort**; users should inspect the redacted preview. The résumé name is usually inferred from the first line unless supplied explicitly.

## 🧰 Tech Stack

| Area | Technology |
| :--- | :--- |
| API | Python 3.11+, FastAPI, Uvicorn |
| PDF processing | pypdf |
| Validation & parsing | Python rules and pattern matching |
| Tests & quality | pytest, Ruff, GitHub Actions |
| Containerization | Docker |
| Frontend | [React application](https://github.com/mukundanvs/resume-round-web) |

## 📡 API Reference

| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `POST` | `/questions` | Upload a résumé and receive questions, redacted text, and detected skills. |
| `GET` | `/health` | Service status and version. |
| `GET` | `/docs` | Interactive FastAPI API documentation. |

### Example request

`POST /questions` accepts multipart form fields: `file` (required PDF) and `name` (optional).

```bash
curl -X POST http://127.0.0.1:8000/questions \
  -F "file=@samples/sample_resume.pdf"
```

### Example response (abbreviated)

```json
{
  "redacted_text": "[NAME]\n[EMAIL]\n...",
  "removed": {"name": 1, "email": 1},
  "skills": ["Python", "SQL"],
  "questions": [
    {
      "category": "project",
      "text": "Walk me through ...",
      "good_answer": "..."
    }
  ]
}
```

**Error responses:** HTTP `413` for files over 2 MB; HTTP `422` for unreadable or empty PDF content. Other browser origins can be added with the comma-separated `RESUMEROUND_ORIGINS` environment variable.

## ⚡ Quick Start

**Requirements:** Python 3.11+.

```bash
git clone https://github.com/mukundanvs/resume-round.git
cd resume-round

python -m venv .venv
```

Activate your environment:

```bash
# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

Install dependencies, run checks, and start the API:

```bash
pip install -r requirements-dev.txt
python -m pytest
python -m uvicorn resumeround.api:app --reload --app-dir src
```

Open **http://127.0.0.1:8000/docs** and try `POST /questions` with the fictional file at `samples/sample_resume.pdf`.

### 🐳 Docker

```bash
docker build -t resume-round .
docker run -p 8000:8000 resume-round
```

> **Hosted demo:** The free API host may sleep when idle; the first live upload can take up to a minute.

## 📁 Project Structure

```text
src/resumeround/
├── api.py          # FastAPI endpoints
├── resume.py       # PDF reading and text cleanup
├── redaction.py    # Contact detail redaction
├── skills.py       # Skill matching
├── projects.py     # Project discovery
├── bank.py         # Interview question bank
└── questions.py    # Assemble practice interview
tests/              # Automated tests
samples/            # Fictional test résumé
scripts/            # Developer utilities
docs/               # Application screenshots
```

## 🗺️ Roadmap

- [x] PDF extraction and validation
- [x] Personal detail redaction
- [x] Skill and project matching
- [x] Rule-based interview question bank
- [x] FastAPI and React frontend
- [x] Docker and CI
- [ ] Model-written interview questions

## 📜 License

Licensed under the [MIT License](LICENSE).

---

<div align="center">

Built by [**Mukundan V S**](https://github.com/mukundanvs) · **[Open the Web App →](https://resume-powered-interview-coach.lovable.app)**

</div>
