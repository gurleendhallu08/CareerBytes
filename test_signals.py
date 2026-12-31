"""Run from the main folder: python -m unittest -v"""
import copy
import unittest

from tools.signals import SECTIONS, check, find, load, show


class Signals(unittest.TestCase):
    def setUp(self):
        self.signals = copy.deepcopy(load())

    def test_samples_are_complete_and_marked_fictional(self):
        for s in self.signals:
            self.assertEqual(check(s), [])
            self.assertTrue(s["fictional"])

    def test_every_section_is_required(self):
        for field in SECTIONS:
            self.assertIn(f"{field} is missing", check({**self.signals[0], field: ""}))

    def test_real_signal_needs_a_source_and_reviewer(self):
        problems = check({**self.signals[0], "fictional": False, "reviewed_by": ""})
        self.assertIn("a real signal needs at least one source", problems)
        self.assertIn("reviewed_by is missing", problems)

    def test_unknown_category_is_rejected(self):
        self.assertTrue(check({**self.signals[0], "category": "Sports"}))

    def test_regional_search_includes_canada_wide(self):
        self.assertEqual([s["id"] for s in find(self.signals, region="Ontario")], ["sample-002", "sample-001"])

    def test_filters_combine(self):
        found = find(self.signals, category="AI", audience="Students")
        self.assertEqual([s["id"] for s in found], ["sample-001"])
        self.assertEqual(find(self.signals, category="Layoffs"), [])

    def test_display_has_every_heading(self):
        text = show(self.signals[0])
        for heading in SECTIONS.values():
            self.assertIn(f"## {heading}", text)
        self.assertIn("fictional", text)


if __name__ == "__main__":
    unittest.main()
