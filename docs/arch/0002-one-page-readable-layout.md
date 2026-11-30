# 0002 — One page, letter size, readable at a glance

**Status:** Accepted

## Context

A recruiter or ATS spends seconds on a resume. The old versions ran to two pages or got squeezed into tiny type. The target is a cleared cloud engineer role, so the document should look clean and professional on US letter paper.

## Decision

- US letter, exactly one page. Anything that overflows is cut or tightened, never shrunk below the floor.
- Body text 9.5pt, section titles 11pt, name 22pt. Do not go below 9pt for body text.
- Left-aligned text, not justified. Justified text spreads word gaps and parses less cleanly.
- RenderCV `classic` theme, default colors, margins 0.45in top and bottom and 0.55in left and right.
- Section order: Experience, Certifications, Projects, Skills, Education. Experience is the largest section, with ARR first and COSMOS next. Hackathon awards sit under Education.
- Tutoring and the sysadmin role are left out.

## Consequences

- Every content change must be re-checked for page count (see [0003](0003-verify-every-edit-parse-and-page-count.md)). Adding a bullet can push the resume to two pages.
- When space runs out, cut the least important bullet first. Do not reduce type size below the floor above.
- Long bullets cost a page. Keep each one to two rendered lines where possible.

## Keywords

one page, letter size, readability, font size, left alignment, section order, layout, classic theme
