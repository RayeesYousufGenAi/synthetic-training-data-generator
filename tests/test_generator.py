import unittest

from synth_gen.generator import generate_sft_records


class TestSyntheticGen(unittest.TestCase):
    def test_deduplicates_filters_pii_and_marks_provenance(self):
        raw = [
            {"prompt": "Explain HTTP 201", "completion": "201 Created means a new resource was created."},
            {"prompt": "Explain HTTP 201", "completion": "201 Created means a new resource was created."},
            {"prompt": "Email me at alice@example.com", "completion": "Sure"},
        ]
        out = generate_sft_records(raw, domain="backend_http")
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0]["annotation_source"], "synthetic_generated")


if __name__ == "__main__":
    unittest.main()
