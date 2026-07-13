"""Demo for Acoustics Recommender."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import acoustics_recommender

print("Acoustics Recommender", "v" + acoustics_recommender.__version__)
print("modules:", [m for m in dir(acoustics_recommender) if not m.startswith('_')])
