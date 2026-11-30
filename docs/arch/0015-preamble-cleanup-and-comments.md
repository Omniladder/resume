# 0015 — Preamble cleanup: unused packages and macros removed, comments rewritten

**Status:** Accepted. Amends [0008](0008-latex-from-old-jake-template.md), which said to keep the preamble and macros unchanged. Layout values are unchanged.

## Context

The owner asked to remove unused macros and to keep comments, but make them relevant and current. The old template's comments described options that were not used, and several macros and packages were left over from the template.

## Decision

- Removed macros the body never calls: `resumeSubDetailheading`, `resumeSubSubheading`, `resumeSubItem`, `resumeBasicListStart`/`End`, and `resumeSimpleListStart`/`End`.
- Removed packages the body no longer uses: `latexsym`, `marvosym`, `verbatim`, `tabularx`, and `fontawesome` (icons were removed in 0014).
- Kept `styledSection` because `\resumeHeader` calls it. Kept `titlesec`, `fullpage`, `enumitem`, `hyperref`, `fancyhdr`, `babel`, `xcolor`, and `color`.
- Rewrote the comments to describe what each setting and macro does and how to change it. Removed the commented-out font options and the old credits banner, except for the template attribution.

## Consequences

- Margins, spacing, fonts, and section styling are unchanged. The one-page check still passes.
- To use a removed macro again, copy it back from the template in `old/LATEX/resume.tex`.
- Future preamble edits should update the comments in the same change.

## Keywords

preamble, LaTeX cleanup, macros, packages, comments, Jake template, amends 0008
