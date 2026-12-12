LATEXMK := latexmk
LATEXFLAGS := -pdf -interaction=nonstopmode -halt-on-error -file-line-error
PYTHON ?= python3
BUILD := tmp/latex
OUT := output/pdf
SUBMISSION_OUT := output/submission

.PHONY: all technical lay revision_r1 revision_r2 submission_july clean

all: technical lay revision_r2

technical:
	mkdir -p $(BUILD)/technical $(OUT)
	$(LATEXMK) $(LATEXFLAGS) -outdir=$(BUILD)/technical manuscript/technical_main.tex
	cp $(BUILD)/technical/technical_main.pdf $(OUT)/iota_icp_scientific_synthesis.pdf

# Builds the superseded July 2026 47-page manuscript (manuscript/sections/).
# Kept for the record; not part of the BioSystems submission line.
submission_july:
	mkdir -p $(BUILD)/submission $(OUT) $(SUBMISSION_OUT)
	$(LATEXMK) $(LATEXFLAGS) -outdir=$(BUILD)/submission manuscript/submission_main.tex
	cp $(BUILD)/submission/submission_main.pdf $(OUT)/icp_biosystems_submission.pdf
	$(PYTHON) scripts/validate_icp_submission.py
	$(PYTHON) scripts/package_icp_submission.py
	$(PYTHON) scripts/validate_icp_submission.py --artifacts

lay:
	mkdir -p $(BUILD)/lay $(OUT)
	$(LATEXMK) $(LATEXFLAGS) -outdir=$(BUILD)/lay manuscript/lay_main.tex
	cp $(BUILD)/lay/lay_main.pdf $(OUT)/how_the_past_changes_what_can_happen_next.pdf

# Retired. It overwrote output/pdf/icp_biosystems_revision_r1.pdf, which is the
# frozen record of what was submitted on 7 Nov 2026 (tag biosys-r1-submitted).
revision_r1:
	@echo "'make revision_r1' is retired: it would overwrite the frozen R1 PDF."
	@echo "Use 'make revision_r2'. To rebuild R1, check out tag biosys-r1-submitted."
	@exit 1

# Current revision (R2, submitted 12 Dec 2026). Writes a new file; overwrites
# nothing that is a submitted record.
revision_r2:
	mkdir -p $(BUILD)/revision_r2 $(OUT)
	$(LATEXMK) $(LATEXFLAGS) -outdir=$(BUILD)/revision_r2 manuscript/revision_r1_main.tex
	cp $(BUILD)/revision_r2/revision_r1_main.pdf $(OUT)/icp_biosystems_revision_r2.pdf

clean:
	$(LATEXMK) -C -outdir=$(BUILD)/technical manuscript/technical_main.tex
	$(LATEXMK) -C -outdir=$(BUILD)/submission manuscript/submission_main.tex
	$(LATEXMK) -C -outdir=$(BUILD)/lay manuscript/lay_main.tex
