# 0008 — Build the resume in LaTeX from the old Jake-style template

**Status:** Accepted. Supersedes [0001](0001-rendercv-for-resume-generation.md) (RenderCV as the generator), [0002](0002-one-page-readable-layout.md) (layout numbers), and the theme and margin parts of [0007](0007-engineeringresumes-theme-and-cert-scope.md). Keeps the one-page and clean-parse rules of [0003](0003-verify-every-edit-parse-and-page-count.md) and the sourcing rules of [0004](0004-content-from-sources-no-invented-facts.md). Section order and scope in [0005](0005-scope-and-section-choices.md) and [0006](0006-include-summer-ai-internship.md) and the in-progress cert removal in [0007](0007-engineeringresumes-theme-and-cert-scope.md) still apply.

## Context

The owner said the RenderCV `engineeringresumes` output looked bad and asked for a resume built from a LaTeX resume that already looks good. The only LaTeX source in the repo is `old/LATEX/resume.tex`, a Jake Gutierrez-style template whose compiled PDF the owner liked. LaTeX is installed here (`pdflatex`).

## Decision

- The active resume is `new-resume/latex/resume.tex`. It is a copy of `old/LATEX/resume.tex` with its preamble and custom macros (`resumeSubheading`, `resumeItem`, `resumeProjectHeading`, `resumeHeader`) kept exactly as they were. Only the body after `\begin{document}` is replaced.
- Build with `pdflatex` and verify with `new-resume/scripts/check_resume.py`. Output goes to `new-resume/latex/build/` (gitignored).
- Keep `old/` untouched. Do not edit the template's preamble unless a change is needed for content and recorded in a new ADR.
- Use the template's sizes and margins: 11pt base, letter paper, and `fullpage` margins as adjusted in the preamble. Text is left-aligned, as the template sets.
- Wrap long single-line content (such as skill rows) with `\resumePlainTextSubheading` so it does not run past the right margin.
- The RenderCV source `new-resume/Dustin_OBrien_Resume.yaml` is kept for reference only. It is not built or verified anymore. Nothing in the repo still depends on it.

## Consequences

- The one-page rule still applies. Adding content can push the resume to two pages, so cut the least important bullet first.
- The check script now runs `pdflatex` instead of RenderCV, and the required strings are checked against the LaTeX output.
- RenderCV and its venv packages are no longer needed for the resume. The `.venv` stays only because the check script and old notes may refer to it; remove it if the owner decides to.

## Keywords

LaTeX, pdflatex, Jake template, old resume, preamble, one page, check script, supersedes RenderCV
