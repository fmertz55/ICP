# BioSystems submission

Manuscript BIOSYS-D-26-01842, *The Constrained Future: Testing an
Information-Constraint Principle for Persistence Across Carrier Replacement*,
Hypothesis article. Revision 2 was resubmitted on 12 December 2026.

## Where things are

Three different things used to be called "submission". They are now kept
apart:

| Path | What it is |
|---|---|
| `submission/biosystems/` (here) | **Editable sources**: cover letters, highlights, checklist, presubmission inquiry. Edit these. |
| `output/submission/biosystems_r1/`, `_r2/` | **Frozen records** of exactly what was sent to the journal, with `SHA256SUMS.txt`. Do not edit. |
| `output/pdf/` | **Built PDFs**, regenerable with `make`. |

Manuscript sources live in `manuscript/revision_r1_main.tex` and
`manuscript/sections_r1/`; figures in `manuscript/figures/`.

## Files here

- `cover_letter_icp.md` — current (R2) cover letter
- `cover_letter_icp_r1_submitted.md` — the R1 letter, as submitted
- `highlights.txt` — five highlights, each within Elsevier's 85 characters
- `submission_checklist.md` — administrative checklist
- `presubmission_inquiry.md` — the July 2026 inquiry to the Editor-in-Chief

## Build

    make revision_r2     # current paper -> output/pdf/icp_biosystems_revision_r2.pdf

`make revision_r1` is retired and exits with an error: it used to overwrite the
frozen R1 PDF. To rebuild R1, check out tag `biosys-r1-submitted`.
`make submission_july` builds the superseded 47-page July version.

## Figures and AI disclosure

R1 was figure-free. R2 includes three explanatory schematics. BioSystems'
author guide permits AI-assisted *explanatory* images (flow charts, timelines,
schematic conceptual illustrations, experimental workflow diagrams) when they
are disclosed in each caption and in the general AI declaration, and prohibits
only AI-generated or AI-altered primary research images and graphical
abstracts. No figure here shows data. Each caption names the tool, its version
and how it was used, and the declaration of generative AI in
`manuscript/revision_r1_main.tex` matches. Any graphical abstract must be drawn
without generative AI.

## Format

The source is submission-neutral rather than dependent on a publisher class.
BioSystems permits a consistent reference style at initial submission and
accepts editable LaTeX sources. The submitted manuscript is a single flattened
`.tex` with the bibliography inlined, so no `.bbl` or `.bib` is uploaded. On
acceptance, migrate the same content to the then-current Elsevier production
template if requested.
