"""Smoke tests for similarity_calculators."""
import unittest

from acoustics_recommender import similarity_calculators


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(similarity_calculators, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(similarity_calculators) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
