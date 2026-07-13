"""
Unit tests for the Acoustics Recommender module.

This module contains unit tests for the Acoustics Recommender module. These tests ensure that the recommender function works as expected.
"""

import unittest
from io import StringIO
import sys

class TestAcousticsRecommender(unittest.TestCase):

    def test_recommender(self):
        # Arrange
        input_data = "room_size=10,material_type=gypsum"
        
        # Act
        capturedOutput = StringIO()
        sys.stdout = capturedOutput
        from acoustics_recommender import recommend  # noqa: F401
        sys.stdout = sys.__stdout__
        
        # Assert
        self.assertIn("recommended_material", capturedOutput.getvalue())

    def test_invalid_input(self):
        # Arrange
        input_data = "invalid input"
        
        # Act
        with self.assertRaises(ValueError):
            from acoustics_recommender import recommend  # noqa: F401
            recommend(input_data)

if __name__ == '__main__':
    unittest.main()
