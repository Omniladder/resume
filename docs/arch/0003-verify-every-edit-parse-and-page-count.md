# 0003 — Verify every edit: one page and a clean text parse

**Status:** Accepted

## Context

A resume can look fine on screen and still fail in practice in two ways. It can spill onto a second page, or its text can come out garbled or out of order in the PDF text layer, which is what ATS parsers and copy-paste read. Visual review alone misses the second failure.

## Decision

After every change to `Dustin_OBrien_Resume.yaml`, run:

```bash
new-resume/.venv/bin/python new-resume/scripts/check_resume.py
```

The script renders the PDF and then checks:

1. The PDF has exactly one page.
2. The extracted text (via `pypdf`) contains each required string: name, email, section titles, ARR, Salisbury University, clearance, and the three projects.
3. The extracted text has no leftover markdown (`**`), no escape sequences, no replacement characters, no `None` or `null`, and no runs of stray whitespace.

The script exits non-zero on any failure. A change is not done until it passes. Also look at the rendered PNG in `rendercv_output/` when layout changes.

## Consequences

- A failed check means the change is not finished. Fix it or revert it, and say so. Do not report success.
- The check depends on `pypdf` and RenderCV. Both are installed in `new-resume/.venv/` (see [0001](0001-rendercv-for-resume-generation.md)).
- Adding a new required string means updating `REQUIRED` in the script in the same change.

## Keywords

verification, page count, pypdf, text extraction, ATS parse, check script, regression check
