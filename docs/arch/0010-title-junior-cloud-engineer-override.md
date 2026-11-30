# 0010 — Title on the resume is Junior Cloud Engineer (overrides data.json)

**Status:** Accepted. Carves an exception out of [0009](0009-portfolio-data-json-is-the-source.md) for the job title only.

## Context

`new-portfolio-website/data.json` lists the SBS role as "Software Engineer", and its profile tagline and role say the same. The owner has asked for the resume to say Junior Cloud Engineer instead. The owner is the authority on how their own title is presented.

## Decision

- The SBS title on the resume is "Junior Cloud Engineer".
- Every other fact still comes from `data.json` (see 0009).
- The header shows "Active Top Secret Clearance" on the right of the name line. It is not a title.

## Consequences

- The resume and `data.json` now disagree on the title. Do not change `data.json` to match unless the owner asks, since the site uses it too.
- If the owner changes the title again, update this ADR's successor, not this one.

## Keywords

job title, Junior Cloud Engineer, override, data.json exception, resume header
