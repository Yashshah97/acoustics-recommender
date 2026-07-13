import unittest
from acoustics_recommender import datastore

class TestDataStore(unittest.TestCase):
    def test_acoustic_properties(self):
        store = datastore.DataStore()
        store.add_acoustic_property('property1', 'description1')
        self.assertEqual(store.get_acoustic_property('property1'), 'description1')

    def test_models(self):
        store = datastore.DataStore()
        store.add_model('model1', {'param1': 'value1'})
        self.assertEqual(store.get_model_parameters('model1'), {'param1': 'value1'})

    def test_add_invalid_name(self):
        store = datastore.DataStore()
        with self.assertRaises(ValueError):
            store.acoustic_properties[' invalid name '] = 'description'

    def test_get_non_existent_property(self):
        store = datastore.DataStore()
        self.assertIsNone(store.get_acoustic_property('non-existent'))

if __name__ == '__main__':
    unittest.main()
