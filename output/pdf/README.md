# Manuscript PDFs

This folder holds **built PDFs, which are regenerable** from `make`. The
**frozen record of what was actually sent to the journal** is not here: it is
in `../submission/biosystems_r1/` and `../submission/biosystems_r2/`, with
checksums.

**Current paper:** `icp_biosystems_revision_r2.pdf` — *The Constrained Future:
Testing an Information-Constraint Principle for Persistence Across Carrier
Replacement*, 27 pages, the revision resubmitted to BioSystems (Hypothesis
article, BIOSYS-D-26-01842) on 12 December 2026. Rebuild with
`make revision_r2`. The copy submitted to the journal is
`../submission/biosystems_r2/icp_constrained_future_r2.pdf`, SHA-256
`340a9bd3e4fc8ee4b339f887198f8ff51cb6745c59f9cd3ffe04025168e922f5`; it is the same text, built from a
flattened single-file source, so its line breaks differ by one line.

## Superseded, kept for the record

- `icp_biosystems_revision_r1.pdf` — 19-page R1 revision submitted 7 November
  2026, *A Testable Information-Constraint Principle for Persistent
  Organization*. Frozen; tag `biosys-r1-submitted`. SHA-256:
  `987d99fde449f42824d0c37378ce204de5b5667e48527a5d4f934c08d996ad96`
- `icp_biosystems_submission.pdf` — 47-page July 2026 version, the one the
  Editor-in-Chief asked to be reduced. SHA-256:
  `0ac2b3d4800f1cfa2f40030f67e37bffbec96a50b27c014d09205c7d73341f40`.
  Rebuild with `make submission_july`. Its deterministic source archive and
  build manifest were removed on 12 December 2026 as stale; they remain in git
  history at commit 5ff24bf.

## Not part of the journal submission

- `iota_icp_scientific_synthesis.pdf` — 31-page technical synthesis, viability
  audit, and research architecture. SHA-256:
  `c2b1a5d5d4a78d8ee541e0afda24bc4da2ccfadbd645ef22484b1a3f25f7156b`
- `how_the_past_changes_what_can_happen_next.pdf` — 13-page plain-language
  companion, including references. SHA-256:
  `ea57c5b4159dc5999501f174a7d8732d49719318491f1767a9a5ec1f32d7ab9e`
