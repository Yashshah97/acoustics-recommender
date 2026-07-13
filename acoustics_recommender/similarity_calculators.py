"""
Module for calculating similarity between acoustic objects.

This module provides functions to calculate the similarity between different acoustic objects,
such as resonators or sound sources. The similarity is calculated based on their properties.
"""

def cosine_similarity(vector1, vector2):
    """
    Calculate the cosine similarity between two vectors.

    Args:
        vector1 (list): First vector.
        vector2 (list): Second vector.

    Returns:
        float: Cosine similarity between the two vectors.
    """
    dot_product = sum(a * b for a, b in zip(vector1, vector2))
    magnitude1 = sum(x ** 2 for x in vector1) ** 0.5
    magnitude2 = sum(x ** 2 for x in vector2) ** 0.5
    return dot_product / (magnitude1 * magnitude2)


def euclidean_distance(vector1, vector2):
    """
    Calculate the Euclidean distance between two vectors.

    Args:
        vector1 (list): First vector.
        vector2 (list): Second vector.

    Returns:
        float: Euclidean distance between the two vectors.
    """
    return sum((a - b) ** 2 for a, b in zip(vector1, vector2)) ** 0.5


def manhattan_distance(vector1, vector2):
    """
    Calculate the Manhattan distance between two vectors.

    Args:
        vector1 (list): First vector.
        vector2 (list): Second vector.

    Returns:
        float: Manhattan distance between the two vectors.
    """
    return sum(abs(a - b) for a, b in zip(vector1, vector2))


def jaccard_similarity(set1, set2):
    """
    Calculate the Jaccard similarity between two sets.

    Args:
        set1 (set): First set.
        set2 (set): Second set.

    Returns:
        float: Jaccard similarity between the two sets.
    """
    intersection = set1 & set2
    union = set1 | set2
    return len(intersection) / len(union)
