"""Smoke tests for datastore."""
import unittest

from acoustics_recommender import datastore


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(datastore, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(datastore) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
