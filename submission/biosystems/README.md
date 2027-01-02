# BioSystems submission

Manuscript BIOSYS-D-26-01842, *The Constrained Future: Testing an
Information-Constraint Principle for Persistence Across Carrier Replacement*,
Hypothesis article. Revision 2 was resubmitted on 12 December 2026.

R3 is the unsubmitted working draft of 29 December. Revision numbers in
this repository count the first submission as R1.

## Working files

| Location from the repository root | Contents |
|---|---|
| `manuscript/revision_r1_main.tex` and `manuscript/sections_r1/` | Editable paper. The filenames are historical. |
| `manuscript/figures/r3/` | Three editable TikZ diagrams and vector PDFs |
| `library/references.bib` | Source bibliography |
| `submission/biosystems/` | Editable R3 cover letter, highlights and [checklist](submission_checklist.md) |
| `output/pdf/icp_biosystems_revision_r3.pdf` | Current line-numbered proof |
| `output/submission/biosystems_r3/` | Generated standalone manuscript, proof, figures, highlights, cover letter and checksums |

Keep reviewer correspondence and signed documents private. The earlier
letters `cover_letter_icp.md` (R2) and `cover_letter_icp_r1_submitted.md`
(R1) are historical.

## Build and verification

Run `make revision_r3` from the repository root with Python 3 and Tectonic
on PATH. The builder compiles the diagrams, expands the sections, builds the
bibliography and compiles the resulting single TeX file with only its three
figure PDFs in a fresh directory. It compares cross-references and checks
the figure, table and equation counts, layout warnings, abstract and highlights.
Use the flat proof to locate the revised passages. Recheck page and line
references in the private response after any change.

    cd output/submission/biosystems_r3
    shasum -a 256 -c SHA256SUMS.txt

The R1 and R2 submission directories are frozen. `make revision_r2` verifies
the existing R2 checksums. The R1 checksums for the submitted manuscript
are in the annotation of tag `biosys-r1-submitted`. The build target
`revision_r1` remains retired. `make submission_july` and its validators
apply only to the superseded July manuscript.

## Figures and disclosure

R1 was figure-free. R2 introduced three explanatory schematics. R3 replaces
them and identifies the tool used to prepare the TikZ code in each caption
and in the general AI statement. The examples are hypothetical. The figure
files contain no primary research images.

## Standalone source

Keep `icp_constrained_future_r3.tex` and the three matching R3 figure PDFs
in one directory. The bibliography is embedded. No external bibliography
file or repository checkout is needed to compile this source.
