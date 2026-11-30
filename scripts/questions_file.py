"""Print the practice interview built from a resume PDF.

Usage: python scripts/questions_file.py samples/private/resume.pdf
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from resumeround.questions import generate_questions  # noqa: E402
from resumeround.redaction import redact  # noqa: E402
from resumeround.resume import extract_resume_text  # noqa: E402


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python scripts/questions_file.py <resume.pdf>")
        raise SystemExit(1)
    text = redact(extract_resume_text(Path(sys.argv[1]).read_bytes())).text
    for number, question in enumerate(generate_questions(text), start=1):
        print(f"{number}. [{question.category}] {question.text}")
        print(f"   Good answer: {question.good_answer}\n")


if __name__ == "__main__":
    main()
