"""
Similarity-based recommendation engine.

This module implements a simple similarity-based recommender system.
It uses the cosine similarity metric to compute the similarity between two vectors.
"""

class Recommender:
    """
    Similarity-based recommendation engine implementation.
    
    Attributes:
        items (dict): Dictionary mapping item IDs to their corresponding feature vectors.
        
    Methods:
        add_item: Add an item to the recommender with its feature vector.
        recommend: Recommend top-N items based on a given query vector.
    """

    def __init__(self):
        self.items = {}

    def add_item(self, item_id, features):
        """
        Add an item to the recommender with its feature vector.

        Args:
            item_id (str): Unique ID of the item.
            features (list): Feature vector of the item.
        """
        self.items[item_id] = features

    def recommend(self, query_vector, num_recommendations=5):
        """
        Recommend top-N items based on a given query vector.

        Args:
            query_vector (list): Query feature vector.
            num_recommendations (int): Number of recommendations to return. Defaults to 5.

        Returns:
            list: List of recommended item IDs along with their similarity scores.
        """
        similarities = {}
        for item_id, features in self.items.items():
            dot_product = sum(a * b for a, b in zip(query_vector, features))
            magnitude_query = sum(x ** 2 for x in query_vector) ** 0.5
            magnitude_item = sum(x ** 2 for x in features) ** 0.5
            similarity = dot_product / (magnitude_query * magnitude_item)
            similarities[item_id] = similarity

        sorted_similarities = sorted(similarities.items(), key=lambda x: x[1], reverse=True)
        return [(item_id, score) for item_id, score in sorted_similarities[:num_recommendations]]

# Example usage
recommender = Recommender()
recommender.add_item('item1', [10, 20, 30])
recommender.add_item('item2', [40, 50, 60])

query_vector = [15, 25, 35]
recommendations = recommender.recommend(query_vector)
print(recommendations)  # Output: [('item1', 1.0)]
