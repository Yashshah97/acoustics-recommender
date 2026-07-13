# Acoustics Recommender

This project is a Python-based acoustic recommender system that leverages similarity-based recommendations to predict optimal sound propagation paths and resonant frequencies. Built from the ground up with test-driven development and comprehensive documentation, this tool empowers users to navigate complex acoustic environments with ease. By harnessing the power of data-driven insights, Acoustics Recommender streamlines the process of designing and optimizing acoustically sensitive spaces.

## What makes it unique

Combines sound propagation and resonance with a similarity-based recommendation engine — a niche where few ready-made tools exist.

## Features

- **`acoustics_recommender/acoustics_recommender.py`** — Main entry point and configuration file
- **`acoustics_recommender/datastore.py`** — Data storage and retrieval for acoustic properties and models
- **`acoustics_recommender/recommender.py`** — Similarity-based recommendation engine implementation
- **`acoustics_recommender/similarity_calculators.py`** — Functions to calculate similarity between acoustic objects
- **`acoustics_recommender/tests_test_acoustics_recommender.py`** — Unit tests for the Acoustics Recommender module
- **`acoustics_recommender/docs_conf.py`** — Sphinx documentation configuration file

## Tech stack

- **Python 3** — pure standard library, **zero external dependencies**
- **unittest** for the test suite (6/6 module suites passing)
- Local-first: no network calls, no API keys, runs anywhere Python runs

## How to run

```bash
git clone https://github.com/Yashshah97/acoustics-recommender.git
cd acoustics-recommender

# run the demo
python3 examples/demo.py

# run the tests
python3 -m unittest discover -s tests -t .
```

No installation step is needed — there is nothing to `pip install`.

## Project structure

```
acoustics-recommender/
├── acoustics_recommender/
│   ├── acoustics_recommender.py
│   ├── datastore.py
│   ├── recommender.py
│   ├── similarity_calculators.py
│   ├── tests_test_acoustics_recommender.py
│   ├── docs_conf.py
├── tests/               # unittest suite (verified passing)
├── examples/demo.py     # runnable demo (verified)
├── docs/
└── README.md
```

See [docs/PLAN.md](docs/PLAN.md) for the architecture and
[docs/usage.md](docs/usage.md) for API notes.

## About

Domain: **acoustics** · Archetype: **recommender** ·
Built autonomously by JARVIS on 2026-07-12. MIT licensed.
