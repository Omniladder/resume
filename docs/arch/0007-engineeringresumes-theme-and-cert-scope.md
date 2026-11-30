# 0007 — Switch to the engineeringresumes theme; drop the in-progress certification

**Status:** Accepted. Supersedes the theme and margin parts of [0001](0001-rendercv-for-resume-generation.md) and [0002](0002-one-page-readable-layout.md), and the certification list in [0005](0005-scope-and-section-choices.md).

## Context

The `classic` theme looked generic. The owner asked for a layout closer to Jake Gutierrez's LaTeX resume template, which the old `old/LATEX/resume.tex` is based on. RenderCV ships an `engineeringresumes` theme modeled on that template: a centered name and contact block, full-width section rules, and bold-left and date-right entry rows.

The owner also asked to remove AWS Certified Solutions Architect – Professional, which was marked in progress.

## Decision

- Use RenderCV's `engineeringresumes` theme.
- Keep the page at US letter, one page. Body text stays at 9.5pt and text stays left-aligned, as ADR 0002 requires. Margins are 0.4in top and bottom and 0.5in left and right. Top note and footer are off.
- Tighten section and entry spacing so the content fits on one page.
- Certifications are limited to AWS Certified Solutions Architect – Associate, CompTIA Security+, and AWS Certified Cloud Practitioner. The in-progress Professional cert is removed.

## Consequences

- Layout numbers in ADR 0002 (margins and theme) no longer apply. The one-page, font-floor, and left-alignment rules still apply.
- The check in [0003](0003-verify-every-edit-parse-and-page-count.md) still applies. It passed after this change.
- If the Professional cert is earned, add it back with a new ADR. Do not edit this one.

## Keywords

engineeringresumes, Jake template, theme, margins, certifications, scope change, supersedes
