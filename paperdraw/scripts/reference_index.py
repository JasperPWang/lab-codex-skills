"""List current method-figure references and optionally build a private, offline viewer."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
KB = Path("sivia/upstream/knowledge-base")
LAYOUT = Path("drawio-diagram-builder/assets/reference-images")
DRAWINGS = {
    "topconf-memory-routing": "分层路由与读写",
    "topconf-knowledge-mining-pipeline": "多阶段知识挖掘与迭代",
    "topconf-ccf-adapter-architecture": "整体架构与局部模块",
    "topconf-handdrawn-rl-pipeline": "分阶段训练与反馈",
}
ORIGINAL = "论文原图"
CONCEPT = "Sivia 概念重绘 · 仅供结构参考"
LAYOUTS = "Draw.io 版式"
SKIP = {KB / "cases/latent-diffusion/figure.png"}


def collect(root, *, include_alternatives=False):
    """Use the active register, never a recursive search of a collection."""
    refs, notices, seen = [], [], set()
    root = Path(root).resolve()

    def add(kind, title, image, expected=None, note="", readme=""):
        if image in SKIP:
            return
        src = (root / image).resolve()
        if root not in src.parents or not src.is_file() or src.suffix != ".png":
            notices.append(f"Unavailable reference: {image}")
            return
        data = src.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if not data.startswith(b"\x89PNG\r\n\x1a\n") or (expected and digest != expected):
            notices.append(f"Unexpected file contents: {image}")
            return
        if digest in seen:
            return
        seen.add(digest)
        refs.append(dict(kind=kind, title=title, note=note, path=image.as_posix(),
                         details=str(readme), sha256=digest))

    add(ORIGINAL, "Any4D · Figure 3", Path("sivia/references/any4d/overview.png"),
        note="方法总览 · 原图及作者信息见 Any4D，arXiv 2512.10935v1，CC BY-SA 4.0",
        readme="sivia/references/any4d/style-reference.md")
    add(ORIGINAL, "Any4D · Figure 1", Path("sivia/references/any4d/teaser.png"),
        note="Teaser 与三维点轨迹 · 原图及作者信息见 Any4D，arXiv 2512.10935v1，CC BY-SA 4.0",
        readme="sivia/references/any4d/style-reference.md")
    if not include_alternatives:
        return refs, notices

    index = root / KB / "index.json"
    try:
        library = json.loads(index.read_text(encoding="utf-8"))
        records = library["records"]
        if not isinstance(records, list):
            raise ValueError("records must be a list")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        notices.append(f"Sivia register unavailable: {exc}")
        records, library = [], {}
    used = 0
    for item in records:
        if not isinstance(item, dict) or item.get("eligible_reference") is not True:
            continue
        used += 1
        if not all(isinstance(item.get(k), str) and item[k] for k in ("title", "image", "image_sha256")):
            notices.append("Incomplete Sivia record")
            continue
        rel = Path(item["image"])
        if rel.is_absolute() or ".." in rel.parts:
            notices.append(f"Invalid reference path: {rel}")
            continue
        venue, year = str(item.get("venue", "")), str(item.get("year", ""))
        if year and year not in venue:
            venue += " " + year
        add(CONCEPT, item["title"], KB / rel, item["image_sha256"], venue.strip(),
            KB / rel.parent / "README.md")
    if library.get("active_reference_pairs", used) != used:
        notices.append("The index count differs from its enabled records")
    for key, label in DRAWINGS.items():
        add(LAYOUTS, label, LAYOUT / (key + ".png"), note="构图备选",
            readme=LAYOUT / "REFERENCE-IMAGES.md")
    return refs, notices


def offline(refs, root):
    gallery = []
    for ref in refs:
        data = (root / ref["path"]).read_bytes()
        if hashlib.sha256(data).hexdigest() != ref["sha256"]:
            raise ValueError("Reference changed while exporting")
        gallery.append(dict(title=ref["title"], group=ref["kind"], note=ref["note"],
                            src="data:image/png;base64," + base64.b64encode(data).decode("ascii")))
    body = json.dumps(gallery, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    template = (HERE.parent / "assets" / "references.html").read_text(encoding="utf-8")
    return template.replace("@@REFERENCES@@", body)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--root", type=Path, default=ROOT, help="Local skills bundle")
    cli.add_argument("--include-alternatives", action="store_true",
                     help="Append Sivia concept redraws and draw.io layout candidates after originals")
    cli.add_argument("--html", type=Path, help="Create a new self-contained local preview")
    cli.add_argument("--strict", action="store_true", help="Stop on missing or inconsistent resources")
    args = cli.parse_args()
    refs, notices = collect(args.root, include_alternatives=args.include_alternatives)
    for msg in notices:
        print(msg, file=sys.stderr)
    if not refs or (notices and args.strict):
        return 1
    if args.html:
        if args.html.suffix.lower() != ".html":
            cli.error("Choose a new .html file")
        html = offline(refs, args.root)
        with args.html.open("x", encoding="utf-8") as out:
            out.write(html)
    print(json.dumps(refs, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
