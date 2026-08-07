"""Google-Docs export often drops <w:sz> on the run that holds a {tag}, so the
filled-in value renders at the default (bigger) size while the surrounding
literal text is smaller. Most visible on Surat Tugas: "Bandung, {tanggalSurat}"
— the date came out larger than "Bandung, ".

Fix, generically & idempotently: for every run that contains a {tag} but has no
w:sz, copy the size from a sibling run in the same paragraph that does have one.
Only ADDS a missing size — never changes an existing one, so headings etc. are
untouched.
"""

from pathlib import Path
import re
from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

TPL = Path(__file__).parent.parent / "templates" / "docx"
TAG = re.compile(r"\{%?\w+\}")


def run_text(r):
    return "".join(t.text or "" for t in r.iter(qn("w:t")))


def run_sz(r):
    rpr = r.find(qn("w:rPr"))
    if rpr is None:
        return None
    sz = rpr.find(qn("w:sz"))
    return sz.get(qn("w:val")) if sz is not None else None


def ensure_rpr(r):
    rpr = r.find(qn("w:rPr"))
    if rpr is None:
        rpr = OxmlElement("w:rPr")
        r.insert(0, rpr)
    return rpr


def set_sz(r, val):
    rpr = ensure_rpr(r)
    for name in ("w:sz", "w:szCs"):
        if rpr.find(qn(name)) is None:
            el = OxmlElement(name)
            el.set(qn("w:val"), val)
            # w:sz must precede most rPr children; append is fine for LO/Word
            rpr.append(el)


def fix(path):
    doc = Document(path)
    changed = 0
    for p in doc.element.body.iter(qn("w:p")):
        runs = p.findall(qn("w:r"))
        dominant = next((run_sz(r) for r in runs if run_sz(r)), None)
        if not dominant:
            continue
        for r in runs:
            if TAG.search(run_text(r)) and run_sz(r) is None:
                set_sz(r, dominant)
                changed += 1
    if changed:
        doc.save(path)
    print(f"{path.name}: fixed {changed} tag run(s) missing font size")


if __name__ == "__main__":
    for f in sorted(TPL.glob("*.docx")):
        fix(f)
