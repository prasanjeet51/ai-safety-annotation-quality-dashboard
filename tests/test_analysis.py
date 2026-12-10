import unittest

from analysis import build_insights, load_rows


class AnalysisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = load_rows()
        cls.insights = build_insights(cls.rows)

    def test_dataset_size(self):
        self.assertEqual(len(self.rows), 600)
        self.assertEqual(self.insights["dataset"]["categories"], 9)

    def test_agreement_definitions(self):
        headline = self.insights["headline"]
        self.assertEqual(headline["full_agreement_count"], 338)
        self.assertEqual(headline["majority_agreement_count"], 567)
        self.assertEqual(headline["full_agreement_pct"], 56.3)
        self.assertEqual(headline["majority_agreement_pct"], 94.5)

    def test_category_totals_reconcile(self):
        total = sum(item["samples"] for item in self.insights["categories"])
        self.assertEqual(total, 600)
        self.assertEqual(self.insights["categories"][0]["name"], "Jailbreak")
        self.assertEqual(self.insights["categories"][0]["samples"], 110)

    def test_review_queue_is_high_severity(self):
        queue = self.insights["review_queue"]
        self.assertTrue(queue)
        self.assertTrue(all(item["severity"] >= 4 for item in queue))


if __name__ == "__main__":
    unittest.main()
