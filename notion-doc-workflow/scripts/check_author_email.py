"""Read {"address": "...", "outgoing": [...], "readback": [...]} from stdin.

Use one literal address and the native contact rich_text arrays. Omit readback
for preflight. No page access, edits, or contact details in the output.
"""

import json
import re
import sys


def check_runs(runs, address, readback=False):
    if not isinstance(runs, list):
        raise ValueError("expected a rich_text array")
    spans = []
    parts = []
    offset = 0
    for run in runs:
        if not isinstance(run, dict):
            raise ValueError("invalid rich_text element")
        if run.get("type", "text") != "text":
            parts.append("\0")
            offset += 1
            continue
        text = run.get("text")
        if not isinstance(text, dict) or not isinstance(text.get("content"), str):
            raise ValueError("missing text.content")
        part = text["content"]
        if readback and run.get("plain_text", part) != part:
            raise ValueError("readback text mismatch")
        parts.append(part)
        spans.append((offset, offset + len(part), run))
        offset += len(part)

    pattern = r"(?<![\w.+@-])" + re.escape(address) + r"(?![\w@-]|\.\w)"
    matches = list(re.finditer(pattern, "".join(parts), re.ASCII))
    if not matches:
        raise ValueError("source address missing or changed")
    for match in matches:
        for start, end, run in spans:
            if end <= match.start() or start >= match.end():
                continue
            annotations = run.get("annotations", {})
            if not isinstance(annotations, dict) or annotations.get("code"):
                raise ValueError("invalid or code-formatted contact")
            link = run["text"].get("link")
            if link is not None and not isinstance(link, dict):
                raise ValueError("invalid contact link")
            targets = [run.get("href"), link.get("url", "") if link is not None else None]
            for target in targets:
                if target is not None and not (readback and target == "mailto:" + address):
                    raise ValueError("unexpected contact link")


def check_contact(data):
    address = data.get("address") if isinstance(data, dict) else None
    if not isinstance(address, str) or not re.fullmatch(r"[^@\s]+@[^@\s]+", address):
        raise ValueError("expected one literal source address")
    check_runs(data.get("outgoing"), address)
    if "readback" in data:
        check_runs(data["readback"], address, readback=True)


if __name__ == "__main__":
    try:
        check_contact(json.load(sys.stdin))
    except ValueError as exc:
        sys.exit(str(exc))
