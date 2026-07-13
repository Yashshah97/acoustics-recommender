"""
Acoustics Recommender Documentation Configuration File.

This module contains the Sphinx documentation configuration for the Acoustics Recommender project.
"""

import os

# Project metadata
project = 'Acoustics Recommender'
copyright = '2023, Your Name'

# Versioning
version = '1.0.0'
release = version

# Source files and directories
root_dir = os.path.dirname(__file__)
src_dir = os.path.join(root_dir, 'acoustics_recommender')
source_suffix = ['.rst', '.txt']

# General configuration
extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.viewcode',
    'sphinx.ext.intersphinx',
]
templates_path = [os.path.join(src_dir, '_templates')]
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

# Options for HTML output
html_theme = 'alabaster'
html_static_path = [os.path.join(root_dir, '_static')]

# Options for autodoc extension
autodoc_mock_imports = ['numpy']
