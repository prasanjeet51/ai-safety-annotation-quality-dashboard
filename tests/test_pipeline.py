import unittest

from pipeline import (
    assign_split,
    deduplicate,
    extract,
    leakage_check,
    normalize,
    prepare,
    validate,
)


class PipelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = extract()
        cls.unique, cls.duplicates = deduplicate(normalize(cls.raw))
        cls.prepared = prepare(cls.unique)

    def test_pipeline_reconciles_rows(self):
        self.assertEqual(len(self.raw), 600)
        self.assertEqual(len(self.prepared) + self.duplicates, 600)

    def test_validation_passes(self):
        self.assertEqual(validate(self.prepared), [])

    def test_splits_are_deterministic_and_disjoint(self):
        self.assertEqual(assign_split("SYN-0001"), assign_split("SYN-0001"))
        self.assertTrue(leakage_check(self.prepared)["passed"])
        self.assertEqual(
            {row["split"] for row in self.prepared},
            {"train", "validation", "evaluation"},
        )

    def test_metadata_and_segments_present(self):
        self.assertTrue(all(row["dataset_version"] == "1.0.0" for row in self.prepared))
        self.assertTrue(all(row["provenance"] for row in self.prepared))
        self.assertTrue(all(row["segment"] for row in self.prepared))


if __name__ == "__main__":
    unittest.main()
