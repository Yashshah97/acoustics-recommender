"""Minimal verified demo for Acoustics Recommender."""

import acoustics_recommender

print("Acoustics Recommender", "v" + acoustics_recommender.__version__)
print("modules:", [m for m in dir(acoustics_recommender) if not m.startswith('_')])
