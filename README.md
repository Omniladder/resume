# Resume

Dustin O'Brien's one-page resume, written in LaTeX and checked for layout and parsing.

## Files

- `resume.tex`: the resume source. Edit the body (after `\begin{document}`) to change content. The preamble holds the layout and macros.
- `scripts/check_resume.py`: builds the PDF and checks it. It fails if the PDF is not one page, if required text is missing, or if the extracted text has leftover LaTeX or unexpected characters.
- `build/`: build output, including `resume.pdf`. Generated, not edited by hand.
- `docs/arch/`: architecture decision records explaining why the resume is built this way.
- `CLAUDE.md`: working rules for editing the resume.

## Build and check

```bash
python3 -m venv .venv
.venv/bin/pip install pypdf          # one-time
.venv/bin/python scripts/check_resume.py
```

Needs `pdflatex` (a TeX Live install). The PDF is written to `build/resume.pdf`.

## Sources

Facts come from the portfolio's `data.json` (`new-portfolio-website/`). `old/LATEX/resume.tex` is the template the layout is based on. See `docs/arch/` for the details.
