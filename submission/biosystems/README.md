# BioSystems submission package

Primary manuscript source:

- `manuscript/submission_main.tex`

Build from the repository root with:

```sh
make submission
```

The resulting review PDF is:

- `output/pdf/icp_biosystems_submission.pdf`

The same target also creates the submission-source artifacts:

- `output/submission/icp_biosystems_sources.zip`
- `output/submission/icp_biosystems_sources.zip.sha256`
- `output/pdf/icp_biosystems_submission.pdf.sha256`
- `output/submission/icp_biosystems_build_manifest.json`

The ZIP contains the journal-facing master, every referenced section source,
the BibTeX database, and the support files in this directory. Members are
sorted and carry fixed timestamps and permissions, so an unchanged source tree
produces the same archive hash. The JSON manifest records hashes for every
packaged input, the build scripts, the PDF and ZIP, together with the Git commit,
branch, and source-path status used for the build. Verify the complete artifact
set independently with:

```sh
python3 scripts/validate_icp_submission.py --artifacts
```

The R1 submission was figure-free. That decision has been reversed for the R2
revision: BioSystems' author guide permits AI-assisted *explanatory* images
(flow charts, timelines, schematic conceptual illustrations, experimental
workflow diagrams) when they are disclosed in each caption and in the general
AI declaration, and prohibits only AI-generated or AI-altered primary research
images and graphical abstracts. The three figures in `manuscript/figures/` are
explanatory schematics; none shows data. Each caption names the tool, its
version and how it was used, and the declaration of generative AI in
`manuscript/revision_r1_main.tex` matches. Any graphical abstract must be
drawn without generative AI.

`highlights.txt`, the presubmission inquiry, the cover letter, and the final
administrative checklist are stored in this directory.
`cover_letter_icp_r1_submitted.md` preserves the cover letter as submitted with
R1; `cover_letter_icp.md` is the current (R2) letter.

Build the R2 revision with the commands in `docs/` or directly with latexmk on
`manuscript/revision_r1_main.tex`, writing to `output/submission/biosystems_r2/`.
Do **not** run `make revision`: that target overwrites
`output/pdf/icp_biosystems_revision_r1.pdf`, which must stay as submitted.

The source is intentionally submission-neutral rather than dependent on a
locally unavailable publisher class. BioSystems permits a consistent reference
style at initial submission and accepts editable LaTeX sources. On acceptance,
migrate the same content to the then-current Elsevier production template if
requested.
