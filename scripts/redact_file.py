"""Print the redacted text of a resume PDF, to check what a model would see.

Usage: python scripts/redact_file.py samples/private/resume.pdf
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from resumeround.redaction import redact  # noqa: E402
from resumeround.resume import extract_resume_text  # noqa: E402


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python scripts/redact_file.py <resume.pdf>")
        raise SystemExit(1)
    text = extract_resume_text(Path(sys.argv[1]).read_bytes())
    result = redact(text)
    print(result.text)
    print(f"\n--- removed: {result.counts} ---")


if __name__ == "__main__":
    main()
