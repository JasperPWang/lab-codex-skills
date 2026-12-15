import unittest

from check_author_email import check_contact


class ContactTest(unittest.TestCase):
    def setUp(self):
        self.address = "lab@example.org"
        self.parts = [{"text": {"content": "Contact: lab@"}},
                      {"text": {"content": "example.org"}}]
        self.data = {"address": self.address, "outgoing": self.parts}

    def test_split_and_readback(self):
        check_contact(self.data)
        linked = {"text": {"content": self.address, "link": {"url": "mailto:" + self.address}},
                  "href": "mailto:" + self.address}
        check_contact(dict(self.data, readback=[linked]))
        with self.assertRaises(ValueError):
            check_contact(dict(self.data, outgoing=[linked]))

    def test_code_or_link_on_second_part(self):
        for extra in ({"annotations": {"code": True}}, {"href": "mailto:" + self.address}):
            with self.assertRaises(ValueError):
                check_contact(dict(self.data, outgoing=[self.parts[0], {**self.parts[1], **extra}]))

    def test_invalid_readback(self):
        for item in ({"text": {"content": "other" + self.address}},
                     {"text": {"content": self.address + ".net"}},
                     {"text": {"content": self.address}, "plain_text": "other"},
                     {"text": {"content": self.address}, "href": "mailto:other@example.org"},
                     {"text": {"content": self.address}, "annotations": {"code": True}}):
            with self.assertRaises(ValueError):
                check_contact(dict(self.data, readback=[item]))

    def test_no_preflight_evidence(self):
        with self.assertRaises(ValueError):
            check_contact({"address": self.address, "readback": self.parts})


if __name__ == "__main__":
    unittest.main()
