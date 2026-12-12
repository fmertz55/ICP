BioSystems BIOSYS-D-26-01842 -- revision 2 package
Built 12 December 2026 from ICP commit d2d35bc6ef935b7ca3b7f40ea0a8e6b4feb78737

Title (as it must read in Editorial Manager):
  The Constrained Future: Testing an Information-Constraint Principle for
  Persistence Across Carrier Replacement

Files
  icp_constrained_future_r2.tex   flattened manuscript source, self-contained;
                                  the bibliography (52 entries) is inlined as a
                                  thebibliography environment, as in the R1
                                  submission, so no .bbl or .bib is needed
  icp_constrained_future_r2.pdf   27 pages, built from the .tex in this folder
  fig1_record_role.pdf            Figure 1 (vector)
  fig2_ledger_carrier.pdf         Figure 2 (vector)
  fig3_ino1_design.pdf            Figure 3 (vector)
  highlights.txt                  5 highlights, each within 85 characters
  biosystems_cover_letter_r2.tex  cover letter source
  biosystems_cover_letter_r2.pdf  cover letter, 2 pages
  declaration_of_interest_r2.pdf  Elsevier declaration of interests, unsigned
  declaration_of_interest_r2_SIGNED.local.pdf
                                  the signed copy that was uploaded. Kept
                                  locally only and git-ignored: a handwritten
                                  signature does not belong in a public repo.
  SHA256SUMS.txt                  checksums for the files above

Rebuild (from inside this folder; no bibtex step):
  pdflatex icp_constrained_future_r2
  pdflatex icp_constrained_future_r2

Upload to Editorial Manager: the cover letter, highlights, the .tex, and the
three figure PDFs in the order fig1, fig2, fig3. Nothing else.

Length, measured on the body of the numbered sections
  presubmission draft   12,118 prose + 511 table
  R1 as submitted        4,461 prose + 310 table
  this revision          6,060 prose + 895 table + 560 figure captions
  half of the draft      6,059 prose / 6,314 prose+tables
  share of the draft     50.0% prose, 55.1% with tables, 59.5% with captions
  abstract               246 words (journal limit 250)

Reviewer responses are entered in the peer review platform, not in this
folder; the drafts are response_r1.txt and response_r2.txt in the chat that
produced this package.

Not to be rebuilt: output/pdf/icp_biosystems_revision_r1.pdf and
output/submission/biosystems_r1/ are the R1 record and must stay unchanged.
Do not run 'make revision', which overwrites the first of those.
