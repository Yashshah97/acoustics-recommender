import unittest
from acoustics_recommender import recommender

class TestRecommender(unittest.TestCase):
    def test_add_item(self):
        r = recommender.Recommender()
        r.add_item('item1', [10, 20, 30])
        self.assertIn('item1', r.items)

    def test_recommend(self):
        r = recommender.Recommender()
        r.add_item('item1', [10, 20, 30])
        r.add_item('item2', [40, 50, 60])
        query_vector = [15, 25, 35]
        recommendations = r.recommend(query_vector)
        self.assertEqual(len(recommendations), 2)

    def test_recommend_empty_items(self):
        r = recommender.Recommender()
        query_vector = [15, 25, 35]
        with self.assertRaises(KeyError):
            r.recommend(query_vector)

if __name__ == '__main__':
    unittest.main()
