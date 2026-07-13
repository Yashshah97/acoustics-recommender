"""Smoke tests for docs_conf."""
import unittest

from acoustics_recommender import docs_conf


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(docs_conf, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(docs_conf) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
