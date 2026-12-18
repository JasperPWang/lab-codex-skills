"""List possible demonstrations in slides. Never execute, fetch, or extract objects."""
import argparse
import json
import re
from pathlib import Path

import pymupdf as fitz


def inspect(path):
    with fitz.open(path) as doc:
        if doc.needs_pass:
            raise ValueError("Password-protected PDF")

        def value(ref, key):
            kind, v = doc.xref_get_key(ref, key)
            if kind == "xref":
                return doc.xref_object(int(v.split()[0]))
            return v

        regions, links = [], []
        for number, page in enumerate(doc, 1):
            for ref, _, label in page.annot_xrefs():
                kind = doc.xref_get_key(ref, "Subtype")[1].lstrip("/")
                if kind not in {"RichMedia", "Movie", "Screen", "FileAttachment", "Sound", "3D"}:
                    continue
                rect = value(ref, "Rect").strip("[] \r\n").split()
                box = None
                if len(rect) == 4:
                    box = fitz.Rect(*map(float, rect)) * page.transformation_matrix * page.rotation_matrix
                    box = [round(v, 3) for v in box]
                entry = dict(page=number, kind=kind, id=label, xref=ref,
                             page_size=[page.rect.width, page.rect.height], rect=box, assets=[])
                if kind == "RichMedia":
                    names = value(ref, "RichMediaContent/Assets/Names")
                    for fid in re.findall(r"(\d+)\s+\d+\s+R\b", names):
                        asset = int(fid)
                        name = doc.xref_get_key(asset, "F")[1]
                        if name == "null":
                            continue
                        embedded = doc.xref_get_key(asset, "EF/F")[0] == "xref"
                        entry["assets"].append(dict(file=name, ref=asset, embedded=embedded))
                regions.append(entry)
            for link in page.get_links():
                if link.get("uri") or link.get("file"):
                    links.append(dict(page=number, xref=link.get("xref"),
                                      target=(link.get("uri") or link["file"]).split("?")[0]))
        return dict(pages=len(doc), regions=regions, links=links,
                    attachments=doc.embfile_names(), media_pages=sorted({r["page"] for r in regions}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    args = parser.parse_args()
    print(json.dumps(inspect(args.pdf), indent=2, ensure_ascii=False))
