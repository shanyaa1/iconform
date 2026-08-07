"""UID_JABAR (and BAI): the signature block sits low and the doc has several
empty spacer paragraphs, so with a long originating/terminating the two name
lines ( {namaWakil} ) / ( {namaProjectLeader} ) spill onto a 2nd page.

Reclaim vertical space so it stays 1 page:
  - drop trailing empty paragraphs at the end of the body (before sectPr)
  - collapse runs of empty paragraphs immediately before the signature table
    to a single spacer

Idempotent-ish: re-running just finds fewer/no empties to remove.
"""

from pathlib import Path
from docx import Document
from docx.oxml.ns import qn

TPL = Path(__file__).parent.parent / "templates" / "docx"
FILES = ["UID_JABAR.docx", "BAI.docx"]


def is_empty_p(el):
    if el.tag != qn("w:p"):
        return False
    if el.find(".//" + qn("w:drawing")) is not None:
        return False
    if el.find(".//" + qn("w:br")) is not None:
        return False
    return not "".join(t.text or "" for t in el.iter(qn("w:t"))).strip()


def fix(path):
    doc = Document(path)
    body = doc.element.body
    removed = 0

    # 1. trailing empty paragraphs (sectPr is w:sectPr, not w:p, so it's skipped)
    for el in reversed(list(body)):
        if el.tag == qn("w:sectPr"):
            continue
        if is_empty_p(el):
            body.remove(el)
            removed += 1
        else:
            break

    # 2. collapse empty paragraphs right before the signature table → keep 1
    sig_tbl = next((t for t in body.iter(qn("w:tbl"))
                    if "{namaProjectLeader}" in t.xml or "{namaWakil}" in t.xml), None)
    if sig_tbl is not None:
        prev = sig_tbl.getprevious()
        empties = []
        while prev is not None and is_empty_p(prev):
            empties.append(prev)
            prev = prev.getprevious()
        for el in empties[1:]:  # keep one spacer
            body.remove(el)
            removed += 1

    # 3. trim top/bottom margins 1440→1080 twips (1"→0.75") to reclaim ~1 page inch
    for pgMar in body.iter(qn("w:pgMar")):
        for side in ("w:top", "w:bottom"):
            if int(pgMar.get(qn(side), "1440")) > 1080:
                pgMar.set(qn(side), "1080")

    doc.save(path)
    print(f"{path.name}: removed {removed} empty paragraph(s)")


if __name__ == "__main__":
    for f in FILES:
        fix(TPL / f)
