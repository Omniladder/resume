# 0014 — ATS-friendly header and a non-ASCII check

**Status:** Accepted. Extends [0003](0003-verify-every-edit-parse-and-page-count.md) with a new check. Does not change the layout rules in 0008 or 0012.

## Context

The resume was reviewed for how it parses. Header icons (FontAwesome glyphs) came out as junk characters, the two-column header table could scramble reading order, and "∼" did not extract cleanly. Applicant tracking systems read the extracted text, so these hurt.

## Decision

- The header is centered plain text: name, clearance line, one contact line, one links line. No icons, no table.
- Use plain "about" in place of a tilde glyph. Do not use `\textasciitilde`, which extracts as a different glyph.
- `scripts/check_resume.py` fails on any non-ASCII character in the extracted text, except bullets, en and em dashes, and curly quotes.

## Consequences

- Any icon or symbol added later fails the check until it is replaced with plain text.
- The header is less decorative than the template's original. That is intentional.

## Keywords

ATS, parsing, header, icons, non-ASCII check, extraction, plain text
