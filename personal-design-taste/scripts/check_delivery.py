"""Read-only checks for an actual deck, PDF or deck with a companion PDF."""
import argparse
import math
import os
from pathlib import Path
import posixpath
import re
import subprocess
import sys
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile


def require(condition, message):
    if not condition:
        raise ValueError(message)


def xml(package, path):
    require(package.getinfo(path).file_size <= 32 * 1024 ** 2, f"Oversized XML: {path}")
    return ET.fromstring(package.read(path))


def targets(package, path, kind):
    parent, name = posixpath.split(path)
    rels = xml(package, posixpath.join(parent, "_rels", name + ".rels"))
    result = {}
    for rel in rels:
        if rel.get("Type", "").endswith("/" + kind):
            key = rel.attrib["Id"]
            require(rel.get("TargetMode", "Internal") == "Internal" and key not in result,
                    f"Bad {kind} link from {path}")
            result[key] = posixpath.normpath(posixpath.join(parent, rel.attrib["Target"])).lstrip("/")
    return result


def one(package, path, kind):
    matches = targets(package, path, kind)
    require(len(matches) == 1, f"Expected one {kind} in {path}")
    return next(iter(matches.values()))


def size(package):
    node = xml(package, "ppt/presentation.xml").find("{*}sldSz")
    require(node is not None, "Missing slide size")
    dims = (int(node.attrib["cx"]), int(node.attrib["cy"]))
    require(min(dims) > 0, "Invalid slide dimensions")
    return dims


def signature(package, master):
    # Compare effective source definitions rather than file names or unused masters.
    styles = xml(package, master).find("{*}txStyles")
    theme = xml(package, one(package, master, "theme"))
    fonts = theme.find(".//{*}fontScheme")
    require(styles is not None and fonts is not None, f"Missing master styles: {master}")
    return tuple((node.tag, tuple(sorted(node.attrib.items())))
                 for root in (styles, fonts) for node in root.iter())


def template_rules(path, dims):
    allowed = set()
    with ZipFile(path) as ref:
        require(size(ref) == dims, "Slide dimensions differ from template")
        for master in targets(ref, "ppt/presentation.xml", "slideMaster").values():
            style = signature(ref, master)
            for layout in targets(ref, master, "slideLayout").values():
                name = xml(ref, layout).find("{*}cSld")
                if name is not None:
                    allowed.add((style, name.get("name", "")))
    require(allowed, "No template layouts")
    return allowed


def check_slides(path, args):
    with ZipFile(path) as deck:
        dims = size(deck)
        official = args.academic or args.meeting
        template = Path.home() / "Documents/PPT/Academic Template.potx" if official else args.template
        allowed = template_rules(template, dims) if template else None
        pres = "ppt/presentation.xml"
        refs = targets(deck, pres, "slide")
        slides = xml(deck, pres).findall("{*}sldIdLst/{*}sldId")
        require(slides, "Empty deck")
        masters, sections, sizes, seen = {}, [], [], set()
        for number, entry in enumerate(slides, 1):
            rid = next((v for k, v in entry.attrib.items() if k.endswith("}id")), None)
            require(rid in refs and refs[rid] not in seen, f"Invalid slide reference {number}")
            slide = refs[rid]
            seen.add(slide)
            page = xml(deck, slide)
            require(page.get("show", "1") not in ("0", "false", "off"),
                    f"Slide {number} is hidden; verify intended export scope separately")
            layout = one(deck, slide, "slideLayout")
            data = xml(deck, layout)
            info = data.find("{*}cSld")
            require(info is not None, f"Slide {number}: missing layout information")
            name = info.get("name", "").strip()
            if official:
                require(name.casefold() != "comparison" and data.get("type") != "twoTxTwoObj",
                        f"Slide {number}: Comparison is not allowed")
            if name == "Section":
                sections.append(number)
            master = one(deck, layout, "slideMaster")
            if allowed is not None:
                if master not in masters:
                    masters[master] = signature(deck, master)
                require((masters[master], name) in allowed,
                        f"Slide {number}: master text styles, fonts or layout differ from template")
            # Local auto-fit scales the text even when the run size stays unchanged.
            for body in page.iterfind(".//{*}txBody"):
                fit = body.find("{*}bodyPr/{*}normAutofit")
                factor = int(fit.get("fontScale", "100000")) / 100000 if fit is not None else 1
                require(0 < factor <= 1, f"Slide {number}: invalid font scale")
                for run in body.findall("{*}p/{*}r") + body.findall("{*}p/{*}fld"):
                    props = run.find("{*}rPr[@sz]")
                    if props is None or not (run.findtext("{*}t") or "").strip():
                        continue
                    pt = int(props.attrib["sz"]) * factor / 100
                    if args.min_pt is not None:
                        require(pt >= args.min_pt, f"Slide {number}: explicit size {pt}pt below minimum")
                    sizes.append(pt)
        if args.meeting:
            require(len(sections) == 5 and sections[0] == 1 and
                    all(b - a >= 2 for a, b in zip(sections, sections[1:] + [len(slides) + 1])),
                    f"Expected five Section slides starting on page 1, each with content after it; got {sections}")
        if args.min_pt is not None:
            require(sizes, "No explicit run sizes; inspect inherited typography")
        print(f"PPTX: {len(slides)} slides; EMU={dims}; Section={sections}; "
              f"smallest explicit run (pt)={min(sizes) if sizes else 'unknown'}")
        return len(slides), dims[0] / dims[1]


def check_pdf(path, count=None, ratio=None):
    def info(*options):
        return subprocess.run(["pdfinfo", *options, str(path.resolve())], check=True,
                              stdout=subprocess.PIPE, text=True, errors="replace", timeout=45,
                              env=dict(os.environ, LC_ALL="C")).stdout

    match = re.search(r"^Pages:\s+(\d+)", info(), re.M)
    require(match and int(match[1]) > 0, "Cannot read a positive PDF page count")
    pages = int(match[1])
    require(count is None or pages == count, f"PDF has {pages} pages; expected {count}")
    details = info("-f", "1", "-l", str(pages))
    sizes = re.findall(r"^Page\s+\d+\s+size:\s+([\d.]+) x ([\d.]+) pts", details, re.M)
    rotations = re.findall(r"^Page\s+\d+\s+rot:\s+(-?\d+)", details, re.M)
    require(len(sizes) == len(rotations) == pages, "Missing per-page PDF geometry")
    for i, ((w, h), rot) in enumerate(zip(sizes, rotations), 1):
        x, y = float(w), float(h)
        if int(rot) % 180:
            x, y = y, x
        require(min(x, y) > 0 and (ratio is None or math.isclose(x / y, ratio, rel_tol=0.002)),
                f"PDF page {i}: invalid dimensions or aspect mismatch")
    print(f"PDF: {pages} pages; geometry checked")


def main():
    cmd = argparse.ArgumentParser(description=__doc__)
    cmd.add_argument("file", type=Path)
    mode = cmd.add_mutually_exclusive_group()
    mode.add_argument("--academic", action="store_true", help="Compare to the default academic template")
    mode.add_argument("--meeting", action="store_true", help="Academic template and five Section dividers")
    mode.add_argument("--template", type=Path)
    cmd.add_argument("--pdf", type=Path, help="Companion export for the deck")
    cmd.add_argument("--pages", type=int)
    cmd.add_argument("--min-pt", type=float, help="Explicit text runs only; inherited sizes need review")
    args = cmd.parse_args()
    if args.min_pt is not None and not 0 < args.min_pt < math.inf:
        cmd.error("--min-pt must be finite and positive")
    if args.file.suffix.lower() == ".pdf":
        if args.pdf or args.meeting or args.academic or args.template or args.min_pt:
            cmd.error("Deck options require a PPTX input")
        check_pdf(args.file, args.pages)
    elif args.file.suffix.lower() == ".pptx":
        count, ratio = check_slides(args.file, args)
        require(args.pages is None or args.pages == count, f"Expected {args.pages} slides")
        if args.pdf:
            check_pdf(args.pdf, count, ratio)
    else:
        cmd.error("Expected a .pptx or .pdf")
    print("Structural checks only. Render and inspect the actual deliverables.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.SubprocessError, KeyError, BadZipFile, ValueError, ET.ParseError) as exc:
        sys.exit(f"Delivery not verified: {exc}")
