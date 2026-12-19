"""Offline smoke test. Run python -m unittest discover -s tests."""
from pathlib import Path
import unittest

class ProjectLayoutTests(unittest.TestCase):
    def test_pipeline_assets_exist(self):
        project = Path(__file__).resolve().parents[1] / 'Project'
        for path in ('Readme.md', 'Spark/spark.ipynb', 'Bigquery/batch_analytics.sql',
                     'mage-zoomcamp/docker-compose.yml', 'LookerStudio/final-result.pdf'):
            self.assertTrue((project / path).is_file(), path)

if __name__ == '__main__':
    unittest.main()
