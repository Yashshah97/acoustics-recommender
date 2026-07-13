import unittest
from acoustics_recommender import similarity_calculators

class TestSimilarityCalculators(unittest.TestCase):
    def test_cosine_similarity(self):
        vector1 = [1, 2, 3]
        vector2 = [4, 5, 6]
        self.assertAlmostEqual(similarity_calculators.cosine_similarity(vector1, vector2), -0.9999999999999988)

    def test_euclidean_distance(self):
        vector1 = [1, 2, 3]
        vector2 = [4, 5, 6]
        self.assertEqual(similarity_calculators.euclidean_distance(vector1, vector2), 5.196152422706632)

    def test_manhattan_distance(self):
        vector1 = [1, 2, 3]
        vector2 = [4, 5, 6]
        self.assertEqual(similarity_calculators.manhattan_distance(vector1, vector2), 9)

    def test_jaccard_similarity(self):
        set1 = {1, 2, 3}
        set2 = {2, 3, 4}
        self.assertAlmostEqual(similarity_calculators.jaccard_similarity(set1, set2), 0.5)


if __name__ == '__main__':
    unittest.main()
