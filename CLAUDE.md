# CLAUDE.md

Guidance for Claude Code when working in this repo: building Dustin O'Brien's resume.

## What this is

A one-page resume built in LaTeX from the Jake-style template in `old/LATEX/resume.tex`. The active source is `resume.tex` at the repo root. Architecture decisions live in `docs/arch/`.

## Structure

```
CLAUDE.md                     this file
README.md                     how to build and check the resume
resume.tex                    the resume source; edit the body after \begin{document}; keep the preamble and macros
scripts/check_resume.py       builds the PDF, checks the page count, parses the text, and fails on problems
build/                        pdflatex output (PDF, aux, log), gitignored
.venv/                        Python venv for check_resume.py (pypdf), gitignored
docs/arch/                    architecture decision records (ADRs), read before structural changes
old/                          old resumes, cover letters, and documents; the LaTeX template is old/LATEX/resume.tex; reference only, never edited
new-portfolio-website/        portfolio site; data.json is the source for projects, dates, and hackathon detail
hidden/                       cloned project repos (Chapp, Monolith_IDE, Attention_Chess_Bot), used to check technologies
```

## Workflow

```bash
cd /home/omniladder/projects/resume
python3 -m venv .venv && .venv/bin/pip install pypdf   # one-time
.venv/bin/python scripts/check_resume.py               # build + verify; run after every edit
```

The PDF is `build/resume.pdf`.

## Rules

- **Verify every edit.** After any change to `resume.tex`, run `scripts/check_resume.py`. The PDF must be exactly one page and the extracted text must parse cleanly. A failed check means the change is not finished. See [0003](docs/arch/0003-verify-every-edit-parse-and-page-count.md) and [0008](docs/arch/0008-latex-from-old-jake-template.md).
- **Keep the template.** Do not change the preamble or the custom macros to restyle the resume. Content goes in the body only. Restyling needs a new ADR.
- **One page.** When space runs out, cut the least important bullet first. Do not shrink type or margins to force a fit. See [0008](docs/arch/0008-latex-from-old-jake-template.md).
- **Facts come from data.json.** Every title, date, employer, project stack, certification, clearance, and award comes from `new-portfolio-website/data.json`. Do not use figures from the owner's brief that data.json lacks. If a fact is missing, leave it out and say so. See [0009](docs/arch/0009-portfolio-data-json-is-the-source.md) and [0004](docs/arch/0004-content-from-sources-no-invented-facts.md).
- **Voice.** Confident, impact-first, strong verbs (Built, Delivered, Led). No hedging ("assisted with", "helped"). The owner wants this voice.
- **Scope.** Experience, Certifications, Projects, Skills, Education, in that order. Tutoring and the sysadmin role stay off. See [0005](docs/arch/0005-scope-and-section-choices.md), [0006](docs/arch/0006-include-summer-ai-internship.md), and [0007](docs/arch/0007-engineeringresumes-theme-and-cert-scope.md).
- **Do not edit `old/`.** It is reference material. Copy from it; never change it.
- **Privacy.** Contact details and personal information never go to outside services unless the owner explicitly asks.
- **Commits.** Commit or push only when asked.

## Recording decisions

When the owner makes a decision about the resume's structure, layout, sourcing, or scope, do this in the same turn:

1. Add a new numbered file in `docs/arch/` (Context / Decision / Consequences / Keywords). Never edit an old ADR. Supersede it instead.
2. Add a row to the index below.
3. Update this file if the decision changes the Structure, Workflow, or Rules sections.

## ADR index

| # | Decision |
|---|---|
| [0001](docs/arch/0001-rendercv-for-resume-generation.md) | ~~RenderCV from YAML~~ superseded by 0008 |
| [0002](docs/arch/0002-one-page-readable-layout.md) | One page, letter size, readable body text; layout numbers superseded by 0008 |
| [0003](docs/arch/0003-verify-every-edit-parse-and-page-count.md) | Every edit must pass the one-page and clean-parse check |
| [0004](docs/arch/0004-content-from-sources-no-invented-facts.md) | No invented facts (source priority superseded by 0009) |
| [0005](docs/arch/0005-scope-and-section-choices.md) | Section order and what stays off the resume |
| [0006](docs/arch/0006-include-summer-ai-internship.md) | Summer 2024 AI software internship added to Experience |
| [0007](docs/arch/0007-engineeringresumes-theme-and-cert-scope.md) | RenderCV engineeringresumes theme; in-progress cert removed (theme superseded by 0008) |
| [0008](docs/arch/0008-latex-from-old-jake-template.md) | Build the resume in LaTeX from the old Jake-style template |
| [0009](docs/arch/0009-portfolio-data-json-is-the-source.md) | data.json is the source for resume facts; brief figures not in it are dropped (supersedes 0004 priority) |
| [0010](docs/arch/0010-title-junior-cloud-engineer-override.md) | Resume title is Junior Cloud Engineer, overriding data.json (exception to 0009) |
| [0011](docs/arch/0011-owner-supplied-accomplishments.md) | Owner-stated accomplishments may go on the resume even if data.json lacks them; no GPA or Dean's List |
| [0012](docs/arch/0012-technical-skills-old-layout.md) | Technical Skills uses the old LaTeX row layout; Monolith IDE has no date |
| [0013](docs/arch/0013-cut-low-signal-skills-keep-kubernetes.md) | Cut low-signal skills and bullets; keep Kubernetes visible |
| [0014](docs/arch/0014-ats-parse-friendly-header-and-ascii-check.md) | ATS-friendly plain header; check fails on unexpected non-ASCII |
| [0015](docs/arch/0015-preamble-cleanup-and-comments.md) | Preamble cleanup: unused packages and macros removed, comments rewritten (amends 0008) |
