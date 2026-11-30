"""Build the LaTeX resume and verify it: exactly one page, and the text parses cleanly.

Usage: .venv/bin/python scripts/check_resume.py (run from anywhere)
Builds resume.tex with pdflatex into build/, then checks the PDF.
Exit code 0 only if the build succeeds, the PDF is 1 page, every required
string is in the extracted text, and the text has no LaTeX leftovers.
"""

import re
import subprocess
import sys
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "resume.tex"
BUILD_DIR = ROOT / "build"
PDF = BUILD_DIR / "resume.pdf"

REQUIRED = [
    "Dustin O'Brien",
    "dustintobrien@gmail.com",
    "Top Secret",
    "Experience",
    "Certifications",
    "Projects",
    "Technical Skills",
    "Education",
    "ARR",
    "Salisbury University",
    "Monolith IDE",
    "Attention Chess Bot",
    "Chapp",
]
# Things that should never appear in parsed text: LaTeX macros, markdown, placeholders.
BAD_PATTERNS = [r"\\[a-zA-Z]+", r"\*\*", r"�", r"\bNone\b", r"\bnull\b", r"\{|\}"]


def build() -> str:
    """Run pdflatex and return its log. Raises if the build fails."""
    BUILD_DIR.mkdir(exist_ok=True)
    result = subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"-output-directory={BUILD_DIR}", SOURCE.name],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(result.stdout[-3000:])
        raise SystemExit("FAIL: pdflatex build failed")
    return result.stdout


def main() -> int:
    build()
    reader = PdfReader(str(PDF))
    pages = len(reader.pages)
    raw = "\n".join(page.extract_text() or "" for page in reader.pages)
    # Typeset output uses curly quotes; normalize so checks match the source text.
    text = raw.replace("’", "'").replace("‘", "'")
    failures = []
    if pages != 1:
        failures.append(f"PDF has {pages} pages, expected 1")
    for needle in REQUIRED:
        if needle not in text:
            failures.append(f"missing text: {needle!r}")
    allowed = set("\u2022\u2013\u2014\u2019\u2018\u201c\u201d\u2026")
    odd = sorted({ch for ch in text if ord(ch) > 127 and ch not in allowed})
    if odd:
        failures.append(f"unexpected non-ASCII characters: {odd}")
    for pattern in BAD_PATTERNS:
        hit = re.search(pattern, text)
        if hit:
            failures.append(f"suspicious text matches {pattern!r}: {hit.group(0)!r}")
    print(f"pdf: {PDF}")
    print(f"pages: {pages}")
    print(f"chars extracted: {len(text)}")
    print("--- extracted text ---")
    print(text)
    print("--- checks ---")
    if failures:
        for f in failures:
            print("FAIL:", f)
        return 1
    print("PASS: 1 page, all required text present, parse is clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
