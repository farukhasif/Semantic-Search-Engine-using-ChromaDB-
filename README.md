# Semantic Search Engine using ChromaDB

## Project Overview
This project implements a semantic search engine using Python, ChromaDB, and Sentence Transformers. It converts text into vector embeddings and retrieves relevant results based on semantic similarity.

## Project Structure
```text
Semantic-Search-Engine-ChromaDB/
│
├── src/
│   ├── __init__.py
│   ├── chunking.py
│   └── search_engine.py
│
├── scripts/
│   ├── verify_env.py
│   └── build_index.py
│
├── tests/
│   └── test_chunking.py
│
├── benchmark.py
├── requirements.txt
└── README.md
```

## Technologies Used
- Python
- ChromaDB
- Sentence Transformers
- NumPy
- PSUtil

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Verify Environment

```bash
python scripts/verify_env.py
```

## Build Vector Index

```bash
python scripts/build_index.py
```

## Run Tests

```bash
python -m unittest discover -s tests
```

## Run Benchmark

```bash
python benchmark.py
```

## Features
- Text chunking
- Text embedding generation
- Vector database storage
- Semantic similarity search
- Environment verification
- Unit testing
- Performance benchmarking

## Author
AI/ML Intern
