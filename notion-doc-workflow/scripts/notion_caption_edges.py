"""Check one native image.caption rich-text array on stdin, or emit it cleaned."""

import argparse
import json
import re
import sys


_BLANK_LINES = re.compile(r"[ \t\r\n]*[\r\n]")


def clean_caption(runs):
    """Remove outer blank lines only. Do not mutate or reserialize rich-text runs."""
    if not isinstance(runs, list):
        raise ValueError("expected an image.caption array")
    parts = []
    for run in runs:
        if not isinstance(run, dict):
            raise ValueError("expected a rich-text object")
        kind = run.get("type", "text")
        if kind not in run or not isinstance(run[kind], dict):
            raise ValueError("missing rich-text payload")
        # A formula, mention, or other inline object occupies one opaque position.
        part = run[kind].get("content") if kind == "text" else "\0"
        if not isinstance(part, str):
            raise ValueError("expected text.content")
        parts.append(part)

    visible = "".join(parts)
    leading = _BLANK_LINES.match(visible)
    trailing = _BLANK_LINES.match(visible[::-1])
    if not (leading or trailing):
        return runs
    start = leading.end() if leading else 0
    end = len(visible) - (trailing.end() if trailing else 0)
    cleaned = []
    pos = 0
    for run, part in zip(runs, parts):
        stop = pos + len(part)
        if start <= pos and stop <= end:
            cleaned.append(run)
        elif max(start, pos) < min(end, stop):
            content = part[max(0, start - pos):end - pos]
            updated = {**run, "text": {**run["text"], "content": content}}
            if "plain_text" in updated:  # Keep the read-back mirror consistent.
                updated["plain_text"] = content
            cleaned.append(updated)
        pos = stop
    return cleaned


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--clean", action="store_true", help="emit JSON to stdout")
    args = parser.parse_args()
    try:
        runs = json.load(sys.stdin)
        cleaned = clean_caption(runs)
    except (ValueError, TypeError) as exc:
        parser.exit(2, f"invalid caption: {exc}\n")
    if args.clean:
        print(json.dumps(cleaned, ensure_ascii=False))
    elif cleaned != runs:
        parser.exit(1, "image.caption has an outer line break\n")


if __name__ == "__main__":
    main()
