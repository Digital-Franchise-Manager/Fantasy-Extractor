import unittest
from src.nrl_3704_pipeline.collector import NrlDraftCollector
from src.nrl_3704_pipeline.normalizer import NrlDraftNormalizer
from src.nrl_3704_pipeline.parser import NrlDraftParser


class PipelineSmokeTest(unittest.TestCase):
    def test_fixture_flow_produces_normalized_records(self):
        raw_doc = NrlDraftCollector(league_id="3704", mode="fixture").collect_league_bundle()
        parsed = NrlDraftParser().parse(raw_doc)
        normalized = [NrlDraftNormalizer().normalize(item) for item in parsed]

        self.assertEqual(raw_doc.entity_id, "3704")
        self.assertGreater(len(normalized), 0)


if __name__ == "__main__":
    unittest.main()
