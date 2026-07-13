import unittest
from acoustics_recommender import docs_conf

class TestDocsConf(unittest.TestCase):

    def test_project(self):
        self.assertEqual(docs_conf.project, 'Acoustics Recommender')

    def test_copyright(self):
        self.assertEqual(docs_conf.copyright, '2023, Your Name')

    def test_version(self):
        self.assertEqual(docs_conf.version, '1.0.0')
        self.assertEqual(docs_conf.release, '1.0.0')

    def test_src_dir(self):
        import os
        root_dir = os.path.dirname(__file__)
        src_dir = docs_conf.src_dir
        self.assertEqual(src_dir, os.path.join(root_dir, 'acoustics_recommender'))

if __name__ == '__main__':
    unittest.main()
