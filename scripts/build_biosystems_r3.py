#!/usr/bin/env python3
"""Compile the editable paper, then verify the standalone journal source."""

import hashlib
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAIN = ROOT / "manuscript/revision_r1_main.tex"
FIGURES = ROOT / "manuscript/figures/r3"
SUPPORT = ROOT / "submission/biosystems"
OUTPUT = ROOT / "output/submission/biosystems_r3"
PROOF = ROOT / "output/pdf/icp_biosystems_revision_r3.pdf"
STEM = "icp_constrained_future_r3"
LETTER = "biosystems_cover_letter_r3"
DECLARATION = "declaration_of_interest_r3"


def check(ok, detail):
    if not ok:
        raise SystemExit(detail)


def compile_tex(tex):
    result = subprocess.run(
        ["tectonic", "--keep-intermediates", "--keep-logs", tex.name],
        cwd=tex.parent, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
    )
    check(result.returncode == 0, result.stdout)
    log = tex.with_suffix(".log").read_text(errors="replace")
    problems = re.findall(
        r"^.*(?:undefined|multiply defined|Overfull|Missing character|Rerun to get).*$",
        log, re.M | re.I,
    )
    check(not problems, f"{tex.name}: " + "\n".join(problems))
    return tex.with_suffix(".pdf")


def build(work):
    paper = MAIN.read_text()
    paper = re.sub(r"\\input\{([^}]+)\}", lambda m: (ROOT / (m[1]+".tex")).read_text(), paper)
    paper = paper.replace("manuscript/figures/r3/", "")
    figures = sorted(FIGURES.glob("fig*.tex"))
    check(len(figures) == 3, "Expected three figure sources")
    images = []
    for source in figures:
        compiled = compile_tex(shutil.copyfile(source, work / source.name))
        images.append(compiled)
        check(paper.count("{" + compiled.name + "}") == 1, f"Check {compiled.name}")
    abstract = paper.split(r"\begin{abstract}")[1].split(r"\end{abstract}")[0]
    check(len(abstract.split()) <= 250, "Abstract exceeds 250 words")
    highlights = SUPPORT / "highlights.txt"
    lines = highlights.read_text().splitlines()
    check(3 <= len(lines) <= 5 and all(0 < len(x) <= 85 for x in lines), "Check highlights")
    # Build with the source bibliography first. No bbl, bib, or paths to the
    # repository may be needed by the journal when it compiles the flat file.
    (work / "library").mkdir()
    shutil.copyfile(ROOT / "library/references.bib", work / "library/references.bib")
    source = work / f"{STEM}.tex"
    source.write_text(paper)
    compile_tex(source)
    bbl = source.with_suffix(".bbl").read_text()
    bibitems = bbl.count(r"\bibitem")
    check(bibitems > 0, "Empty bibliography")
    flat = paper.split(r"\bibliographystyle")[0] + bbl + "\n\\end{document}\n"
    check(not re.search(r"\\(?:input|include|bibliography)\{", flat), "External input left")
    standalone = work / "standalone"
    standalone.mkdir()
    for image in images:
        shutil.copyfile(image, standalone / image.name)
    tex = standalone / source.name
    tex.write_text(flat)
    pdf = compile_tex(tex)
    aux = tex.with_suffix(".aux").read_text()
    check(aux.count(r"\bibcite{") == bibitems, "Incomplete bibliography")
    for prefix, count in [("fig", 3), ("tab", 5), ("eq", 12)]:
        check(aux.count("\\newlabel{" + prefix + ":") == count, f"Check {prefix} labels")
    # Only the external-bibliography build requests a BibTeX pass.
    editable_aux = source.with_suffix(".aux").read_text().splitlines()
    comparable = [line for line in editable_aux if not line.startswith((r"\bibstyle", r"\bibdata"))]
    check(comparable == aux.splitlines(),
          "Cross-references differ in standalone proof")
    letter = shutil.copyfile(SUPPORT / f"{LETTER}.tex", work / f"{LETTER}.tex")
    letter_pdf = compile_tex(letter)
    declaration = shutil.copyfile(SUPPORT / f"{DECLARATION}.tex", work / f"{DECLARATION}.tex")
    declaration_pdf = compile_tex(declaration)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    PROOF.parent.mkdir(parents=True, exist_ok=True)
    for image in images:
        shutil.copyfile(image, FIGURES / image.name)
    shutil.copyfile(pdf, PROOF)
    artifacts = [tex, pdf, *images, highlights, letter, letter_pdf,
                 declaration, declaration_pdf]
    sums = []
    for item in sorted(artifacts, key=lambda p: p.name):
        dest = shutil.copyfile(item, OUTPUT / item.name)
        sums.append(f"{hashlib.sha256(dest.read_bytes()).hexdigest()}  {dest.name}\n")
    (OUTPUT / "SHA256SUMS.txt").write_text("".join(sums))
    print(f"R3 standalone proof passed with {bibitems} references, "
          f"{len(abstract.split())} abstract words, {len(lines)} highlights.")


if __name__ == "__main__":
    scratch = ROOT / "tmp/latex"
    scratch.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="r3-", dir=scratch) as directory:
        build(Path(directory))
