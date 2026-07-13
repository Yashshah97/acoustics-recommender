import unittest
from acoustics_recommender import acoustics_recommender

class TestAcousticsRecommender(unittest.TestCase):

    def test_config(self):
        config = acoustics_recommender.Config()
        self.assertEqual(config.config_data['database_path'], '/path/to/database')
        self.assertEqual(config.config_data['model_path'], '/path/to/model')

    def test_initialize_recommender(self):
        result = acoustics_recommender.initialize_recommender()
        self.assertIsInstance(result, dict)
        self.assertIn('config', result)

if __name__ == '__main__':
    unittest.main()
