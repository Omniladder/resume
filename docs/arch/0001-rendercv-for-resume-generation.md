# 0001 — Generate the resume with RenderCV from YAML

**Status:** Accepted

## Context

The resume has been maintained as a LaTeX file, several Word and ODT files, and a pile of one-off PDFs (see `old/`). Every new role meant copying a file and editing it by hand, and the versions drifted apart. The resume needs to be one source of truth that is easy to tailor, and the PDF needs to be machine-readable for applicant tracking systems (ATS).

## Decision

- Use [RenderCV](https://docs.rendercv.com) (v2.8, installed as `rendercv[full]`). The resume is a YAML file, `new-resume/Dustin_OBrien_Resume.yaml`, that RenderCV renders to Typst and then PDF.
- The YAML is the only place resume content lives. Do not hand-edit the generated `.typ`, `.pdf`, `.md`, or `.html` files in `rendercv_output/`.
- Render with `new-resume/.venv/bin/rendercv render new-resume/Dustin_OBrien_Resume.yaml`. The Python venv lives in `new-resume/.venv/` and is gitignored.

## Consequences

- Tailoring for a job means editing one YAML file and re-rendering.
- RenderCV's `classic` theme is the only theme in use. A custom theme needs a new ADR.
- Output is text-based PDF, so it can be parsed by ATS tools. That is verified on every edit (see [0003](0003-verify-every-edit-parse-and-page-count.md)).
- The old LaTeX and Word files stay under `old/` for reference only. Nothing in `old/` is rebuilt or edited.

## Keywords

RenderCV, resume, YAML, Typst, PDF, ATS, LaTeX replacement, single source of truth
