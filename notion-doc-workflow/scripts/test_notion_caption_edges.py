import json
import subprocess
import sys
import unittest
from copy import deepcopy
from pathlib import Path

from notion_caption_edges import clean_caption


def text(s):
    return {"type": "text", "text": {"content": s}}


class CaptionEdgesTest(unittest.TestCase):
    def test_readback_across_runs(self):
        link = {"url": "https://example.org/fig"}
        linked = {"type": "text", "text": {"content": "\n  (a)", "link": link},
                  "annotations": {"bold": True}, "href": link["url"], "plain_text": "\n  (a)"}
        equation = {"type": "equation", "equation": {"expression": "x_1\ny"}}
        mention = {"type": "mention", "mention": {"type": "page", "page": {"id": "p"}}}
        middle = [text("\n"), equation, text("\r\n\r\n"), mention]
        runs = [text(" \t\r"), linked, *middle, text("(b) \r"), text("\n"), text("\t")]
        original = deepcopy(runs)
        expected_linked = {**linked, "plain_text": "  (a)",
                           "text": {**linked["text"], "content": "  (a)"}}
        result = clean_caption(runs)
        self.assertEqual(result, [expected_linked, *middle, text("(b) ")])
        self.assertEqual(clean_caption(result), result)
        self.assertEqual(runs, original)

    def test_noop_and_opaque_edges(self):
        equation = {"type": "equation", "equation": {"expression": "\nx\n"}}
        for runs in ([], [text("")], [text(" \t")],
                     [equation, text("\n"), equation], [text(" indent\nnext ")]):
            with self.subTest(runs=runs):
                self.assertEqual(clean_caption(runs), runs)
        self.assertEqual(clean_caption([text("\r"), equation, text("\n")]), [equation])

    def test_write_shape_and_blank_only(self):
        self.assertEqual(clean_caption([{"text": {"content": "a\r\n\n"}}]),
                         [{"text": {"content": "a"}}])
        self.assertEqual(clean_caption([text("\n"), text(" \t"), text("\r\n")]), [])
        self.assertEqual(clean_caption([text("a"), text("\n"), text("")]), [text("a")])

    def test_offline_gate(self):
        script = Path(__file__).with_name("notion_caption_edges.py")

        def cli(value, *flags):
            return subprocess.run([sys.executable, str(script), *flags], input=json.dumps(value),
                                  text=True, capture_output=True)
        dirty = [text("a\n")]
        self.assertEqual(cli(dirty).returncode, 1)
        cleaned = cli(dirty, "--clean")
        self.assertEqual(cleaned.returncode, 0)
        self.assertEqual(json.loads(cleaned.stdout), [text("a")])
        self.assertEqual(cli(json.loads(cleaned.stdout)).returncode, 0)
        self.assertEqual(cli({"image": {"caption": dirty}}).returncode, 2)


if __name__ == "__main__":
    unittest.main()
