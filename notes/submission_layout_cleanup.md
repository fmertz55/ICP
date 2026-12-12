# Submission artifacts: layout and cleanup

Cleanup carried out 12 December 2026, after the BIOSYS-D-26-01842 R2
resubmission. This file records what the layout now is, what was changed, and
what is deliberately left.

## The layout

"Submission" used to mean three different things in four places. They are now
separated, and both READMEs state the separation:

| Path | What it is | Edit? |
|---|---|---|
| `submission/biosystems/` | Editable sources: cover letters, highlights, checklist, presubmission inquiry | Yes |
| `output/submission/biosystems_r1/`, `_r2/` | Frozen records of exactly what was sent, with `SHA256SUMS.txt` | No |
| `output/pdf/` | Built PDFs, regenerable with `make` | Regenerate |
| `tmp/` | Build scratch | Ignored by git |

## What was done

1. **The frozen packages are now tracked in git.** They were untracked, which
   meant the only copies of the exact bytes sent to the journal lived on one
   disk, while the tags recorded merely their hashes. ~1.5 MB.
2. **Build byproducts removed from both packages** (`.aux`, `.log`, `.out`).
   These were never submitted; the `.tex`, `.pdf` and cover letters are
   untouched. Verified afterwards: the R1 PDFs still match the hashes recorded
   in the `biosys-r1-submitted` tag.
3. **Stale July artifacts removed**: `icp_biosystems_sources.zip`, its
   `.sha256`, and `icp_biosystems_build_manifest.json`. They were built from
   the superseded 47-page manuscript, on a dirty tree, on a branch that no
   longer exists. They remain in git history at commit 5ff24bf.
4. **Makefile targets made safe and honest.**
   - `make revision_r1` is retired and exits 1. It used to overwrite the
     frozen R1 PDF, which is why the R2 package was built by hand.
   - `make revision_r2` is the current paper, and writes a new file.
   - `make submission` is renamed `make submission_july`, since it builds the
     superseded 47-page version.
   - `make all` no longer builds the July version.
5. **READMEs rewritten** in `output/pdf/` and `submission/biosystems/`: current
   paper, what is frozen, what is superseded, and the R2 figure and AI
   disclosure policy.
6. `.DS_Store` files removed from `output/`.
7. **The signed declaration of interests is kept out of the public repo.** The
   signed PDF is `declaration_of_interest_r2_SIGNED.local.pdf`, git-ignored by
   the `*_SIGNED.local.*` rule; the unsigned source and PDF are tracked. A
   handwritten signature in a public repository can be lifted and reused, so
   signed copies stay local. It was never pushed.

## Left deliberately

- **`scripts/validate_icp_submission.py` validates the wrong manuscript.** It
  passes against `manuscript/submission_main.tex`, the superseded July
  version, and reports its numbers (abstract 221 words, 7 keywords, 0
  figures). Those are not the current paper's (246 words, 6 keywords, 3
  figures). Either retarget it at `manuscript/revision_r1_main.tex` or retire
  it; until then do not treat a PASS as a check on the live paper. The same
  caution applies to `scripts/package_icp_submission.py`.
- **`manuscript/sections/` and `manuscript/submission_main.tex`** are the July
  47-page version, kept for the record and still buildable.
- **`tmp/`** still holds old build scratch. It is git-ignored, so it is not
  public; delete it whenever convenient.
- The checklist said seven keywords. That was right for the July version and
  wrong for R1 and R2, which have six; it now says six.
