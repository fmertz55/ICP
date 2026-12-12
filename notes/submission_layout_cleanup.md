# Submission artifacts: where they are, and what to clean up

Written 12 December 2026, just after the BIOSYS-D-26-01842 R2 resubmission.
Nothing here has been deleted or moved. This is a survey plus a proposed plan,
to be carried out deliberately rather than in the middle of a submission.

## The problem

"Submission" currently means three different things in this repository, in
four locations, and two of them hold the only copies of material we would not
be able to reconstruct.

| Location | Holds | Git | Keep? |
|---|---|---|---|
| `submission/biosystems/` | Editable source: cover letters, highlights, checklist, presubmission inquiry | tracked | Yes, this is the working source of truth |
| `output/submission/biosystems_r1/` | The R1 package exactly as submitted, 7 Nov 2026 | **untracked** | Yes, as a frozen record |
| `output/submission/biosystems_r2/` | The R2 package exactly as submitted, 12 Dec 2026 | **untracked** | Yes, as a frozen record |
| `output/submission/*.zip`, `*.json`, `*.sha256` | Artifacts of the old `make submission` target, built from the pre-R1 long manuscript | tracked | Probably stale; verify before removing |
| `output/pdf/icp_biosystems_submission.pdf` | The pre-R1 long manuscript | tracked | Historical; decide |
| `output/pdf/icp_biosystems_revision_r1.pdf` | R1 review PDF | tracked | Yes |
| `tmp/latex/submission/`, `tmp/pdfs/icp-submission*` | Build scratch | ignored via `tmp/` | Disposable |

## The risk worth fixing first

`biosystems_r1/` and `biosystems_r2/` are untracked. They are the only copies
of the exact bytes sent to the journal. The `biosys-r1-submitted` tag records
the sha256 of the R1 .tex and .pdf in its message, but not their contents, so
if this disk fails the artifacts themselves are gone and only the hashes
survive. Decide one of:

1. Track them. They are ~1.7 MB in total, which is acceptable for a record of
   what was actually submitted. This is the recommended option.
2. Keep them untracked but back them up outside the repository, and say where
   in this file.

## Confusions to resolve

- Two meanings of "submission": the editable sources in `submission/` and the
  built packages in `output/submission/`. Consider renaming the latter to
  `output/submitted/`, or the former to `submission_sources/`.
- `make submission` builds the pre-R1 long manuscript into
  `output/pdf/icp_biosystems_submission.pdf`. That target no longer
  corresponds to anything live and invites mistakes. Either retire it or
  rename it to something like `make longform`.
- `make revision` writes to `output/pdf/icp_biosystems_revision_r1.pdf`, the
  frozen R1 record. It must not be run. Either delete the target or point it
  at a scratch path. The R2 package was built by hand for this reason.
- `output/submission/icp_biosystems_sources.zip` and its manifest were built
  by `scripts/package_icp_submission.py` for the long manuscript. Check
  whether that script and `scripts/validate_icp_submission.py` are still
  wanted before relying on either.

## Suggested order of work

1. Decide tracked vs backed-up for the r1 and r2 packages, and do it.
2. Tag the R2 submission (see below), so both submissions have frozen records.
3. Retire or rename the stale `make` targets.
4. Only then delete scratch and superseded artifacts.

## Outstanding commands (run in Terminal, not from a chat session)

    cd /Users/douglasclark/ICP
    git push origin main
    git tag -a biosys-r2-submitted -m "BIOSYS-D-26-01842 revision 2 as submitted to BioSystems (12 Dec 2026)"
    git push origin biosys-r2-submitted

Pushes are blocked from the Cowork connection, so these have to be run locally.
